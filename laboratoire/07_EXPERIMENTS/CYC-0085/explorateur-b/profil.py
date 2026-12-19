"""CYC-0085, explorateur B : loi exacte du profil (degrés 2 et 3) sous l'uniforme
de E_j, distance à l'uniforme, kappa, marges ; variables inessentielles ; règles
Q et K. Arithmétique entière exacte (Fraction pour l'affichage).

Usage : python3 -B profil.py n [L]   (n = 2, 3, 4 : tous les j ; n = 5 : j <= L+1)
"""
import sys
from fractions import Fraction
from math import comb
from commun import charger, Profil, Regles


def tv_et_kappa(compte, T, b):
    """compte : dict valeur -> effectif (valeurs absentes = 0), T = total, b = bits.
    Renvoie (TV, kappa) exacts."""
    B = 1 << b
    absents = B - len(compte)
    s = sum(abs(c * B - T) for c in compte.values()) + absents * T
    tv = Fraction(s, 2 * T * B)
    mn = 0 if absents else min(compte.values())
    kappa = Fraction(mn * B, T)
    return tv, kappa


def tailles_basses(n, J):
    """|E_j(k)| pour k < n, j <= J (k = 0, 1 à la main ; sinon tables)."""
    E = {}
    E[0] = [2] * (J + 1)                       # constantes
    E[1] = [3] + [4] * J                       # 0, 1, x ; non x coûte 1
    for k in range(2, n):
        C, Jk = charger(k)
        hist = {}
        for c in C.values():
            hist[c] = hist.get(c, 0) + 1
        E[k] = [sum(v for c, v in hist.items() if c <= j) for j in range(J + 1)]
    return E


def main(n, L=None):
    C, J = charger(n, L)
    P = Profil(n)
    R = Regles(P)
    b = P.nbits
    print(f"===== n = {n} : p = {P.p}, t = {P.t}, p+t = {b}, coût maximal traité {J} =====")
    if hasattr(C, 'd'):
        parcout = C.d
    else:
        parcout = {}
        for f, c in C.items():
            parcout.setdefault(c, []).append(f)
    cumul = {}          # profil -> effectif (cumulé en j)
    cumq, cumc = {}, {}
    u12, t123 = 0, 0
    ness = [0] * (n + 1)   # nombre de F par nombre de variables essentielles
    ign_last = 0
    pas_lu = (1 << n) - 1
    E = tailles_basses(n, J)
    lignes = []
    qrej_prof = {}
    for j in range(J + 1):
        for f in parcout.get(j, []):
            s = P.pi(f)
            cumul[s] = cumul.get(s, 0) + 1
            sq = s & P.masque_quad
            sc = s & P.masque_cub
            cumq[sq] = cumq.get(sq, 0) + 1
            cumc[sc] = cumc.get(sc, 0) + 1
            if n >= 2 and P.u(s, 0, 1):
                u12 += 1
            if n >= 3 and P.tc(s, 0, 1, 2):
                t123 += 1
            e = P.essentielles(f)
            ness[bin(e).count('1')] += 1
            if not (e >> (n - 1)) & 1:
                ign_last += 1
        T = sum(cumul.values())
        tv, ka = tv_et_kappa(cumul, T, b)
        tvq, kaq = tv_et_kappa(cumq, T, P.p)
        tvc, kac = tv_et_kappa(cumc, T, P.t)
        # règles Q et K sur les profils atteints
        rq = sum(v for s, v in cumul.items() if not R.Q(s)) if n >= 2 else 0
        rk = sum(v for s, v in cumul.items() if not R.K(s)) if n >= 3 else 0
        toutes = ness[n]
        # identités : nu(x_n inessentielle) = |E_j(n-1)|/|E_j(n)|
        rho = Fraction(E[n - 1][j], T)
        ok_rho = (ign_last == E[n - 1][j])
        incl = sum((-1) ** (k + 1) * comb(n, k) * E[n - k][j] for k in range(1, n + 1))
        ok_incl = (incl == T - toutes)
        desc = Fraction(n + 1, n + j + 1) ** 2
        lignes.append((j, T, len(cumul), tv, ka, tvq, kaq, tvc, kac,
                       Fraction(u12, T), Fraction(t123, T) if n >= 3 else None,
                       Fraction(toutes, T), rho, ok_rho, ok_incl, desc,
                       Fraction(rq, T), Fraction(rk, T), list(ness)))
    print("j | |E_j| | profils atteints | Delta_j | kappa_j | Delta quad | kappa quad | Delta cub | kappa cub")
    for l in lignes:
        j, T, na, tv, ka, tvq, kaq, tvc, kac = l[:9]
        print(f"{j} | {T} | {na}/{1 << b} | {tv} ({float(tv):.6f}) | {ka} ({float(ka):.6f}) | "
              f"{float(tvq):.6f} | {kaq} ({float(kaq):.6f}) | {float(tvc):.6f} | {kac} ({float(kac):.6f})")
    print("j | nu(u_12=1) | nu(t_123=1) | part toutes essentielles A_j | rho_j=|E_j(n-1)|/|E_j(n)| "
          "| identité rho | incl.-excl. | ((n+1)/(n+j+1))^2 descriptions | n*rho_j | r_Q | r_K | effectifs par nb de var. essentielles")
    for l in lignes:
        (j, T, na, tv, ka, tvq, kaq, tvc, kac, pu, pt, A, rho, okr, oki, desc, rq, rk, ness_) = l
        print(f"{j} | {pu} ({float(pu):.6f}) | {pt if pt is None else f'{pt} ({float(pt):.6f})'} | "
              f"{A} ({float(A):.6f}) | {rho} ({float(rho):.6f}) | {okr} | {oki} | {float(desc):.6f} | "
              f"{float(n * rho):.4f} | {rq} | {rk} | {ness_}")


if __name__ == "__main__":
    n = int(sys.argv[1])
    L = int(sys.argv[2]) if len(sys.argv) > 2 else None
    main(n, L)
