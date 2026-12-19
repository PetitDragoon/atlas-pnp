# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B q5_region_interactive.py > q5_sortie.txt
"""Question 5 : frontière s = c(1 - κ_q) de la région (c, s).
Pour chaque témoin (𝒵 = S^{2n}), on construit le vérificateur sans prouveur
(avec probabilité c : q points d'une translatée uniforme d'une réunion maximale,
accepter si toutes les valeurs égalent H ; sinon rejeter) et on calcule exactement
sa complétude et sa sûreté (max sur a). On compare à c(1 - κ_q), κ_q = C_q/N."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *
from q3_q4_erreurs_exactes import partitions_et_D, unions

if __name__ == '__main__':
    c = Fr(9, 10)
    for S in FINIS:
        for n in (1, 2):
            N = 2 ** n
            idx = indices(n)
            _, Ds = partitions_et_D(S, n)
            Dn = {frozenset(idx.index(a) for a in D) for D in Ds}
            for q in (1, 2, 3):
                U0 = max(unions(Dn, q, N), key=len)
                C = len(U0)
                # translatées : a -> a xor g ; probabilité que a soit couvert
                def tr(U, g):
                    return {idx.index(tuple(x ^ y for x, y in zip(idx[v], g))) for v in U}
                couv = [Fr(sum(1 for g in idx if a in tr(U0, g)), N) for a in range(N)]
                compl = c
                surete = max(c * (1 - p) for p in couv)
                assert min(couv) == Fr(C, N)
                assert surete == c * (1 - Fr(C, N))
                print(f'{S.nom:7s} n={n} q={q} : kappa={Fr(C, N)} ; vérificateur seul : c={compl}, s={surete} = c(1-kappa)')
