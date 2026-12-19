"""Questions 3 et 4 : C_q et erreur de décision ; M_q, M'_q par programmation dynamique sur les arbres ; exemple de C (adaptativité) ; Fano contre triples."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction as Fr
from functools import lru_cache
from sa import *

def labelings(S, n, pts):
    V = list(product((0, 1), repeat=n)); out = set(); Ds = set()
    for z in pts:
        u = u_vals(S, z, n); h = H_val(S, u)
        lab = [h] + [S.add(h, S.mul(u[a], u[a])) for a in V]
        # partition canonique des entrées 0..N (0 = f nulle, j = delta_{V[j-1]})
        seen = {}; canon = tuple(seen.setdefault(x, len(seen)) for x in lab)
        out.add(canon); Ds.add(frozenset(j for j in range(1, len(lab)) if lab[j] != lab[0]))
    return list(out), list(Ds)

def games(parts, Ds, N, q):
    full = frozenset(range(N + 1))
    @lru_cache(None)
    def best(X, k, count_bot):
        # count_bot : la feuille compte si elle contient une entrée admissible
        leafval = 1 if (X - ({0} if not count_bot else set())) else 0
        if k == 0: return leafval
        b = leafval
        for p in parts:
            cls = {}
            for j in X: cls.setdefault(p[j], set()).add(j)
            if len(cls) == 1: continue
            b = max(b, sum(best(frozenset(c), k - 1, count_bot) for c in cls.values()))
        return b
    Kq = best(full, q, True); Mp = best(full, q, False); M = Kq - 1
    # non adaptatif
    Kna = 0; Mpna = 0
    for tup in combinations_with_replacement(range(len(parts)), q):
        keys = [tuple(parts[t][j] for t in tup) for j in range(N + 1)]
        cls = {}
        for j, kk in enumerate(keys): cls.setdefault(kk, set()).add(j)
        Kna = max(Kna, len(cls)); Mpna = max(Mpna, sum(1 for c in cls.values() if c - {0}))
    Cq = max(len(frozenset().union(*c)) for c in combinations_with_replacement(Ds, q))
    return Cq, M, Mp, Kna - 1, Mpna

def rest_err(N, M, Mp):
    return Fr(N - M, N + 1) if Mp == M + 1 else Fr(N - M, N)

for S in [B, C3, B2, Lam, Pi3, PZ3]:
    for n in (1, 2):
        parts, Ds = labelings(S, n, all_points(S, n)); N = 2 ** n
        row = []
        for q in (1, 2, 3):
            Cq, M, Mp, Mna, Mpna = games(parts, Ds, N, q)
            dec = Fr(N - Cq, 2 * N - Cq)
            row.append('q=%d C=%d dec=%s M=%d M\'=%d rest=%s (non adapt. %s)' % (q, Cq, dec, M, Mp, rest_err(N, M, Mp), rest_err(N, Mna, Mpna)))
        print(S.name, 'n=%d' % n, ' | '.join(row))

# Exemple de C : Pi3, n = 2, translatés de z_pair et points cohérents
E0, Z0, Z1 = frozenset(), frozenset({0}), frozenset({1})
zp = [(E0, Z0), (Z0, Z1)]
def tr(z, t): return [(z[i][t[i]], z[i][1 - t[i]]) for i in range(len(z))]
trans = [tr(zp, t) for t in product((0, 1), repeat=2)]
coh = [[(Z0 if w[i] == 0 else E0, Z0 if w[i] == 1 else E0) for i in range(2)] for w in product((0, 1), repeat=2)]
for name, pts in [('translatés + cohérents', trans + coh), ('translatés seuls', trans)]:
    parts, Ds = labelings(Pi3, 2, pts)
    print('Pi3 z_pair,', name, ' D =', sorted(sorted(d) for d in Ds))
    for q in (1, 2, 3):
        Cq, M, Mp, Mna, Mpna = games(parts, Ds, 4, q)
        print('   q=%d C=%d dec=%s adapt: M=%d M\'=%d err=%s ; non adapt: M=%d M\'=%d err=%s' % (q, Cq, Fr(4 - Cq, 8 - Cq), M, Mp, rest_err(4, M, Mp), Mna, Mpna, rest_err(4, Mna, Mpna)))

# Fano contre triples : certificats exacts
lines = [frozenset(l) for l in [(1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6)]]
triples = [frozenset(c) for c in combinations(range(1, 8), 3)]
def kappa_cert(fam, q, primal, dual):
    unions = {frozenset().union(*c) for c in combinations_with_replacement(fam, q)}
    cov = {x: sum((w for U, w in primal if x in U), Fr(0)) for x in range(8)}
    assert all(U in unions for U, _ in primal) and sum(w for _, w in primal) == 1
    worst = max(sum(dual[x] for x in U) for U in unions)
    return min(cov.values()), worst
for name, fam in [('Fano', lines), ('triples', triples)]:
    F = fam + [frozenset({0})]
    # q = 1
    w0 = Fr(3, 10)
    p1 = [(frozenset({0}), w0)] + [(L, (1 - w0) / len(fam)) for L in fam]
    d1 = {0: Fr(3, 10), **{x: Fr(1, 10) for x in range(1, 8)}}
    print(name, 'q=1 : primal min couverture, dual max poids =', kappa_cert(F, 1, p1, d1))
    if name == 'Fano':
        pairs = [L1 | L2 for L1, L2 in combinations(fam, 2)]
        p2 = [(U, Fr(4, 9) / len(pairs)) for U in pairs] + [(L | {0}, Fr(5, 9) / 7) for L in fam]
        d2 = {0: Fr(2, 9), **{x: Fr(1, 9) for x in range(1, 8)}}
    else:
        disj = [T1 | T2 for T1, T2 in combinations(fam, 2) if not T1 & T2]
        p2 = [(U, Fr(2, 5) / len(disj)) for U in disj] + [(T | {0}, Fr(3, 5) / 35) for T in fam]
        d2 = {0: Fr(3, 10), **{x: Fr(1, 10) for x in range(1, 8)}}
    k = kappa_cert(F, 2, p2, d2)
    print(name, 'q=2 : primal, dual =', k, ' erreur =', (1 - k[0]) / (2 - k[0]))
# réalisabilité dans B^3, n = 3 : toute partie de taille <= 3 est un D(z)
S = Bk(3); ok = True
V = list(product((0, 1), repeat=3))
def coh_bit(w, i, c): return 1 if w[i] == c else 0
for m in range(0, 4):
    for E in combinations(V, m):
        z = []
        for i in range(3):
            z0 = sum((coh_bit(E[k], i, 0) << k) for k in range(m)); z1 = sum((coh_bit(E[k], i, 1) << k) for k in range(m))
            z.append((z0, z1))
        if D_set(S, z, 3)[0] != frozenset(E): ok = False
print('B^3, n=3 : toute partie de taille <= 3 réalisée :', ok)
