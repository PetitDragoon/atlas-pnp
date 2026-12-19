"""Familles atteignant nu(P(Z4)) = 3 ; recherche aléatoire massive de |D| = 3 pour n = 3, 4."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, product
from semirings import sum_, D_of
from atteinte_nu import PZm
S = PZm(4)
fmt = lambda x: '{' + ','.join(str(i) for i in range(4) if x >> i & 1) + '}'
nz = [x for x in S.E if x]
fams = []
for Y in combinations(nz, 3):
    h = sum_(S, [S.mul(Y[i], Y[j]) for i in range(3) for j in range(3) if i != j])
    if all(S.add(h, S.mul(y, y)) != h for y in Y):
        fams.append(Y)
print(len(fams), "triples ; exemples :", [tuple(map(fmt, Y)) + (fmt(sum_(S,[S.mul(Y[i],Y[j]) for i in range(3) for j in range(3) if i!=j])),) for Y in fams[:6]])
random.seed(5)
for n in (3, 4):
    best = 0
    for _ in range(200000 if n == 3 else 100000):
        z = tuple(random.choice(S.E) for _ in range(2 * n))
        best = max(best, len(D_of(S, n, z)))
    print(f"n={n}: max|D| sur échantillon aléatoire = {best}")
# rails singletons ou vides seulement, n=3 exhaustif
E1 = [0, 1, 2, 4, 8]
best = 0
for z in product(E1, repeat=6):
    best = max(best, len(D_of(S, 3, z)))
print("n=3, rails dans {vide, singletons}, exhaustif : max|D| =", best)
