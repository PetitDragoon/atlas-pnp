# Relance : python3 -I -B e2_controle_python.py > sortie_e2_controle_python.txt
# Recoupement du programme C : P(Z4), n = 3, tous les 16^6 points, avec le module générique commun.py
# (tables construites depuis les ensembles, H par la définition sur les couples ordonnés).
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from commun import pzm, u_vals, H_def, D_of
t0 = time.time()
S = pzm(4); S.verifier_axiomes()
hist = {}
for z in product(range(16), repeat=6):
    us = u_vals(S, z, 3)
    d = len(D_of(S, us, H_def(S, us)))
    hist[d] = hist.get(d, 0) + 1
print("P(Z4), n=3, %d points : histogramme de |D| = %s ; max = %d ; durée %.0f s" % (
    sum(hist.values()), dict(sorted(hist.items())), max(hist), time.time() - t0))
