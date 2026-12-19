"""Question 1 : axiomes, nu, beta, max|D| (n = 1, 2 exhaustif), P(Z4), semi-anneau empilé, Z_max."""
from itertools import product, combinations, permutations
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sa import *

def irredundant(S, fam):
    return all(not S.leq(x, S.sum([y for j, y in enumerate(fam) if j != i])) for i, x in enumerate(fam))
def admissible(S, fam):
    cross = S.sum([S.mul(fam[j], fam[k]) for j in range(len(fam)) for k in range(len(fam)) if j != k])
    return all(not S.leq(S.mul(x, x), cross) for x in fam)
def maxsize(S, pred, cap=5):
    best = 0
    for m in range(1, cap + 1):
        if any(pred(S, list(c)) for c in combinations(S.E, m)): best = m
        else: break
    return best

for S in [B, C3, B2, Lam, Pi3, PZ3, PZ4, Bk(3)]:
    print(S.name, 'axiomes:', 'ok' if not check_axioms(S) else check_axioms(S)[:3])
    nu, be = maxsize(S, admissible), maxsize(S, irredundant)
    mx = []
    for n in (1, 2):
        if len(S.E) ** (2 * n) > 70000: mx.append('-'); continue
        mx.append(max(len(D_set(S, z, n)[0]) for z in all_points(S, n)))
    print('   nu =', nu, ' beta =', be, ' max|D| n=1,2 :', mx)

print('Triplets admissibles de P(Z4) (ensembles non ordonnés) :')
tr = [c for c in combinations(PZ4.E, 3) if admissible(PZ4, list(c))]
print('  ', [[sorted(x) for x in c] for c in tr])
print('  familles admissibles de taille 4 :', sum(1 for c in combinations(PZ4.E, 4) if admissible(PZ4, list(c))))

for s in range(2, 9):
    S, K = stacked(s)
    bad = check_axioms(S)
    n = 2 if K <= 4 else 3
    m = max(len(D_set(S, z, 2)[0]) for z in all_points(S, 2)) if s ** 4 <= 5000 else None
    print('empilé s=%d K=%d axiomes %s, max|D| n=2 : %s' % (s, K, 'ok' if not bad else bad[:2], m))

# Z_max, boîte {-inf,-2..2}, n = 1, 2 : D non vide ssi rails distincts sur chaque coordonnée
NEG = float('-inf')
Zm = SR('Zmax', [NEG, -2, -1, 0, 1, 2], max, lambda x, y: x + y, NEG, 0)
ok = True
for n in (1, 2):
    for z in all_points(Zm, n):
        D = D_set(Zm, z, n)[0]
        pred = all(z[i][0] != z[i][1] for i in range(n))
        star = tuple(0 if z[i][0] > z[i][1] else 1 for i in range(n))
        if (len(D) > 0) != pred or (pred and D != {star}): ok = False
print('Z_max caractérisation :', ok)
# P_fin(Z) puissances de 3
for n in range(1, 6):
    Zf = SR('Pfin', [], lambda x, y: x | y, lambda x, y: frozenset(a + b for a in x for b in y), frozenset(), frozenset({0}))
    z = [(frozenset({0}), frozenset({3 ** i})) for i in range(n)]
    print('P_fin(Z), n=%d : |D| = %d / N = %d' % (n, len(D_set(Zf, z, n)[0]), 2 ** n))
