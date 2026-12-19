# Relance : python3 -I -B e1_indices.py > sortie_e1.txt
# E1 : max |D(z)| par énumération de tous les points (n = 1, 2, 3), nu, beta, floor(log2|S|),
# et contrôle de l'irrédondance de u_a (a dans D) contre la somme de TOUS les u_b, b != a.
import os, sys, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from commun import *

t0 = time.time()
for S in temoins():
    S.verifier_axiomes()
    nu, fam_nu = plus_grandes_familles(S, condition_nu, liste=True)
    beta, fam_b = plus_grandes_familles(S, irredondante, liste=True)
    lg = int(math.floor(math.log2(S.k)))
    ligne = [S.nom, "|S|=%d" % S.k, "nu=%d" % nu, "beta=%d" % beta, "floor(log2)=%d" % lg]
    for n in (1, 2, 3):
        N = 2 ** n
        mx = 0
        hist = {}
        viol = 0
        npts = 0
        for z in product(range(S.k), repeat=2 * n):
            npts += 1
            us = u_vals(S, z, n)
            h = H_def(S, us)
            D = D_of(S, us, h)
            hist[len(D)] = hist.get(len(D), 0) + 1
            mx = max(mx, len(D))
            for a in D:
                s = somme(S, [us[b] for b in range(N) if b != a])
                if S.A[s][us[a]] == s:
                    viol += 1
        ligne.append("n=%d: max|D|=%d points=%d histo=%s viol_irred=%d" % (
            n, mx, npts, dict(sorted(hist.items())), viol))
    print(" ; ".join(ligne))
    print("   familles nu max :", [[S.noms[x] for x in f] for f in fam_nu][:12],
          "(%d au total)" % len(fam_nu))
print("durée %.1f s" % (time.time() - t0))
