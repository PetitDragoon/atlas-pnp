#!/usr/bin/env python3
"""Régime « lecture unique » (k fixé, n -> infini) : loi exacte de r(F) sous
l'uniforme des fonctions lues une fois sur N = k+1 variables, toutes
essentielles, via r(F) = 2^(k-1) * prod_{noeuds canoniques} (2d-3)!!.

On compte les fonctions modulo négation de la sortie (le facteur 2 ne change
ni Λ ni la loi de log r). Valeur suivie : prod (2d-3)!! (sans 2^(k-1)).
"""
import math, sys
from collections import defaultdict


def dfact(d):  # (2d-3)!!
    v = 1
    for x in range(1, 2 * d - 2, 2):
        v *= x
    return v


def conv(A, B, mult=1):
    C = defaultdict(int)
    for a, ca in A.items():
        for b, cb in B.items():
            C[a * b] += ca * cb * mult
    return C


def add(A, B, s=1):
    C = defaultdict(int, A)
    for b, cb in B.items():
        C[b] += cb * s
    return C


def scale_val(A, f):
    return {a * f: c for a, c in A.items()}


def compute(Nmax):
    At = {}; Xt = {}
    BX = {1: {1: 1}}; BA = {1: {1: 2}}
    for N in range(2, Nmax + 1):
        # partitions of [N] into d>=2 blocks, blocks of size < N
        def parts(B):
            # P[d][M] for M<=N
            P = [defaultdict(dict) for _ in range(N + 1)]
            P[0][0] = {1: 1}
            for d in range(1, N + 1):
                for M in range(1, N + 1):
                    acc = defaultdict(int)
                    for j in range(1, M + 1):
                        if j not in B:  # block size N not allowed (only j<N)
                            continue
                        prev = P[d - 1].get(M - j)
                        if not prev:
                            continue
                        c = math.comb(M - 1, j - 1)
                        for a, ca in B[j].items():
                            for b, cb in prev.items():
                                acc[a * b] += c * ca * cb
                    if acc:
                        P[d][M] = dict(acc)
            return P
        PX = parts(BX); PA = parts(BA)
        x = defaultdict(int); a = defaultdict(int)
        for d in range(2, N + 1):
            for v, c in PX[d].get(N, {}).items():
                x[v * dfact(d)] += c
            for v, c in PA[d].get(N, {}).items():
                a[v * dfact(d)] += c
        Xt[N] = dict(x); At[N] = dict(a)
        BX[N] = dict(a)
        BA[N] = dict(add(a, {k: 2 * v for k, v in x.items()}))
    return At, Xt


def stats(D):
    tot = sum(D.values())
    mean = sum(v * c for v, c in D.items()) / tot
    lam = 0.5 * sum(c * abs(v / mean - 1) for v, c in D.items()) / tot
    ml = sum(c * math.log(v) for v, c in D.items()) / tot
    vl = sum(c * (math.log(v) - ml) ** 2 for v, c in D.items()) / tot
    return tot, mean, lam, ml, vl


if __name__ == '__main__':
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    At, Xt = compute(Nmax)
    print("N k  #fonctions(x2)  Lambda  E[log r~]  Var[log r~]  Var/k  ndistinct")
    for N in range(2, Nmax + 1):
        D = add(At[N], Xt[N])
        tot, mean, lam, ml, vl = stats(D)
        k = N - 1
        print(N, k, 2 * tot, round(lam, 5), round(ml, 4), round(vl, 5), round(vl / k, 5), len(D))
