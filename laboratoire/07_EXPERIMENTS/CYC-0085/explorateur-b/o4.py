"""CYC-0085, explorateur B : obligation O4 en petit (n = 3, 4).

Pour une petite famille P de polynômes (P = vect{x1x2} ou vect{x1x2, x1x2x3}),
projection pi_P (coefficients correspondants), coût de translation d_P
(d = 2 par monôme quadratique, 3 par monôme cubique, comme dans C-129) :
  kappa_P(j)  = 2^|P| min_y nu_j(pi_P = y)        (valeur exacte)
  theta(j)    = |E_{j-d}| / |E_j|                   (borne de C-129)
  classes(j)  = 2^|P| c_{j-d} / |E_j|, c = nombre de classes F + P rencontrées
                par E_{j-d}                           (borne raffinée, prouvée)
Contrôle : theta <= classes <= kappa et classes <= 1.
Aussi : pas de la proposition 3 (C-488) N|E_{j-n}| <= |E_j| log2|E_j| et le mur
|E_{j-k}|/|E_j| <= (log2|E_j|/N)^floor(k/n), pour tout k.
"""
from fractions import Fraction
from math import log2
from commun import charger


def mono(n, S):
    N = 1 << n
    m = sum(1 << i for i in S)
    return sum(1 << x for x in range(N) if x & m == m)


def coef(f, n, S):
    m = sum(1 << i for i in S)
    r = 0
    for x in range(1 << n):
        if x & m == x:
            r ^= (f >> x) & 1
    return r


def main():
    for n in (3, 4):
        C, J = charger(n)
        N = 1 << n
        E = [sum(1 for c in C.values() if c <= j) for j in range(J + 1)]
        Ej = lambda j: 0 if j < 0 else (E[j] if j <= J else 1 << N)
        print(f"===== n = {n} : |E_j| = {E} =====")
        for nom, Ss in (("u12", [(0, 1)]), ("u12,t123", [(0, 1), (0, 1, 2)])):
            d = sum(2 if len(S) == 2 else 3 for S in Ss)
            gens = [mono(n, S) for S in Ss]
            Pset = [0]
            for g in gens:
                Pset = Pset + [h ^ g for h in Pset]
            print(f"  P = vect{nom}, |P| = {len(Pset)}, d_P = {d}")
            print("   j | kappa_P exact | theta | classes 2^|P| c/|E_j| | theta<=classes<=kappa")
            for j in range(J + 1):
                T = Ej(j)
                cnt = {}
                for f, c in C.items():
                    if c <= j:
                        y = tuple(coef(f, n, S) for S in Ss)
                        cnt[y] = cnt.get(y, 0) + 1
                B = len(Pset)
                mn = min(cnt.get(y, 0) for y in [tuple((b >> i) & 1 for i in range(len(Ss))) for b in range(B)])
                kappa = Fraction(B * mn, T)
                theta = Fraction(Ej(j - d), T)
                vus = set()
                for f, c in C.items():
                    if c <= j - d:
                        vus.add(min(f ^ h for h in Pset))
                cl = Fraction(B * len(vus), T)
                print(f"   {j} | {kappa} ({float(kappa):.4f}) | {float(theta):.4f} | {float(cl):.4f} | "
                      f"{theta <= cl <= kappa and cl <= 1}")
        # mur des injections
        viol = []
        for j in range(J + 1):
            for k in range(0, j + 1):
                q = k // n
                lhs = Ej(j - k) / Ej(j)
                rhs = (log2(Ej(j)) / N) ** q
                if lhs > rhs + 1e-12:
                    viol.append((j, k))
        print(f"  mur |E_(j-k)|/|E_j| <= (log2|E_j|/N)^floor(k/n), tous j <= {J}, k <= j : violations {viol}")


if __name__ == "__main__":
    main()
