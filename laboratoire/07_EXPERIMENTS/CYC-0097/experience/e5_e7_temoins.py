# Relance : python3 -I -B e5_e7_temoins.py > sortie_e5_e7_temoins.txt
# E5 et E7 sur Z = S^{2n} : six témoins, n = 1, 2, q = 1, 2, 3.
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from fractions import Fraction
from commun import temoins
from jeux import *

t0 = time.time()
ecarts = 0
for S in temoins():
    for n in (1, 2):
        N = 2 ** n
        inst = Instance(S, n, list(product(range(S.k), repeat=2 * n)))
        for q in (1, 2, 3):
            k = inst.kappa(q)
            Cq = inst.C(q)
            vd, _ = inst.valeur("dec", q)
            vdna, _ = inst.valeur("dec", q, adaptatif=False)
            vr, _ = inst.valeur("res", q)
            vrna, _ = inst.valeur("res", q, adaptatif=False)
            M, Mp = inst.M_Mp(q)
            fk = formule_dec_kappa(k)
            fC = formule_dec_C(N, Cq)
            fr = formule_res(N, M, Mp)
            borne = Fraction(N - Cq, N + 1)
            ok = (vd == fk == fC) and (vr == fr) and vr >= borne and vr >= vd
            ecarts += not ok
            print("%-7s n=%d q=%d | kappa=%s C=%d | dec=%s (non adapt. %s) (1-k)/(2-k)=%s (N-C)/(2N-C)=%s | "
                  "res=%s (non adapt. %s) M=%d M'=%d formule=%s borne=%s | %s" % (
                      S.nom, n, q, k, Cq, vd, vdna, fk, fC, vr, vrna, M, Mp, fr, borne, "ok" if ok else "ECART"))
print("écarts : %d ; durée %.1f s" % (ecarts, time.time() - t0))
