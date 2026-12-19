"""Ce que la preuve donne pour m = 3 : contractions à trois bits de
C_3^{(x)3} en produit phi1 (x) phi2 (x) phi3.

Contraction d'une clause ternaire sur deux de ses variables par un terme s
à deux bits : phi_s = (S - s(0), S), S = somme des valeurs de s.  Valeurs
réelles non élémentaires (à un scalaire près) : (1,2), (3,4), (3,2), et
d'autres équivalentes par Clifford.

* rang réel exact des 10 produits (avec répétition) de (1,2), (3,4), (3,2)
  (rang_reel.real_rank, 240 termes réels, exhaustif) ;
* rang complexe : certificat rank_gt4 (rang4_3bits) sur les produits
  demandés en argument (coûteux : ~1080 x 1080 réductions).
Usage : python3 -B produits_c3.py reel | complexe A,B,C [processus]
"""
import sys
import time
from itertools import combinations_with_replacement
from rang_reel import real_states, real_rank
import rang4_3bits as R4

PHI = {"12": (1, 2), "34": (3, 4), "32": (3, 2)}


def prod(a, b, c):
    return [a[X & 1] * b[(X >> 1) & 1] * c[X >> 2] for X in range(8)]


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "reel":
        S = real_states(3)
        for t in combinations_with_replacement(sorted(PHI), 3):
            psi = prod(*(PHI[k] for k in t))
            t0 = time.time()
            r, w = real_rank(psi, S, 4)
            lab = r if r is not None else ">= 5 (certifié)"
            print(f"{' (x) '.join(t)} : rang réel {lab} ; écriture {w} ; {time.time()-t0:.1f} s", flush=True)
    else:
        names = sys.argv[2].split(",")
        procs = int(sys.argv[3]) if len(sys.argv) > 3 else 8
        psi = [(x, 0) for x in prod(*(PHI[k] for k in names))]
        r, w = R4.rank_gt4(psi, procs, log=lambda m: print(m, flush=True))
        print(f"{' (x) '.join(names)} : rang complexe {'>= 5 (certifié)' if r > 4 else r} ; écriture {w}")
