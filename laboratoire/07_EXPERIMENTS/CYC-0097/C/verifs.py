"""Vérifications : Z_max, variantes sans masque / sans carrés, B^K, P(Z) à poids 3^i,
contre-exemple de Fano dans B^3, recherche de D par sous-cubes."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, combinations
from semirings import *

NEG = None  # -infini


def Zmax(lo=-2, hi=2):
    E = [NEG] + list(range(lo, hi + 1))
    add = lambda x, y: y if x is NEG else (x if y is NEG else max(x, y))
    mul = lambda x, y: NEG if (x is NEG or y is NEG) else x + y
    return SR("Zmax", E, add, mul, NEG, 0)


def check_zmax():
    S = Zmax(-2, 2)
    for n in (1, 2):
        bad = 0
        for z in product(S.E, repeat=2 * n):
            D = D_of(S, n, z)
            cond = all(z[2 * i] != z[2 * i + 1] for i in range(n))
            pred = [tuple(0 if (z[2 * i + 1] is NEG or (z[2 * i] is not NEG and z[2 * i] > z[2 * i + 1])) else 1 for i in range(n))] if cond else []
            if sorted(D) != sorted(pred):
                bad += 1
        print(f"Zmax [-2,2], n={n}: désaccords avec la description = {bad}")


def variants():
    for mk in ALL:
        S = mk()
        r = {}
        for n in (1, 2):
            m1 = max(len(D_of(S, n, z, mask=False)) for z in product(S.E, repeat=2 * n))
            m2 = max(len(D_of(S, n, z, square=False)) for z in product(S.E, repeat=2 * n))
            r[n] = (m1, m2)
        print(f"{S.name}: max|D| sans masque / sans carrés : n=1 {r[1]}, n=2 {r[2]}")
    S = Zmax(-3, 3)
    for n in (1, 2, 3):
        z = tuple([-1] * (2 * n))
        print(f"Zmax sans carrés, z=(-1,...), n={n}: |D''|={len(D_of(S, n, z, square=False))}, avec carrés |D|={len(D_of(S, n, z))}")


def BK(K):
    E = list(product([0, 1], repeat=K))
    return SR(f"B^{K}", E, lambda x, y: tuple(a | b for a, b in zip(x, y)), lambda x, y: tuple(a & b for a, b in zip(x, y)), tuple([0] * K), tuple([1] * K))


def check_BK():
    for K in (3, 4):
        S = BK(K)
        m = max(len(D_of(S, 2, z)) for z in product(S.E, repeat=4))
        print(f"B^{K}, n=2 : max|D| = {m} (attendu min(K,4))")


def PZ(n):
    """P(Z) restreint aux parties finies : ensembles python."""
    add = lambda x, y: x | y
    mul = lambda x, y: frozenset(i + j for i in x for j in y)
    S = SR("P(Z)", [], add, mul, frozenset(), frozenset([0]))
    z = []
    for i in range(n):
        z += [frozenset([0]), frozenset([3 ** i])]
    D = D_of(S, n, tuple(z))
    vals = partition(S, n, tuple(z))
    distinct = len(set(vals[a] for a in indices(n))) == 2 ** n and all(vals[a] != vals['bot'] for a in indices(n))
    print(f"P(Z), n={n}, poids 3^i : |D|={len(D)} / N={2**n}, valeurs G_a toutes distinctes et != H : {distinct}")


def fano_in_B3():
    S = BK(3)
    n = 3
    V = indices(3)
    lab = {i: V[i] for i in range(8)}
    lines = [(1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6)]

    def point(idxs):
        # coordonnée k du semi-anneau : point cohérent en idxs[k]
        z = []
        for i in range(n):
            for c in (0, 1):
                z.append(tuple(1 if lab[idxs[k]][i] == c else 0 for k in range(3)))
        return tuple(z)
    ok = True
    for L in lines + [(0, 0, 0)]:
        D = D_of(S, n, point(L))
        ok &= sorted(D) == sorted(set(lab[i] for i in L))
    for T in combinations(range(1, 8), 3):
        D = D_of(S, n, point(T))
        ok &= sorted(D) == sorted(set(lab[i] for i in T))
    print("Fano et triples réalisés exactement dans B^3, n=3 :", ok)


def subcube_search(S, n, z):
    """Trouve D(z) par tests de sous-cubes ; renvoie (D, nb de tests d'égalité)."""
    sq = [[S.mul(z[2 * i + c], z[2 * i + c]) for c in (0, 1)] for i in range(n)]
    # H en O(n) : états égal / différent
    eq, df = S.one, S.zero
    for i in range(n):
        Ei = S.add(sq[i][0], sq[i][1])
        Fi = S.mul(z[2 * i], z[2 * i + 1])
        eq, df = S.mul(eq, Ei), S.add(S.mul(df, S.add(Ei, Fi)), S.mul(eq, Fi))
    h = df
    tests = 0
    out = []

    def block(prefix):
        r = S.one
        for i in range(n):
            r = S.mul(r, sq[i][prefix[i]] if i < len(prefix) else S.add(sq[i][0], sq[i][1]))
        return r
    stack = [()]
    while stack:
        p = stack.pop()
        tests += 1
        if S.add(h, block(p)) != h:
            if len(p) == n:
                out.append(p)
            else:
                stack += [p + (0,), p + (1,)]
    return h, sorted(out), tests


def check_subcube():
    random.seed(1)
    for mk in ALL + [lambda: Zmax(-3, 3), lambda: BK(3)]:
        S = mk()
        worst = 0
        for n in (1, 2, 3, 4):
            for _ in range(300):
                z = tuple(random.choice(S.E) for _ in range(2 * n))
                h, D, t = subcube_search(S, n, z)
                assert h == Hval(S, n, ux(S, n, z)), "H en O(n) faux"
                assert D == sorted(D_of(S, n, z)), "recherche par sous-cubes fausse"
                assert t <= 1 + 2 * n * len(D)
                worst = max(worst, t)
        print(f"{S.name}: H par récurrence et D par sous-cubes conformes (n<=4, 1200 points) ; tests <= 1+2n|D|")


if __name__ == '__main__':
    check_zmax()
    variants()
    check_BK()
    for n in (1, 2, 3, 4):
        PZ(n)
    fano_in_B3()
    check_subcube()
