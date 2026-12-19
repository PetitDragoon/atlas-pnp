"""CYC-0066 · Contrôles exacts des deux tables de la démonstration.

1. Descente dans E avec perte, solveur T(v) = 2^((log2 v)^k) : après bourrage de n à m = n^k,
   la borne lue à la longueur m est U_T(m^(1/k)) = U_T(n), et U_T(n) = 2^(n^(1/k)) quand n = h^k.
   Donc log2 de la borne = m^(1/k^2) aux longueurs m = h^(k^2).
2. Témoins faciles avec perte F(n, s) ≤ s^p : le seuil transmis est s = (budget)^(1/p).
   On contrôle pour quels p le seuil reste au-dessus de la garantie triviale 2n − 1.
Arithmétique entière exacte pour (1) ; comparaison de logarithmes pour (2).

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0066/pertes.py
"""
import math


def u_quasi(n, k):
    """Plus grand v ≤ 2^n, puissance de deux ou non, tel que (log2 v)^k ≤ n : v = 2^⌊n^(1/k)⌋ pour v = 2^e."""
    e = 0
    while (e + 1) ** k <= n and e + 1 <= n:
        e += 1
    return e  # exposant maximal : toute puissance 2^e avec e^k ≤ n est admise, 2^(e+1) ne l'est pas


print("1. Descente dans E avec perte, T(v) = 2^((log2 v)^k)")
for k in (2, 3):
    for h in (2, 3, 5, 8):
        n = h ** k; m = n ** k
        e = u_quasi(n, k)
        print(f"   k={k} h={h:<2} n=h^k={n:<5} m=n^k={m:<8} log2 U_T(n)={e:<3} m^(1/k²)={h}  égal : {e == h}")

print("\n2. Témoins faciles, perte s ↦ s^p : rapport du seuil transmis à la garantie triviale 2n−1")
budgets = {
    "n·√log n": lambda lg_n: lg_n + 0.5 * math.log2(lg_n),
    "n·log n": lambda lg_n: lg_n + math.log2(lg_n),
    "n^(1/δ), δ=1/3": lambda lg_n: 3 * lg_n,
    "n^(1/δ), δ=2/3": lambda lg_n: 1.5 * lg_n,
}
for nom, lg_budget in budgets.items():
    for p in (1, 1.25, 2, 3):
        lignes = []
        for lg_n in (20, 100, 1000):
            lg_seuil = lg_budget(lg_n) / p
            lignes.append(f"n=2^{lg_n}: 2^{lg_seuil - (lg_n + 1):+.1f}")
        tendance = "au-dessus" if lg_budget(1000) / p > 1001 else "en dessous"
        print(f"   {nom:<16} p={p:<4} " + "  ".join(lignes) + f"   → {tendance} du trivial à n=2^1000")
