"""CYC-0085, explorateur B : contrôles des règles Q et K (obligations O1, O2, O5).

1. Q et K acceptent tout profil à n = 4 et n = 5 (énumération exhaustive des
   2^p graphes et des 2^t profils cubiques).
2. Probabilité exacte d'acceptation sous l'uniforme : Q pour n = 4..7, K pour
   n = 5, 6 ; bornes d'union de l'énoncé.
3. Une variable inessentielle fait accepter Q et K (contrôle sur fonctions
   aléatoires à n = 6, 7, en plus de l'argument).
4. Tailles des DAG de Q et K (construction explicite comptée) face à nN.
Usage : python3 -B regles.py
"""
import random
from itertools import combinations
from math import comb
from fractions import Fraction
from commun import Profil, Regles


def acceptation_Q_exacte(n):
    P = Profil(n)
    R = Regles(P)
    quad_pos = [P.idx[(1 << i) | (1 << j)] for i, j in combinations(range(n), 2)]
    acc = 0
    for g in range(1 << P.p):
        s = 0
        for k, q in enumerate(quad_pos):
            if (g >> k) & 1:
                s |= 1 << q
        if R.Q(s):
            acc += 1
    return Fraction(acc, 1 << P.p)


def acceptation_K_exacte(n):
    P = Profil(n)
    R = Regles(P)
    cub_pos = [P.idx[(1 << i) | (1 << j) | (1 << k)] for i, j, k in combinations(range(n), 3)]
    acc = 0
    for g in range(1 << P.t):
        s = 0
        for k, q in enumerate(cub_pos):
            if (g >> k) & 1:
                s |= 1 << q
        if R.K(s):
            acc += 1
    return Fraction(acc, 1 << P.t)


def borne_Q(n):
    return min(1, n * (1 + (n - 1) + comb(n - 1, 2)) / 2 ** (n - 1) + comb(n, 2) * (n - 1) / 2 ** (n - 2))


def borne_K(n):
    M = comb(n - 3, 2)
    return min(1, 3 * comb(n, 2) * (n - 2) / 2 ** M)


def taille_Q(n):
    return 5 * n * (n - 1) + comb(n, 2) * 4 * (n - 2) + n + comb(n, 2) - 1


def taille_K(n):
    M = comb(n - 3, 2)
    tr = comb(n, 2) * (n - 2)
    return 3 * comb(n, 3) + tr * (4 * M - 1) + tr - 1


def main():
    print("1-2. Acceptation exacte sous l'uniforme du profil, bornes d'union de l'énoncé")
    for n in range(4, 8):
        a = acceptation_Q_exacte(n)
        print(f"   Q, n={n} : U(Q accepte) = {a} = {float(a):.6f} ; borne d'union {borne_Q(n):.4f}")
    for n in (4, 5, 6):
        a = acceptation_K_exacte(n)
        print(f"   K, n={n} : M={comb(n-3,2)} ; U(K accepte) = {a} = {float(a):.6f} ; borne d'union {borne_K(n):.4g}")
    print("   bornes d'union aux grandes longueurs :")
    for n in (10, 15, 20, 25, 30, 40, 49, 60, 103):
        print(f"     n={n} : borne Q {borne_Q(n):.3g} ; borne K {borne_K(n):.3g}")
    print("3. Variable inessentielle => Q et K acceptent (fonctions aléatoires, x_i forcée inessentielle)")
    rng = random.Random(85)
    for n in (6, 7):
        P = Profil(n)
        R = Regles(P)
        N = 1 << n
        ok = 0
        S = 300
        for _ in range(S):
            i = rng.randrange(n)
            f0 = rng.getrandbits(N)
            # forcer f(x) = f(x avec x_i = 0)
            f = 0
            for x in range(N):
                if (f0 >> (x & ~(1 << i))) & 1:
                    f |= 1 << x
            assert not (P.essentielles(f) >> i) & 1
            s = P.pi(f)
            if R.Q(s) and R.K(s):
                ok += 1
        print(f"   n={n} : {ok}/{S} acceptées par Q et K")
    print("   témoin : fonctions aléatoires sans contrainte (taux d'acceptation)")
    for n in (6, 7, 8):
        P = Profil(n)
        R = Regles(P)
        S = 300
        aq = ak = 0
        for _ in range(S):
            s = P.pi(rng.getrandbits(1 << n))
            aq += R.Q(s)
            ak += R.K(s)
        print(f"   n={n} : Q accepte {aq}/{S}, K accepte {ak}/{S}")
    print("4. Tailles des DAG (construction comptée) face au budget nN")
    prem = None
    for n in range(4, 80):
        ok = taille_Q(n) <= n * 2 ** n and taille_K(n) <= n * 2 ** n
        if ok and prem is None:
            prem = n
        if not ok:
            prem = None
        if n in (5, 10, 15, 16, 17, 18, 20, 49):
            print(f"   n={n} : |Q| <= {taille_Q(n)}, |K| <= {taille_K(n)}, nN = {n * 2 ** n}, ok {ok}")
    print(f"   premier n à partir duquel les deux tailles restent <= nN (jusqu'à 79) : {prem}")


if __name__ == "__main__":
    main()
