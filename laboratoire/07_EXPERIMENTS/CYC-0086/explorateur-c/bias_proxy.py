#!/usr/bin/env python3
"""Test de densité (proxy grand n) : circuits aléatoires de taille k, dix types
non dégénérés, sur n variables. Mesure la densité globale de F, la densité sur
la sphère S3(0) = {x : |x| = 3} et sur S2(0), et l'écart à 1/2.

Trois modèles de squelette :
  U : chaque porte lit deux fils distincts uniformes parmi les fils antérieurs ;
  C : chaque porte lit en priorité un fil encore non lu (toutes les portes
      servent, le circuit est connexe) ;
  D : la porte i lit la porte i-1 et un fil uniforme (circuit profond).
Ce sont des proxys de ν (uniforme sur les fonctions), pas ν lui-même.
"""
import random, sys, math
from itertools import combinations

TYPES = [1, 2, 4, 6, 7, 8, 9, 11, 13, 14]


def setup(n):
    N = 1 << n
    FULL = (1 << N) - 1
    xs = []
    for i in range(n):
        v = 0
        for x in range(N):
            if (x >> i) & 1:
                v |= 1 << x
        xs.append(v)
    s2 = 0; s3 = 0
    for x in range(N):
        w = bin(x).count('1')
        if w == 2: s2 |= 1 << x
        if w == 3: s3 |= 1 << x
    return N, FULL, xs, s2, s3


def gate(t, u, w, FULL):
    nu, nw = FULL & ~u, FULL & ~w
    f = 0
    if t & 1: f |= nu & nw
    if t & 2: f |= nu & w
    if t & 4: f |= u & nw
    if t & 8: f |= u & w
    return f


def sample(n, k, model, rng, N, FULL, xs):
    vals = list(xs)
    unread = []
    for i in range(k):
        W = len(vals)
        if model == 'U':
            a, b = rng.sample(range(W), 2)
        elif model == 'D':
            a = W - 1; b = rng.randrange(W - 1)
        else:  # C
            if len(unread) >= 2:
                a, b = rng.sample(unread, 2)
            elif len(unread) == 1:
                a = unread[0]; b = rng.choice([x for x in range(W) if x != a])
            else:
                a, b = rng.sample(range(W), 2)
            for z in (a, b):
                if z in unread: unread.remove(z)
            unread.append(W)
        t = rng.choice(TYPES)
        vals.append(gate(t, vals[a], vals[b], FULL))
    if model == 'C':
        # fold remaining unread gates into output by extra gates is avoided:
        # we keep the last gate as output (others may stay unread).
        pass
    return vals[-1]


def main():
    n = int(sys.argv[1]); reps = int(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(',')]
    models = sys.argv[4].split(',') if len(sys.argv) > 4 else ['U', 'C', 'D']
    rng = random.Random(86)
    N, FULL, xs, s2, s3 = setup(n)
    p = math.comb(n, 2); t = math.comb(n, 3)
    print(f"n={n} N={N} p={p} t={t}  écart-type sous l'uniforme : global {0.5/math.sqrt(N):.4f}, S2 {0.5/math.sqrt(p):.4f}, S3 {0.5/math.sqrt(t):.4f}")
    for model in models:
        for k in ks:
            g = []; d2 = []; d3 = []
            for _ in range(reps):
                F = sample(n, k, model, rng, N, FULL, xs)
                g.append(abs(bin(F).count('1') / N - 0.5))
                d2.append(abs(bin(F & s2).count('1') / p - 0.5))
                d3.append(abs(bin(F & s3).count('1') / t - 0.5))
            g.sort(); d3.sort()
            q = lambda L, a: L[int(a * (len(L) - 1))]
            frac = sum(1 for x in d3 if x >= 0.1) / reps
            print(f"{model} k={k:5d}  |d-1/2| global: méd {q(g,.5):.3f} q10 {q(g,.1):.3f}   S3: méd {q(d3,.5):.3f} q10 {q(d3,.1):.3f}  P(|S3-1/2|>=0.1)={frac:.3f}", flush=True)


if __name__ == '__main__':
    main()
