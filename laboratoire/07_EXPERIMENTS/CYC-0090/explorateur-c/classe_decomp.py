"""Classification exhaustive des écritures à 2 et 3 termes d'une fonction F
(explorateur C, CYC-0090).

Méthode (exacte, entiers de Gauss) :
  F = c1 g1 + c2 g2 + c3 g3 (rang exactement 3) équivaut à : g1, g2, g3
  indépendants et span(F, g1, g2) = span(F, g1, g3), c'est-à-dire que g2 et g3
  ont la même image projective modulo span(F, g1).
  Pour g1 parcourant des représentants d'orbites du groupe de symétrie de F
  (permutations de points qui fixent F), on calcule pour tout g2 sa classe
  projective exacte modulo span(F, g1) ; les collisions donnent toutes les
  écritures contenant g1. Toute écriture est image, par une symétrie, d'une
  écriture contenant un représentant : aucun cas n'est perdu.
  Une classe nulle (g2 dans span(F,g1)) signale une écriture à 2 termes.

Usage : python3 -B classe_decomp.py k m [reel]
"""
import sys
from math import gcd
from itertools import combinations
from stab import (stabilizer_states, product_symmetries, apply_perm,
                  clause_product, to_complex)


def cint(z):
    return complex(round(z.real), round(z.imag))


def key_mod(F, g1, g2, p, q, det):
    # w = det*g2 - (g2_p g1_q - g2_q g1_p) F - (F_p g2_q - F_q g2_p) g1
    a = g2[p] * g1[q] - g2[q] * g1[p]
    b = F[p] * g2[q] - F[q] * g2[p]
    w = [det * g2[i] - a * F[i] - b * g1[i] for i in range(len(F))]
    f = next((i for i in range(len(w)) if w[i] != 0), None)
    if f is None:
        return None
    wf = w[f]
    D = int(wf.real * wf.real + wf.imag * wf.imag)
    cw = wf.conjugate()
    z = [cint(x * cw) for x in w]
    g = D
    for x in z:
        g = gcd(g, int(x.real))
        g = gcd(g, int(x.imag))
    return (D // g,) + tuple((int(x.real) // g, int(x.imag) // g) for x in z)


def solve_coeffs(F, gs):
    """Moindres carrés exacts-ish : résout F = sum c_j g_j (flottants),
    renvoie (coeffs, résidu max)."""
    import cmath
    n = len(gs)
    # équations normales
    N = len(F)
    A = [[sum(gs[i][p].conjugate() * gs[j][p] for p in range(N)) for j in range(n)] for i in range(n)]
    bvec = [sum(gs[i][p].conjugate() * F[p] for p in range(N)) for i in range(n)]
    # Gauss
    M = [A[i][:] + [bvec[i]] for i in range(n)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[piv][c]) < 1e-12:
            return None, 1e9
        M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c:
                fac = M[r][c] / M[c][c]
                M[r] = [M[r][t] - fac * M[c][t] for t in range(n + 1)]
    x = [M[i][n] / M[i][i] for i in range(n)]
    res = max(abs(F[p] - sum(x[j] * gs[j][p] for j in range(n))) for p in range(N))
    return x, res


_G = {}


def _init(F, states):
    _G['F'] = [complex(v) for v in F]
    _G['cs'] = [to_complex(s) for s in states]


def _work(i1):
    F = _G['F']
    cstates = _G['cs']
    N = len(F)
    g1 = cstates[i1]
    piv = None
    for p, q in combinations(range(N), 2):
        det = F[p] * g1[q] - F[q] * g1[p]
        if det != 0:
            piv = (p, q, det)
            break
    rank2, triples = [], []
    if piv is None:
        return rank2, triples
    p, q, det = piv
    buckets = {}
    for i2, g2 in enumerate(cstates):
        if i2 == i1:
            continue
        k = key_mod(F, g1, g2, p, q, det)
        if k is None:
            rank2.append((i1, i2))
            continue
        buckets.setdefault(k, []).append(i2)
    for k, lst in buckets.items():
        if len(lst) < 2:
            continue
        for i2, i3 in combinations(lst, 2):
            x, res = solve_coeffs(F, [g1, cstates[i2], cstates[i3]])
            if x is not None and res < 1e-9 and all(abs(c) > 1e-9 for c in x):
                triples.append(tuple(sorted((i1, i2, i3))))
    return rank2, triples


def rank3_decomps(Fint, states, perms, verbose=True, procs=10):
    from multiprocessing import Pool
    index = {s: i for i, s in enumerate(states)}
    orbit_of = [-1] * len(states)
    reps = []
    for i, s in enumerate(states):
        if orbit_of[i] >= 0:
            continue
        r = len(reps)
        reps.append(i)
        for pm in perms:
            j = index[apply_perm(s, pm)]
            orbit_of[j] = r
    if verbose:
        print("états", len(states), "orbites", len(reps), "|G|", len(perms), flush=True)
    rank2, triples = [], set()
    with Pool(procs, initializer=_init, initargs=(Fint, states)) as pool:
        for r2, tr in pool.imap_unordered(_work, reps, chunksize=4):
            rank2 += r2
            triples.update(tr)
    return rank2, triples, orbit_of, reps


def canon_triple(t, states, perms, index):
    best = None
    for pm in perms:
        im = tuple(sorted(index[apply_perm(states[i], pm)] for i in t))
        if best is None or im < best:
            best = im
    return best


def fmt(vec, k, m):
    sym = {-1: ".", 0: "+", 1: "i", 2: "-", 3: "j"}
    N = len(vec)
    if m == 2:
        rows = []
        for y in range(2 ** k):
            rows.append("".join(sym[vec[x | (y << k)]] for x in range(2 ** k)))
        return " | ".join(rows)
    return "".join(sym[v] for v in vec)


if __name__ == "__main__":
    k, m = int(sys.argv[1]), int(sys.argv[2])
    real = len(sys.argv) > 3 and sys.argv[3] == "reel"
    n = k * m
    F = clause_product(k, m)
    states = stabilizer_states(n, real=real)
    perms = product_symmetries(k, m)
    index = {s: i for i, s in enumerate(states)}
    rank2, triples, orbit_of, reps = rank3_decomps(F, states, perms)
    print("paires (g1 rep, g2) avec F dans span :", len(rank2))
    canon = {}
    for t in triples:
        c = canon_triple(t, states, perms, index)
        canon.setdefault(c, 0)
        canon[c] += 1
    print("écritures à 3 termes trouvées (avec g1 représentant) :", len(triples))
    print("classes à symétrie près :", len(canon))
    Fc = [complex(v) for v in F]
    for c in sorted(canon):
        gs = [to_complex(states[i]) for i in c]
        x, res = solve_coeffs(Fc, gs)
        print("--- classe", c)
        for i, coef in zip(c, x):
            print("   coef %s  terme %s" % (complex(round(coef.real, 6), round(coef.imag, 6)), fmt(states[i], k, m)))
    import json
    out = {"k": k, "m": m, "reel": real, "classes": [[list(states[i]) for i in c] for c in sorted(canon)]}
    json.dump(out, open("classes_%d_%d%s.json" % (k, m, "_reel" if real else ""), "w"))
