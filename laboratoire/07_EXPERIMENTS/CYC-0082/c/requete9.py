"""Requêtes SAT ponctuelles à l'arité 9 (pas de dichotomie complète, trop coûteuse) :
  maxtot K : existe-t-il une symétrie avec au moins K classes d'arêtes pivots (influence totale ≥ K/128) ?
  minmax K : existe-t-il une symétrie dont chaque coordonnée a au plus K classes pivots (influence ≤ K/128) ?
Tout témoin est recontrôlé par le codage SAT « matrice » de cegar.py et par énumération directe.

    python3 -B requete9.py maxtot 389 [kissat] [N, défaut 9]
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extremes as E, cegar as G
from noyau import *

if __name__ == "__main__":
    mode, k = sys.argv[1], int(sys.argv[2]); sv = sys.argv[3] if len(sys.argv) > 3 else "kissat"
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 9; t0 = time.time(); f = E.essai(n, mode, k, sv)
    print(f"arité {n}, {mode}, K = {k} ({k / (1 << (n - 2)):.4f}) : {'TÉMOIN' if f else 'aucun'} ({time.time() - t0:.0f} s)", flush=True)
    if f:
        inf = influences_p(f, n, 0.5)
        print("   matrice violée (SAT indépendant) :", G.matrice_violee(f, n), "· énumération directe :", est_symetrie_rapide(f, n)[0])
        print("   influences :", [round(v, 4) for v in inf], "totale", round(sum(inf), 4), "· unate", unate(f, n))
        print("   table :", format(int("".join(map(str, reversed(f))), 2), "x"))
