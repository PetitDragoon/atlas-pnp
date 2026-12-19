"""CYC-0086, explorateur B : contrôle du lemme de transfert (O2) sur les cas finis.

Pour chaque k : Delta=_k = TV(pi_* nu=_k, U), TV(pi_* rho_k, U), Lambda_k, et la
vérification de TV(pi_* nu=_k, U) <= Lambda_k + TV(pi_* rho_k, U).
Pour chaque m : Delta_m = TV(pi_* nu_m, U) (nu uniforme sur E_m), à comparer aux
tables du cycle 85, et la borne theta + max_{m-d<j<=m}(Lambda_j + TV(pi_* rho_j, U)).
Usage : python3 -B transfert.py n kmax
"""
import json
import sys
from fractions import Fraction
from moteur import Moteur, Profil


def main():
    n, kmax = int(sys.argv[1]), int(sys.argv[2])
    M = Moteur(n)
    P = Profil(n)
    FULL = M.FULL
    Q = 1 << P.dim
    d = 2 * (n * (n - 1) // 2) + 3 * (n * (n - 1) * (n - 2) // 6)
    lois_nu = {}   # k -> dict profil -> nb de fonctions
    lois_rho = {}  # k -> dict profil -> somme des r
    tailles = {}
    # k = 0 : 0, 1, x_i ; r sans objet (pas de circuit), on ne met que nu
    l0 = {}
    for f in [0, FULL] + list(M.X):
        y = P.pi(f)
        l0[y] = l0.get(y, 0) + 1
    lois_nu[0] = l0
    tailles[0] = n + 2
    for k in range(1, kmax + 1):
        ln, lr = {}, {}
        if k == 1:
            for f, (r, ro) in json.load(open(f"brute_n{n}_k1_brut.json")).items():
                y = P.pi(int(f))
                ln[y] = ln.get(y, 0) + 1
                lr[y] = lr.get(y, 0) + r
        else:
            for o in json.load(open(f"resultats_n{n}_k{k}.json")):
                r = (1 << (k - 1)) * o['rprime']
                orb = {M.agir(s, o['rep']) for s in range(len(M.G))}
                assert len(orb) == o['taille']
                for g in orb:
                    for f in (g, g ^ FULL):
                        y = P.pi(f)
                        ln[y] = ln.get(y, 0) + 1
                        lr[y] = lr.get(y, 0) + r
        lois_nu[k] = ln
        lois_rho[k] = lr
        tailles[k] = sum(ln.values())

    def tv_u(loi):
        N = sum(loi.values())
        s = sum(abs(Fraction(c, N) - Fraction(1, Q)) for c in loi.values())
        s += Fraction(Q - len(loi), Q)
        return s / 2

    def tv(l1, l2):
        N1, N2 = sum(l1.values()), sum(l2.values())
        cles = set(l1) | set(l2)
        return sum(abs(Fraction(l1.get(y, 0), N1) - Fraction(l2.get(y, 0), N2)) for y in cles) / 2

    lam = {}
    tvr = {}
    for k in range(1, kmax + 1):
        dn = tv_u(lois_nu[k])
        dr = tv_u(lois_rho[k])
        dnr = tv(lois_nu[k], lois_rho[k])
        o = json.load(open(f"resultats_n{n}_k{k}.json")) if k >= 2 else None
        # Lambda depuis les orbites
        if k >= 2:
            S = sum(2 * x['taille'] * x['rprime'] for x in o)
            N = sum(2 * x['taille'] for x in o)
            L = sum(Fraction(2 * x['taille']) * abs(Fraction(1, N) - Fraction(x['rprime'], S)) for x in o) / 2
        else:
            d1 = json.load(open(f"brute_n{n}_k1_brut.json"))
            S = sum(v[0] for v in d1.values())
            N = len(d1)
            L = sum(abs(Fraction(1, N) - Fraction(v[0], S)) for v in d1.values()) / 2
        lam[k] = L
        tvr[k] = dr
        ok = dn <= L + dr
        print(f"n={n} k={k}: Delta=_k={float(dn):.4f}  TV(pi rho,U)={float(dr):.4f}  Lambda={float(L):.4f}  "
              f"TV(pi nu=,pi rho)={float(dnr):.4f} <= Lambda : {dnr <= L} ; Delta=_k <= Lambda+TV(pi rho,U) : {ok}")
    # Delta_m pour nu uniforme sur E_m
    cum = {}
    for m in range(0, kmax + 1):
        for y, c in lois_nu[m].items():
            cum[y] = cum.get(y, 0) + c
        Dm = tv_u(cum)
        Em = sum(cum.values())
        if m >= 1:
            # convexité : Delta_m <= sum_j w_j TV(pi nu=_j, U) <= w_0 TV_0 + sum_{j>=1} w_j (Lambda_j + TV(pi rho_j, U))
            tv0 = tv_u(lois_nu[0])
            borne = Fraction(tailles[0], Em) * tv0 + sum(Fraction(tailles[j], Em) * (lam[j] + tvr[j]) for j in range(1, m + 1))
            conv = Fraction(tailles[0], Em) * tv0 + sum(Fraction(tailles[j], Em) * tv_u(lois_nu[j]) for j in range(1, m + 1))
            print(f"n={n} m={m}: |E_m|={Em}  Delta_m={Dm} ({float(Dm):.6f}) <= convexite {float(conv):.4f} <= "
                  f"transfert {float(borne):.4f} : {Dm <= conv <= borne}")


if __name__ == '__main__':
    main()
