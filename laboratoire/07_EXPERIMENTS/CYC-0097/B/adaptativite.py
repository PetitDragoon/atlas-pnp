# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B adaptativite.py > sortie_adaptativite.txt
"""Ce que l'adaptativité apporte à la restitution : jeu exact restreint aux algorithmes
non adaptatifs (q points fixés d'avance, partition produit) contre le jeu adaptatif."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jeux import preparer, partitions_realisables, valeur_min_max, pareto, vecteurs_restitution, vecteurs_decision
from semianneaux import FINIS, MAT2

def produit(N, reps, q):
    out = set()
    for ch in itertools.combinations_with_replacement(reps, q):
        cl = {}
        for x in range(N + 1):
            cl.setdefault(tuple(e[x] for e in ch), set()).add(x)
        out.add(frozenset(frozenset(c) for c in cl.values()))
    return out

for S in FINIS + [MAT2]:
    for n in (1, 2):
        N, rep, fam = preparer(S, n)
        for q in (1, 2, 3):
            ad = partitions_realisables(N, rep, q)
            na = produit(N, rep, q)
            ra = valeur_min_max(pareto(vecteurs_restitution(ad, N)))
            rn = valeur_min_max(pareto(vecteurs_restitution(na, N)))
            da = valeur_min_max(pareto(vecteurs_decision(ad, N)))
            dn = valeur_min_max(pareto(vecteurs_decision(na, N)))
            if (ra, da) != (rn, dn) or q == 2:
                print(f"{S.nom:8s} n={n} q={q} restitution adaptative={ra} non adaptative={rn} | décision {da} / {dn}")
