"""CYC-0062 · Table R2 : seuil S_T(n) du transfert solveur 3-SAT → borne de circuits.

Définition éprouvée (carte des obligations, lemme L5) : avec D_n = 2^⌊n/4⌋,
    S_T(n) = max { s entier ≥ 0 : (n+s+1)^p ≤ D_n  et  T(3s + B·n) ≤ D_n }.
Le script calcule S_T(n) exactement sur les logarithmes binaires, par dichotomie (les deux
conditions sont monotones en s), et le compare à l'ordre de grandeur annoncé pour cinq solveurs.
Il ne démontre rien : il contrôle que les ordres de la table suivent bien de la définition.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0062/table_seuils.py
"""
import math

B, P = 4, 3          # constantes du codage et de la devinette (valeurs d'essai)
A, PETIT_B = 1.0, 2  # solveur de référence : V^b · 2^(A·V/√log2 V)
DELTA, K = 0.5, 2


def lg(x):
    return math.log2(x)


SOLVEURS = {  # nom -> (log2 T(V), ordre annoncé pour S_T(n) ou pour log2 S_T(n), « lin » ou « log »)
    "2^(A·V/√log V)·V^b": (lambda v: A * v / math.sqrt(lg(v)) + PETIT_B * lg(v), lambda n: n * math.sqrt(lg(n)), "lin"),
    "2^(V/log V)": (lambda v: v / lg(v), lambda n: n * lg(n), "lin"),
    "2^(V^δ), δ=1/2": (lambda v: v ** DELTA, lambda n: n ** (1 / DELTA), "lin"),
    "2^((log V)^k), k=2": (lambda v: lg(v) ** K, lambda n: (n / 4) ** (1 / K), "log"),
    "V^k, k=2": (lambda v: K * lg(v), lambda n: n / (4 * max(P, K)), "log"),
    "2^V (aucun gain)": (lambda v: float(v), lambda n: 0.0, "vide"),
}


def seuil(log_t, n):
    budget = n // 4

    def admis(s):
        return P * lg(n + s + 1) <= budget and log_t(3 * s + B * n) <= budget

    if not admis(0):
        return None
    haut = 1
    while admis(haut):
        haut *= 2
    bas = haut // 2
    while haut - bas > 1:
        milieu = (bas + haut) // 2
        bas, haut = (milieu, haut) if admis(milieu) else (bas, milieu)
    return bas


def inverse(log_t, n):
    """Définition de la démonstration déposée : U_T(n) = max {0} ∪ {1 ≤ v ≤ 2^n : T(v) ≤ 2^n}."""
    def admis(v):
        return v <= 2 ** n and log_t(v) <= n

    if not admis(2):
        return 0
    haut = 2
    while admis(haut):
        haut *= 2
    bas = haut // 2
    while haut - bas > 1:
        milieu = (bas + haut) // 2
        bas, haut = (milieu, haut) if admis(milieu) else (bas, milieu)
    return bas


ORDRES_DEMONSTRATION = {  # ordre annoncé par la démonstration pour U_T(n), au budget 2^n
    "2^(A·V/√log V)·V^b": (lambda n: n * math.sqrt(lg(n)) / A, "lin"),
    "2^(V/log V)": (lambda n: n * lg(n), "lin"),
    "2^(V^δ), δ=1/2": (lambda n: n ** (1 / DELTA), "lin"),
    "2^((log V)^k), k=2": (lambda n: min(n, n ** (1 / K)), "log"),
    "V^k, k=2": (lambda n: min(n, n / K), "log"),
    "2^V (aucun gain)": (lambda n: n, "lin"),
}


def table_demonstration():
    print("\n=== Définition de la démonstration : U_T(n) = max{v ≤ 2^n : T(v) ≤ 2^n}, S_T = ⌊U_T/K⌋ ===")
    for nom, (log_t, _, _) in SOLVEURS.items():
        ordre, mode = ORDRES_DEMONSTRATION[nom]
        print(f"\nT(V) = {nom}")
        for n in ([2 ** e for e in (8, 12, 16, 20, 24)] if mode == "lin" else [64, 256, 1024, 4096]):
            u = inverse(log_t, n)
            if mode == "lin":
                print(f"  n={n:<9d} U_T={u:<22d} U_T/ordre={u / ordre(n):.4f}")
            else:
                print(f"  n={n:<9d} log2 U_T={lg(u):<12.3f} log2 U_T/ordre={lg(u) / ordre(n):.4f}")


def main():
    longueurs = [2 ** e for e in (8, 10, 12, 14, 16, 18, 20)]
    # Le solveur de référence ne donne un seuil non vide que si √log2(B·n) dépasse 4·A·B environ :
    # avec A=1 et B=4, il faut n au-delà de 2^254. On l'observe donc à des longueurs bien plus grandes.
    grandes = [2 ** e for e in (250, 260, 300, 400, 600, 900)]
    print(f"Constantes d'essai : B={B}, p={P}, A={A}, b={PETIT_B}, δ={DELTA}, k={K}. D_n = 2^⌊n/4⌋.")
    for nom, (log_t, ordre, mode) in SOLVEURS.items():
        print(f"\nT(V) = {nom}")
        for n in (grandes if nom.startswith("2^(A") else longueurs):
            s = seuil(log_t, n)
            if s is None:
                print(f"  n=2^{int(lg(n)):<2}  ensemble vide")
            elif mode == "lin":
                taille = f"{s:<22d}" if s < 2 ** 64 else f"2^{lg(s):<20.3f}"
                print(f"  n=2^{int(lg(n)):<3} S_T={taille} S_T/ordre={s / ordre(n):.4f}")
            elif mode == "log":
                print(f"  n=2^{int(lg(n)):<2}  log2 S_T={lg(s) if s else float('-inf'):<14.3f} log2 S_T/ordre={lg(s) / ordre(n) if s else 0:.4f}")
            else:
                print(f"  n=2^{int(lg(n)):<2}  S_T={s}")
    table_demonstration()


if __name__ == "__main__":
    main()
