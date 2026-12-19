# Relance : python3 -I -B e2_nu_controle.py > sortie_e2_nu_controle.txt
# Contrôle par force brute (sans élagage) de nu(P(Z_m)) pour m = 3, 4, 5 et 6 :
# toutes les familles de taille nu et nu + 1 parmi les parties non vides.
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations
from commun import pzm

def cond(m, mul, ys):
    c = 0
    for j in range(len(ys)):
        for k in range(len(ys)):
            if j != k:
                c |= mul[ys[j]][ys[k]]
    return all(mul[y][y] & ~c for y in ys)

for m, nu in ((3, 2), (4, 3), (5, 3), (6, 4)):
    t = time.time()
    S = pzm(m); mul = S.M
    el = range(1, 2 ** m)
    a = sum(1 for F in combinations(el, nu) if cond(m, mul, F))
    b = sum(1 for F in combinations(el, nu + 1) if cond(m, mul, F))
    print("m=%d : familles admissibles de taille %d : %d ; de taille %d : %d ; %.1f s" % (m, nu, a, nu + 1, b, time.time() - t))
