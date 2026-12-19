# Relance : python3 -I -B e2_nu.py > sortie_e2_nu.txt
# E2 (partie invariants) : nu(P(Z_m)) et ses familles de taille maximale, beta(P(Z_m)),
# nu restreint aux familles de singletons, et plus grande partie de Z_m sans solution de
# x + y = 2w avec x != y (progression de trois termes, au sens de Z_m).
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations
from commun import *

def sans_pa(m, A):
    A = list(A)
    return not any((x + y - 2 * w) % m == 0 for w in A for x in A for y in A if x != y)

t0 = time.time()
for m in (3, 4, 5, 6, 7):
    t1 = time.time()
    S = pzm(m)
    if m <= 5:
        S.verifier_axiomes()
    nu, fams = plus_grandes_familles(S, condition_nu, liste=True)
    print("m=%d : nu=%d ; nombre de familles de taille nu : %d" % (m, nu, len(fams)))
    for f in fams[:20]:
        print("    ", [S.noms[x] for x in f])
    # nu sur les familles de singletons
    sing = [1 << a for a in range(m)]
    nus = max(len(F) for r in range(1, m + 1) for F in combinations(sing, r) if condition_nu(S, list(F)))
    pa = max(len(A) for r in range(1, m + 1) for A in combinations(range(m), r) if sans_pa(m, A))
    exemples = [A for A in combinations(range(m), pa) if sans_pa(m, A)]
    print("    nu sur singletons = %d ; plus grande partie sans PA-3 de Z_%d = %d, ex. %s" % (nus, m, pa, exemples[:4]))
    if m <= 5:
        beta, _ = plus_grandes_familles(S, irredondante)
        print("    beta = %d (recherche exhaustive)" % beta)
    else:
        print("    beta = %d (argument : une famille irrédondante de parties a, pour chaque membre, un point hors des autres ; les singletons l'atteignent)" % m)
    print("    durée %.1f s" % (time.time() - t1))
print("durée totale %.1f s" % (time.time() - t0))
