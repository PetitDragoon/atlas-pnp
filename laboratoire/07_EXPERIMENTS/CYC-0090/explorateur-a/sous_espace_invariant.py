"""Écritures restreintes aux termes invariants par GL(k,2) dans chaque bloc.

Un terme élémentaire g sur (F_2^k)^m invariant par GL(k,2) dans chaque bloc
ne dépend que de (1[x_1 != 0], ..., 1[x_m != 0]) : g = G o pi avec
G : {0,1}^m -> C.  On énumère toutes les fonctions G à valeurs dans
{0, +-1, +-i} (une fonction élémentaire, à scalaire près, prend ses valeurs
non nulles dans {+-1, +-i}), on relève sur 2^{km} points et on garde
celles qui sont élémentaires (test direct de la définition).  Puis on
cherche le plus petit r tel que C_k^{(x)m} = G_cible o pi soit combinaison
de r termes de cette famille (relèvement injectif : le rang se lit sur C^{2^m}).

Restriction nommée : ce n'est PAS R(k, m), seulement le rang dans la
famille des termes invariants par GL(k,2)^m.
"""
import sys
from itertools import product, combinations
from certif import rank_exact

UNIT = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}


def is_elementary(vals, n):
    """vals : liste de 2^n couples (re, im) entiers.  Test de la définition."""
    N = 1 << n
    S = [x for x in range(N) if vals[x] != (0, 0)]
    if not S:
        return False
    k = len(S).bit_length() - 1
    if 1 << k != len(S):
        return False
    a0 = S[0]
    D = set(a0 ^ s for s in S)
    for u in D:
        for v in D:
            if u ^ v not in D:
                return False
    # base de la direction
    basis = []
    span = {0}
    for u in sorted(D):
        if u not in span:
            basis.append(u)
            span |= {s ^ u for s in span}
    assert len(basis) == k
    # rapports f(x)/f(a0) : doivent être des unités i^e
    c = vals[a0]
    norm = c[0] * c[0] + c[1] * c[1]
    e = {}
    for t in range(1 << k):
        x = a0
        for j in range(k):
            if (t >> j) & 1:
                x ^= basis[j]
        v = vals[x]
        # v / c = v * conj(c) / norm
        re = v[0] * c[0] + v[1] * c[1]
        im = v[1] * c[0] - v[0] * c[1]
        if (re, im) == (norm, 0):
            e[t] = 0
        elif (re, im) == (0, norm):
            e[t] = 1
        elif (re, im) == (-norm, 0):
            e[t] = 2
        elif (re, im) == (0, -norm):
            e[t] = 3
        else:
            return False
    # e(t) = l(t) + 2 q(t) mod 4, l linéaire, q quadratique sans constante
    lmask = sum(((e[1 << j] & 1) << j) for j in range(k))
    for t in range(1 << k):
        if (e[t] & 1) != (bin(t & lmask).count("1") & 1):
            return False
    q = {t: ((e[t] - (bin(t & lmask).count("1") & 1)) // 2) & 1 for t in range(1 << k)}
    # q quadratique : la dérivée troisième est nulle
    for t in range(1 << k):
        for a, b, cc in combinations(range(k), 3):
            if (t >> a) & 1 or (t >> b) & 1 or (t >> cc) & 1:
                continue
            A, B, C = 1 << a, 1 << b, 1 << cc
            s = q[t] ^ q[t ^ A] ^ q[t ^ B] ^ q[t ^ C] ^ q[t ^ A ^ B] ^ q[t ^ A ^ C] ^ q[t ^ B ^ C] ^ q[t ^ A ^ B ^ C]
            if s:
                return False
    return True


def lift(G, k, m):
    N = 1 << (k * m)
    mask = (1 << k) - 1
    out = []
    for x in range(N):
        a = 0
        for j in range(m):
            if (x >> (k * j)) & mask:
                a |= 1 << j
        out.append(G[a])
    return out


def invariant_terms(k, m):
    M = 1 << m
    vals = [(0, 0)] + list(UNIT.values())
    terms = []
    seen = set()
    for G in product(range(5), repeat=M):
        if all(g == 0 for g in G):
            continue
        # normalisation : première valeur non nulle = 1
        first = next(g for g in G if g)
        if first != 1:
            continue
        Gv = [vals[g] for g in G]
        if is_elementary(lift(Gv, k, m), k * m):
            terms.append(tuple(Gv))
    return terms


def min_rank(target, terms, rmax):
    for r in range(1, rmax + 1):
        for comb in combinations(range(len(terms)), r):
            rows = [list(terms[j]) for j in comb]
            if rank_exact(rows + [target]) == rank_exact(rows):
                return r, comb
    return None, None


if __name__ == "__main__":
    for k, m in [(2, 2), (3, 2), (2, 3)]:
        T = invariant_terms(k, m)
        target = [(1, 0) if a == (1 << m) - 1 else (0, 0) for a in range(1 << m)]
        r, comb = min_rank(target, T, 5)
        print(f"k={k}, m={m} : {len(T)} termes invariants (à scalaire près) ; "
              f"rang de C_{k}^(x){m} dans cette famille : {r}")
        for j in comb:
            print("   ", T[j])
