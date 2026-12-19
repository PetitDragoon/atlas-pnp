#!/usr/bin/env python3
"""Variante base des huit types « ET » seuls : arbres canoniques ET/OU
alternés ; même formule r = 2^(k-1) prod (2d-3)!!."""
import math, sys
from collections import defaultdict
from readonce import dfact, stats
def compute(Nmax):
    At = {}; BA = {1: {1: 2}}
    for N in range(2, Nmax + 1):
        P = [dict() for _ in range(N + 1)]; P[0][0] = {1: 1}
        for d in range(1, N + 1):
            for M in range(1, N + 1):
                acc = defaultdict(int)
                for j in range(1, M + 1):
                    if j not in BA: continue
                    prev = P[d - 1].get(M - j)
                    if not prev: continue
                    c = math.comb(M - 1, j - 1)
                    for a, ca in BA[j].items():
                        for b, cb in prev.items():
                            acc[a * b] += c * ca * cb
                if acc: P[d][M] = dict(acc)
        a = defaultdict(int)
        for d in range(2, N + 1):
            for v, c in P[d].get(N, {}).items():
                a[v * dfact(d)] += c
        At[N] = dict(a); BA[N] = dict(a)
    return At
Nmax = int(sys.argv[1])
At = compute(Nmax)
for N in range(2, Nmax + 1):
    tot, mean, lam, ml, vl = stats(At[N])
    if N <= 6 or N % 4 == 0:
        print(N, N - 1, 2 * tot, round(lam, 5), round(vl, 5), round(vl / (N - 1), 5))
