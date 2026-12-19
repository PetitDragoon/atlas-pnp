"""Rang restreint aux produits pour les contractions (a - delta) de C_3.

Sur F_2^2, a - delta = (a - 1/2) 1 + (1/2) v : coordonnees (2a - 1, 1) dans la
base (1, v).  Les seuls termes de vect{1, v} sont 1, v, delta (voir
produits_restreints.out), de coordonnees e1 = (1,0), e2 = (0,1), e3 = (1,-1).
On calcule, en arithmetique exacte sur Q(i), le nombre minimal de produits
e_i (x) e_j (resp. e_i (x) e_j (x) e_k) dont l'espace engendre contient
(a1 - delta) (x) (a2 - delta) [(x) (a3 - delta)].  Ce rang restreint n'est
qu'une MAJORATION du rang ; il sert a lire l'invariant (birapport) qui separe
a1 = a2 de a1 != a2.  Les contractions de C_3 par <0|, <+|, <+i|, <-i| donnent
a = 1, 2, 1+i, 1-i.
"""
import itertools
from stab import GQ, solve_exact

E = [(GQ(1), GQ(0)), (GQ(0), GQ(1)), (GQ(1), GQ(-1))]
VALS = {"1": GQ(1), "2": GQ(2), "1+i": GQ(1, 1), "1-i": GQ(1, -1)}


def kron(vs):
    out = [GQ(1)]
    for v in vs:
        out = [a * b for a in out for b in v]
    return out


def restricted_rank(params):
    m = len(params)
    target = kron([(VALS[a] * GQ(2) - GQ(1), GQ(1)) for a in params])
    prods = list(itertools.product(range(3), repeat=m))
    vecs = [kron([E[i] for i in p]) for p in prods]
    for r in range(1, 2 ** m + 1):
        for sub in itertools.combinations(range(len(prods)), r):
            if solve_exact([vecs[j] for j in sub], target) is not None:
                return r
    return None


names = list(VALS)
print("m = 2 :")
for a, b in itertools.combinations_with_replacement(names, 2):
    print(f"  ({a} - d) (x) ({b} - d) : rang restreint aux produits = "
          f"{restricted_rank([a, b])}")
print("m = 3 :")
for trip in itertools.combinations_with_replacement(names, 3):
    print(f"  {' (x) '.join('(' + a + ' - d)' for a in trip)} : rang restreint "
          f"= {restricted_rank(list(trip))}", flush=True)
