# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B restitution_K.py > sortie_restitution_K.txt
"""L11 affiné : K_q = nombre maximal de classes d'une partition réalisable à q évaluations.
Minoration démontrée : erreur de restitution ≥ (N + 1 − K_q)/(N + 1).
On compare au jeu exact, et l'on note si une partition à K_q classes met un témoin
dans la classe de la fonction nulle (condition de la stratégie par translation)."""
import os
import random
import sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jeux import preparer, partitions_realisables, valeur_min_max, pareto, vecteurs_restitution
from semianneaux import FINIS, MAT2, points

def ligne(S, n, q, Z=None):
    N, rep, fam = preparer(S, n, Z)
    parts = partitions_realisables(N, rep, q)
    K = max(len(P) for P in parts)
    cond = any(len(P) == K and any(0 in c and len(c) > 1 for c in P) for P in parts) or K == N + 1
    res = valeur_min_max(pareto(vecteurs_restitution(parts, N)))
    return N, K, cond, res, Fr(N + 1 - K, N + 1)

print("== 𝒵 = S^{2n} ==")
for S in FINIS + [MAT2]:
    for n in (1, 2):
        for q in (1, 2, 3):
            N, K, cond, res, borne = ligne(S, n, q)
            print(f"{S.nom:8s} n={n} q={q} K={K} témoin avec la nulle={cond} rest={res} "
                  f"(N+1−K)/(N+1)={borne} {'=' if res == borne else 'ÉCART'}")
print("\n== 𝒵 aléatoires non symétriques (graine 7) ==")
random.seed(7)
tot = eg = 0
ex = []
for S in FINIS + [MAT2]:
    for n in (1, 2):
        P = list(points(S, n))
        for _ in range(15):
            Z = random.sample(P, random.randint(1, 3))
            for q in (1, 2):
                N, K, cond, res, borne = ligne(S, n, q, Z)
                tot += 1
                assert res >= borne
                if res == borne:
                    eg += 1
                elif len(ex) < 4:
                    ex.append((S.nom, n, q, K, cond, res, borne))
print(f"cas={tot} égalités={eg} ; minoration jamais violée ; exemples d'écart : {ex}")
