"""Contrôle : l'énumération de stab.py coïncide, à un scalaire près, avec
l'ensemble défini dans l'énoncé : 1_A(x) i^{l(x)} (-1)^{q(x)}, A affine,
l forme linéaire sur F_2^n lue comme entier 0/1, q polynôme de degré <= 2
(constante comprise).  Énumération directe, sans paramétrage."""
import sys
from itertools import combinations
from stab import stabilizer_states, normalize


def affine_subspaces(n):
    N = 1 << n
    res = set()
    # sous-espaces linéaires : clôture de toutes les familles
    lin = set()
    for r in range(n + 1):
        for fam in combinations(range(1, N), r):
            S = {0}
            for v in fam:
                S |= {s ^ v for s in S}
            lin.add(frozenset(S))
    for L in lin:
        for x0 in range(N):
            res.add(frozenset(x0 ^ s for s in L))
    return res


def direct(n):
    N = 1 << n
    pairs = list(combinations(range(n), 2))
    out = set()
    qs = []
    for cst in range(2):
        for r in range(1 << n):
            for c in range(1 << len(pairs)):
                qs.append((cst, r, c))
    qval = []
    for cst, r, c in qs:
        row = []
        for x in range(N):
            v = cst + bin(x & r).count("1")
            for j, (a, b) in enumerate(pairs):
                if (c >> j) & 1 and (x >> a) & 1 and (x >> b) & 1:
                    v += 1
            row.append(v & 1)
        qval.append(row)
    for A in affine_subspaces(n):
        for lm in range(1 << n):
            lv = [bin(x & lm).count("1") & 1 for x in range(N)]
            for row in qval:
                vec = [((lv[x] + 2 * row[x]) & 3) if x in A else -1 for x in range(N)]
                out.add(normalize(vec))
    return out


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for n in range(1, nmax + 1):
        D = direct(n)
        S = set(stabilizer_states(n))
        print(f"n={n} : énoncé {len(D)} termes, stab.py {len(S)} termes, égaux : {D == S}")
