"""CYC-0098 · B · tailles des systèmes XY = I_{n+1}, graduation complète.

Un monôme équilibré (graduation intérieure) est une suite, pour k = 1..n, de couples
(A_k, B_k) de multi-ensembles de même taille : A_k = lignes i des x_{i,k}, B_k = colonnes j
des y_{k,j}. Poids extérieur nul : union de A_k = union de B_k.
Usage : python3 -I compter.py n smax
"""
import sys
from math import comb


def multichoose(N, d):
    return comb(N + d - 1, d)


def compte(n, s):
    # nombre de monômes équilibrés (intérieur) de degré 2s, poids extérieur quelconque
    N = n + 1
    # polynôme en t : sum_d multichoose(N,d)^2 t^d, puissance n
    base = [multichoose(N, d) ** 2 for d in range(s + 1)]
    poly = [1] + [0] * s
    for _ in range(n):
        new = [0] * (s + 1)
        for a, ca in enumerate(poly):
            if ca:
                for b in range(s + 1 - a):
                    new[a + b] += ca * base[b]
        poly = new
    return poly[s]


if __name__ == "__main__":
    n, smax = int(sys.argv[1]), int(sys.argv[2])
    for s in range(smax + 1):
        print(n, s, "deg", 2 * s, "équilibrés intérieurs", compte(n, s))
