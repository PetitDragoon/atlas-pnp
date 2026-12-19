"""Essai : existe-t-il un témoin supporté par les monômes multilinéaires en U (chaque étiquette k
porte au plus un x et un y) ? Usage : python3 -I essai_multilin.py p n N D"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebre import Elim
import ns_xy

def multilin(S, u):
    cx = [0]*S.n; cy = [0]*S.n
    for v in u:
        t, a, b = S.decode(v)
        if t == "x":
            cx[b] += 1
            if cx[b] > 1: return False
        else:
            cy[a] += 1
            if cy[a] > 1: return False
    return True

p, n, N, D = map(int, sys.argv[1:5])
S = ns_xy.Sys(n, N)
cols = S.colonnes(D)
rows = []
mons = {(): 0}
for (m, i, j) in cols:
    if not multilin(S, m):
        continue
    pr = {u: c % p for u, c in S.produit(m, i, j).items() if c % p and multilin(S, u)}
    if pr:
        rows.append(pr)
        for u in pr: mons.setdefault(u, len(mons))
ordre = sorted(mons, key=lambda u: (-len(u), u)); idx = {u:k for k,u in enumerate(ordre)}
E = Elim(p, len(ordre)); E.ajoute({idx[()]:1, len(ordre):1})
ok = all(E.ajoute({idx[u]: v for u, v in pr.items()}) for pr in rows)
print(f"p={p} n={n} N={N} D={D} : {len(rows)} contraintes, {len(ordre)} inconnues ->", "témoin multilinéaire" if ok else "aucun témoin multilinéaire")
