"""Contrôle de e4_coupe par force brute (tous les S), pour les petits G*. Usage : python3 -B e4_coupe_force_brute.py"""
from e4_dual import dual
for (k, r) in [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 2), (4, 1), (2, 3), (3, 2)]:
    n, F, E, fe, charge, ad = dual(k, r)
    V = len(F)
    best = {}
    for S in range(1 << V):
        c = sum(1 for a, b in ad if ((S >> a) ^ (S >> b)) & 1)
        s = bin(S).count("1")
        if c < best.get(s, 10**9):
            best[s] = c
    eq = min(c for s, c in best.items() if 4 * s > V and 4 * (V - s) > V)
    print(f"({k},{r}) V={V} coupe équilibrée min (force brute) = {eq}, bissection = {best[V // 2]}", flush=True)
