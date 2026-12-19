"""Plus grande influence totale uniforme d'une symétrie du cas nº 16, par SAT : existe-t-il une
symétrie dont la somme, sur toutes les directions, des classes d'arêtes sensibles est au moins T ?
(Influence totale = T / 2^(n-2).) Témoins recontrôlés par est_symetrie.

    python3 -B sat_influence_totale.py n T [solveur] [limite]
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from sat_influence import Formule, mesurer


def xor_exact(F, n, i):
    plein = (1 << n) - 1
    b = 1 << i
    vues = set(); ds = []
    for x in range(1 << n):
        if x & b: continue
        y = x | b
        rep = min(x, plein ^ y)
        if rep in vues: continue
        vues.add(rep)
        lx, ly = K.litteral(x, n), K.litteral(y, n)
        d = F.nouvelle(); ds.append(d)
        if isinstance(lx, bool) and isinstance(ly, bool):
            F.cl.append([d] if lx != ly else [-d]); continue
        if isinstance(lx, bool) or isinstance(ly, bool):
            c, l = (lx, ly) if isinstance(lx, bool) else (ly, lx)
            # d <-> (l != c)
            if c: F.cl += [[d, l], [-d, -l]]
            else: F.cl += [[d, -l], [-d, l]]
            continue
        F.cl += [[d, -lx, ly], [d, lx, -ly], [-d, lx, ly], [-d, -lx, -ly]]
    return ds


n, T = int(sys.argv[1]), int(sys.argv[2])
solveur = sys.argv[3] if len(sys.argv) > 3 else "cadical"
limite = int(sys.argv[4]) if len(sys.argv) > 4 else 600
t0 = time.time()
F = Formule((1 << (n - 1)) - 1)
F.cl.extend(K.clauses_symetrie(n))
ds = []
for i in range(n):
    ds += xor_exact(F, n, i)
F.au_plus([-d for d in ds], len(ds) - T)   # au moins T sensibles
r = F.resoudre(solveur, limite)
verdict = "SAT" if r else ("UNSAT" if r is False else "délai dépassé")
print(f"arité {n}, influence totale >= {T}/2^{n-2} = {T / 2 ** (n - 2):.4f} : {verdict} ({time.time() - t0:.0f} s)", flush=True)
if r:
    f = K.valeurs_depuis_modele({v for v in r if v < (1 << (n - 1))}, n)
    infl = mesurer(f, n)
    print("   recontrôle direct :", K.est_symetrie(f, n), "; influences :", [round(v, 4) for v in infl],
          "; totale", round(sum(infl), 4), "; unate :", K.est_unate(f, n), flush=True)
    print("   1-points :", " ".join(K.table(f, n)), flush=True)
