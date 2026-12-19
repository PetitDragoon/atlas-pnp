"""Requête : existe-t-il une symétrie d'arité n dont toutes les valeurs de Shapley sont au plus a/b ?
Valeur de Shapley de i = somme, sur les arêtes sensibles de direction i (point bas de poids k hors i),
de k!(m-k)!/(m+1)!, m = n-1 (formule d'Owen). Codage : compteur pondéré par ordre (unités entières).
Témoin recontrôlé par est_symetrie et valeurs de Shapley recalculées en fractions exactes.

    python3 -B requete_shapley.py 8 1 7 kissat 1200
"""
import sys, os, time
from fractions import Fraction
from math import factorial, gcd
from functools import reduce
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from sat_influence import Formule


def au_plus_pondere(F, items, B):
    """items : liste (variable, poids entier >0) ; somme des poids des variables vraies <= B."""
    prev = {}
    for x, w in items:
        cur = {}
        def s(v):
            if v not in cur: cur[v] = F.nouvelle()
            return cur[v]
        if w > B:
            F.cl.append([-x])
        else:
            F.cl.append([-x, s(w)])
        for v, sv in prev.items():
            F.cl.append([-sv, s(v)])
            if v + w > B:
                F.cl.append([-x, -sv])
            else:
                F.cl.append([-x, -sv, s(v + w)])
        prev = cur


n, a, b = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
solveur = sys.argv[4] if len(sys.argv) > 4 else "kissat"
limite = int(sys.argv[5]) if len(sys.argv) > 5 else 600
m = n - 1
c = [factorial(k) * factorial(m - k) for k in range(n)]
g = reduce(gcd, c)
unites = [x // g for x in c]
total = factorial(n) // g                     # Shapley 1 = total unités
B = (a * total) // b                          # Shapley <= a/b
t0 = time.time()
F = Formule((1 << (n - 1)) - 1)
F.cl.extend(K.clauses_symetrie(n))
plein = (1 << n) - 1
for i in range(n):
    bit = 1 << i
    vues = set(); items = []
    for x in range(1 << n):
        if x & bit: continue
        y = x | bit
        rep = min(x, plein ^ y)
        if rep in vues: continue
        vues.add(rep)
        k = bin(x).count("1")
        lx, ly = K.litteral(x, n), K.litteral(y, n)
        d = F.nouvelle()
        if isinstance(lx, bool) and isinstance(ly, bool):
            F.cl.append([d] if lx != ly else [-d])
        elif isinstance(lx, bool) or isinstance(ly, bool):
            cst, l = (lx, ly) if isinstance(lx, bool) else (ly, lx)
            F.cl.append([d, l] if cst else [d, -l])
        else:
            F.cl += [[d, -lx, ly], [d, lx, -ly]]
        items.append((d, 2 * unites[k]))     # la classe compte deux arêtes de même poids
    au_plus_pondere(F, items, B)
r = F.resoudre(solveur, limite)
verdict = "SAT" if r else ("UNSAT" if r is False else "délai dépassé")
print(f"arité {n}, Shapley max <= {a}/{b} : {verdict} ({time.time() - t0:.0f} s, {F.nv} variables, {len(F.cl)} clauses)", flush=True)
if r:
    f = K.valeurs_depuis_modele({v for v in r if v < (1 << (n - 1))}, n)
    sh = K.influences(f, n)
    print("   recontrôle direct :", K.est_symetrie(f, n), "; Shapley :", [str(v) for v in sh], "; max", float(max(sh)),
          "; unate :", K.est_unate(f, n), flush=True)
    print("   1-points :", " ".join(K.table(f, n)), flush=True)
