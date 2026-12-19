#!/usr/bin/env python3
"""CYC-0086 A : une fonction F peut-elle s'ecrire p(x_A) q(x_B) ET non F = p'(x_A') q'(x_B'),
tous facteurs non constants, {A,B} et {A',B'} partitions de [n] ? Controle exhaustif n <= 5."""
import sys, itertools
from enum_min import setup

def splits(n):
    out = []
    for mask in range(1, (1 << n) - 1):
        if mask & 1:  # A contient la variable 0 : chaque partition une fois
            A = [i for i in range(n) if (mask >> i) & 1]
            B = [i for i in range(n) if not (mask >> i) & 1]
            out.append((A, B))
    return out

def embed(tab, vars_, n):
    N = 1 << n; F = 0
    for p in range(N):
        idx = 0
        for j, v in enumerate(vars_):
            if (p >> v) & 1: idx |= 1 << j
        if (tab >> idx) & 1: F |= 1 << p
    return F

def is_product(F, n, A, B, N):
    """F = p(x_A) q(x_B) avec p, q non constants ?  (F != 0)"""
    if F == 0: return False
    # support produit : proj_A x proj_B
    supp = [p for p in range(N) if (F >> p) & 1]
    mA = sum(1 << v for v in A); mB = sum(1 << v for v in B)
    PA = {p & mA for p in supp}; PB = {p & mB for p in supp}
    if len(PA) * len(PB) != len(supp): return False
    # non constants : projections strictes
    return len(PA) < (1 << len(A)) and len(PB) < (1 << len(B))

def main(n):
    N, FULL, xs = setup(n)
    sp = splits(n)
    seen = set(); bad = 0; tested = 0
    for A, B in sp:
        ea = embed_all(A, n); eb = embed_all(B, n)
        for pa in ea:
            for qb in eb:
                F = pa & qb
                if F in seen: continue
                seen.add(F); tested += 1
                G = F ^ FULL
                for A2, B2 in sp:
                    if is_product(G, n, A2, B2, N):
                        bad += 1
                        print("contre-exemple", bin(F), A, B, A2, B2); break
    print(f"n={n} : {tested} produits testes, {bad} dont la negation est aussi un produit")

def embed_all(A, n):
    k = len(A)
    return [embed(t, A, n) for t in range(1, (1 << (1 << k)) - 1)]

if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): main(n)
