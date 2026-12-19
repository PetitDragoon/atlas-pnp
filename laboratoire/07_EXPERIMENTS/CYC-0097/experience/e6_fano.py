# Relance : python3 -I -B e6_fano.py > sortie_e6_fano.txt
# E6 : « Fano contre triples » dans B^3, n = 3.  Indice a = (a1,a2,a3) identifié à 4a1+2a2+a3.
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, combinations
from fractions import Fraction
from commun import booln, u_vals, H_def, D_of
from jeux import *

t0 = time.time()
S = booln(3)
S.verifier_axiomes()
n = 3
realise = {}
tailles = {}
for z in product(range(S.k), repeat=2 * n):
    us = u_vals(S, z, n)
    h = H_def(S, us)
    D = frozenset(D_of(S, us, h))
    realise.setdefault(D, z)
    tailles[len(D)] = tailles.get(len(D), 0) + 1
print("points énumérés : %d ; histogramme de |D| : %s" % (8 ** 6, dict(sorted(tailles.items()))))
manq = [T for r in range(4) for T in combinations(range(8), r) if frozenset(T) not in realise]
print("parties d'au plus 3 indices non réalisées : %d (sur 93) ; ensembles D distincts : %d" % (len(manq), len(realise)))

fano = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]
# contrôle : ce sont exactement les droites {x, y, x xor y} du plan de Fano sur {1..7}
assert sorted(tuple(sorted(L)) for L in fano) == sorted({tuple(sorted({x, y, x ^ y})) for x in range(1, 8) for y in range(1, 8) if x != y})
famA = [frozenset(L) for L in fano] + [frozenset([0])]
famB = [frozenset(T) for T in combinations(range(1, 8), 3)] + [frozenset([0])]
annonce = {"A (Fano)": (Fraction(3, 10), Fraction(5, 9), Fraction(7, 17), Fraction(4, 13)),
           "B (triples)": (Fraction(3, 10), Fraction(3, 5), Fraction(7, 17), Fraction(2, 7))}
for nom, fam in (("A (Fano)", famA), ("B (triples)", famB)):
    Z = [realise[D] for D in fam]
    inst = Instance(S, n, Z)
    assert set(inst.Dsets) == set(fam)
    res = []
    for q in (1, 2, 3):
        k = inst.kappa(q)
        vd, _ = inst.valeur("dec", q)
        res.append((q, k, vd, formule_dec_kappa(k), inst.C(q)))
        print("%-12s q=%d : kappa=%s ; erreur exacte (arbres adaptatifs) = %s ; (1-k)/(2-k) = %s ; C_q = %d" % (
            nom, q, k, vd, formule_dec_kappa(k), inst.C(q)))
    a = annonce[nom]
    print("   annoncé : kappa1=%s kappa2=%s eps1=%s eps2=%s -> %s" % (
        a[0], a[1], a[2], a[3],
        "conforme" if (res[0][1], res[1][1], res[0][2], res[1][2]) == a else "ECART"))
print("durée %.1f s" % (time.time() - t0))
