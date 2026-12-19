"""CYC-0086, explorateur B : tranche de lecture unique (O4), loi exacte de r.

Pour L variables (L = k + 1), les fonctions de complexité k qui lisent les L
variables sont les fonctions de lecture unique sur L variables (rapport, O4).
Leur arbre canonique : noeuds XOR (enfants : feuilles ou noeuds ET) et noeuds
ET (enfants : feuilles ou XOR, deux polarités ; noeuds ET, une polarité, la
forme « OU »). r(F) = 2^(k-1) * prod_noeuds (2d - 3)!!.

Calcule, par séries génératrices exponentielles (exact, entiers), pour chaque L :
le nombre f(L) de fonctions, Lambda_L = TV(uniforme, pondérée par r), CV, Var ln r.
Contrôles : f(3) = 114, f(4) = 2154, f(5) = 56946 (tables du moteur).
Usage : python3 -B lecture_unique.py Lmax
"""
import math
import sys
from fractions import Fraction
from math import comb


def dfi(d):  # (2d-3)!!
    r = 1
    for i in range(1, 2 * d - 2, 2):
        r *= i
    return r


def ajouter(dst, src, facteur=1, mult=1):
    for v, c in src.items():
        key = v * mult
        dst[key] = dst.get(key, 0) + c * facteur


def conv(a, b, facteur):
    r = {}
    for v1, c1 in a.items():
        for v2, c2 in b.items():
            key = v1 * v2
            r[key] = r.get(key, 0) + c1 * c2 * facteur
    return r


def main(Lmax):
    LEAF = {1: {1: 1}}
    XC = {}
    AC = {}
    CX = {}
    CA = {}
    SX = {}  # SX[(d, L)]
    SA = {}
    CX[1] = {1: 1}
    CA[1] = {1: 2}
    SX[(1, 1)] = CX[1]
    SA[(1, 1)] = CA[1]
    print("L  f(L)  Lambda  CV  Var_ln_r  E_ln_r  nb_valeurs")
    for L in range(2, Lmax + 1):
        # ensembles de d >= 2 blocs (blocs de taille < L)
        xc = {}
        ac = {}
        for d in range(2, L + 1):
            sx = {}
            sa = {}
            for j in range(1, L - d + 2):
                if (d - 1, L - j) not in SX:
                    continue
                f = comb(L - 1, j - 1)
                for v, c in conv(CX[j], SX[(d - 1, L - j)], f).items():
                    sx[v] = sx.get(v, 0) + c
                for v, c in conv(CA[j], SA[(d - 1, L - j)], f).items():
                    sa[v] = sa.get(v, 0) + c
            SX[(d, L)] = sx
            SA[(d, L)] = sa
            ajouter(xc, sx, 1, dfi(d))
            ajouter(ac, sa, 1, dfi(d))
        XC[L] = xc
        AC[L] = ac
        CX[L] = dict(ac)
        CA[L] = {}
        ajouter(CA[L], xc, 2)
        ajouter(CA[L], ac, 1)
        SX[(1, L)] = CX[L]
        SA[(1, L)] = CA[L]
        # loi des fonctions : 2 fonctions par classe
        loi = {}
        ajouter(loi, xc, 2)
        ajouter(loi, ac, 2)
        N = sum(loi.values())
        S = sum(v * c for v, c in loi.items())
        moy = Fraction(S, N)
        lam = sum(c * max(Fraction(0), 1 - v / moy) for v, c in loi.items()) / N
        var = Fraction(sum(c * v * v for v, c in loi.items()), N) - moy * moy
        ml = sum(c * math.log(v) for v, c in loi.items()) / N
        vl = sum(c * (math.log(v) - ml) ** 2 for v, c in loi.items()) / N
        print(f"{L:2d} {N} {float(lam):.4f} {math.sqrt(var)/float(moy):.3f} {vl:.4f} {ml:.3f} {len(loi)}", flush=True)
        if L == 3:
            assert N == 114
        if L == 4:
            assert N == 2154
        if L == 5:
            assert N == 56946


if __name__ == '__main__':
    main(int(sys.argv[1]))
