# Relance : python3 -I -B e3_localisation.py > sortie_e3.txt
# E3 : localisation, arbre des préfixes, nombre de tests, profondeur exacte des arbres de requêtes,
# points où f^(z) ne détermine pas f sur D(z).  n = 1, 2 exhaustif (tous points, toutes f) ;
# n = 3 par échantillon (graine 97, 3000 points par témoin, toutes les f).
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from functools import lru_cache
from commun import *

def prefixes(S, z, n, h):
    """Descente de l'arbre des préfixes ; rend (D trouvé, nombre de tests d'égalité)."""
    A, M = S.A, S.M
    suff = [S.u] * (n + 1)
    for i in range(n - 1, -1, -1):
        suff[i] = M[A[z[2 * i]][z[2 * i + 1]]][suff[i + 1]]
    tests = 0
    trouve = []

    def vivant(pre, prod_pre):
        nonlocal tests
        k = len(pre)
        U = M[prod_pre][suff[k]]
        tests += 1
        return A[h][M[U][U]] != h

    def desc(pre, prod_pre):
        k = len(pre)
        if k == n:
            trouve.append(pre)
            return
        for c in (0, 1):
            p2 = M[prod_pre][z[2 * k + c]]
            if vivant(pre + (c,), p2):
                desc(pre + (c,), p2)
    if vivant((), S.u):
        desc((), S.u)
    idx = {a: i for i, a in enumerate(indices(n))}
    return sorted(idx[a] for a in trouve), tests


def profondeur(S, us, h, N):
    """Profondeur minimale d'un arbre de requêtes à f qui calcule f^(z) (toutes f)."""
    A, M = S.A, S.M
    sq = [M[u][u] for u in us]

    @lru_cache(maxsize=None)
    def val_set(rho):
        libres = [a for a in range(N) if rho[a] == 2]
        vs = set()
        for bits in product((0, 1), repeat=len(libres)):
            f = list(rho)
            for a, b in zip(libres, bits):
                f[a] = b
            v = h
            for a in range(N):
                if f[a]:
                    v = A[v][sq[a]]
            vs.add(v)
        return len(vs)

    @lru_cache(maxsize=None)
    def prof(rho):
        if val_set(rho) == 1:
            return 0
        best = None
        for a in range(N):
            if rho[a] == 2:
                r0 = rho[:a] + (0,) + rho[a + 1:]
                r1 = rho[:a] + (1,) + rho[a + 1:]
                d = 1 + max(prof(r0), prof(r1))
                best = d if best is None else min(best, d)
        return best
    return prof(tuple([2] * N))


t0 = time.time()
rng = random.Random(97)
for S in temoins():
    for n in (1, 2, 3):
        N = 2 ** n
        if n < 3:
            pts = list(product(range(S.k), repeat=2 * n))
        else:
            pts = [tuple(rng.randrange(S.k) for _ in range(2 * n)) for _ in range(3000)]
        e_loc = e_pre = e_tests = e_prof = 0
        nondet = 0
        max_tests = {}
        for z in pts:
            us = u_vals(S, z, n)
            h = H_def(S, us)
            D = D_of(S, us, h)
            vals = {}
            for f in product((0, 1), repeat=N):
                v = fhat(S, us, h, f)
                v2 = h
                for a in D:
                    if f[a]:
                        v2 = S.A[v2][S.M[us[a]][us[a]]]
                if v != v2:
                    e_loc += 1
                vals.setdefault(tuple(f[a] for a in D), set()).add(v)
            # détermination : f|D -> valeur injective ?
            images = [next(iter(s)) for s in vals.values()]
            if len(set(images)) < len(images):
                nondet += 1
            Dp, t = prefixes(S, z, n, h)
            if Dp != D:
                e_pre += 1
            if t > 1 + 2 * n * len(D):
                e_tests += 1
            max_tests[len(D)] = max(max_tests.get(len(D), 0), t)
            if n <= 2 and profondeur(S, us, h, N) != len(D):
                e_prof += 1
        print("%-7s n=%d %s points=%d | écarts localisation=%d préfixes=%d tests>1+2n|D|=%d profondeur!=|D|=%s | "
              "tests max par |D| : %s | non-détermination : %d" % (
                  S.nom, n, "exhaustif" if n < 3 else "échantillon", len(pts), e_loc, e_pre, e_tests,
                  e_prof if n <= 2 else "non calculé", dict(sorted(max_tests.items())), nondet))
print("durée %.1f s" % (time.time() - t0))
