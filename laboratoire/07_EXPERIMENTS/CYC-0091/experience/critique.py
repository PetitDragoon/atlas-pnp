"""E2, aide : G_{k,r} est-il 4-critique ? Pour chaque orbite de sommet (z, ou (0,i)) et chaque orbite
d'arête, on teste par retour arrière si le graphe privé de ce sommet / de cette arête est 3-coloriable.
Usage : python3 -B critique.py k r"""
import sys
sys.setrecursionlimit(10000)
from homomorphismes import graphe
def col3(N, adj, absent=set(), sans=None):
    V=[v for v in range(N) if v not in absent]
    ordre=[]; vu=set()
    # ordre : degré décroissant, voisins d'abord
    while len(ordre)<len(V):
        cand=[v for v in V if v not in vu]
        v=max(cand,key=lambda x:(sum(1 for w in adj[x] if w in vu),len(adj[x])))
        vu.add(v); ordre.append(v)
    c={}
    def voisins(v):
        return [w for w in adj[v] if w not in absent and not (sans and {v,w}==set(sans))]
    def rec(t):
        if t==len(ordre): return True
        v=ordre[t]
        for a in range(3):
            if all(c.get(w)!=a for w in voisins(v)):
                c[v]=a
                if rec(t+1): return True
                del c[v]
        return False
    return rec(0)
k,r=map(int,sys.argv[1:3]); N,adj=graphe(k,r); n=2*k+1
print(f"G_{{{k},{r}}} 3-coloriable : {col3(N,adj)}")
for v in [N-1]+[i*n for i in range(r+1)]:
    print(f"  privé du sommet {'z' if v==N-1 else (0, v//n)} : 3-coloriable = {col3(N,adj,absent={v})}")
aretes=[(0,1)]+[(i*n, (i+1)*n+1) for i in range(r)]+[(r*n, N-1)]
for e in aretes:
    print(f"  privé de l'arête {e} : 3-coloriable = {col3(N,adj,sans=e)}")
