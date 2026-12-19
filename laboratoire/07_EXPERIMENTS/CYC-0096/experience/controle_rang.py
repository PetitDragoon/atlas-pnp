"""CYC-0096 · expérience : contrôle croisé des deux décisions du rang <= 2 sur la clôture.

Pour 2x2x2 sur F2, F3, F5 : pour chacun des q^8 tenseurs, « hors de R_q » (argument de Galois,
énumération sur F_q et F_{q^2}) doit coïncider avec « concis et discriminant nul » (faisceaux).
Pour 2^4 sur F2 : taille de R_2 comparée au décompte des explorateurs (2 518 tenseurs de rang <= 2
parmi les 3 328 à aplatissements <= 2 ; tout tenseur de R_2 a ses aplatissements de rang <= 2).
"""

import time
from itertools import product

import rang

t0 = time.time()
for q in (2, 3, 5):
    Rq = rang.ensemble_R((2, 2, 2), q)
    desaccord = 0
    hors = 0
    for v in product(range(q), repeat=8):
        a = v not in Rq
        b = rang.concis_disc_nul(v, q)
        hors += a
        desaccord += (a != b)
    print(f"2x2x2 F{q} : |R_q| = {len(Rq)}, rang > 2 sur la clôture = {hors}, désaccords Galois/discriminant = {desaccord}")
R2 = rang.ensemble_R((2, 2, 2, 2), 2)
print(f"2^4 F2 : |R_2| = {len(R2)} (explorateurs : 2 518)")
R3 = rang.ensemble_R((2, 2, 2, 2), 3)
print(f"2^4 F3 : |R_3| = {len(R3)} (explorateurs : 120 897)")
print(f"durée {time.time() - t0:.1f} s")
