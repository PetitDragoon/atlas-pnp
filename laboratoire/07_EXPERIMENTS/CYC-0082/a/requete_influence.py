"""Requête unique : existe-t-il une symétrie d'arité n dont chaque coordonnée a au plus K classes
d'arêtes sensibles (influence uniforme <= K / 2^(n-2)) ? Témoin recontrôlé par est_symetrie.

    python3 -B requete_influence.py 8 19 kissat 1200
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from sat_influence import formule, mesurer

n, k = int(sys.argv[1]), int(sys.argv[2])
solveur = sys.argv[3] if len(sys.argv) > 3 else "kissat"
limite = int(sys.argv[4]) if len(sys.argv) > 4 else 600
t0 = time.time()
F = formule(n, k)
r = F.resoudre(solveur, limite)
verdict = "SAT" if r else ("UNSAT" if r is False else "délai dépassé")
print(f"arité {n}, K={k} (influence max <= {k / 2 ** (n - 2):.4f}), {solveur} : {verdict} ({time.time() - t0:.0f} s, "
      f"{F.nv} variables, {len(F.cl)} clauses)", flush=True)
if r:
    f = K.valeurs_depuis_modele({v for v in r if v < (1 << (n - 1))}, n)
    print("   recontrôle direct :", K.est_symetrie(f, n), "; influences :", [round(v, 4) for v in mesurer(f, n)],
          "; unate :", K.est_unate(f, n), flush=True)
    print("   1-points :", " ".join(K.table(f, n)), flush=True)
