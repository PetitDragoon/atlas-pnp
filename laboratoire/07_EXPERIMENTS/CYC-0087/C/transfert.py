"""Graphe de transfert T_r des colonnes de M_r(C_n), couleur de z fixee a 0.

Sommet de T_r : coloration (c_0..c_r) d'une colonne {(v,0),...,(v,r)} avec c_r != 0 (= c(z)).
Arete : deux colonnes compatibles pour deux sommets voisins u, v du cycle de base :
  c_u[0] != c_v[0] ;  c_u[i] != c_v[i+1] et c_v[i] != c_u[i+1] pour 0 <= i < r.
Une 3-coloration de G_{k,r} (avec c(z)=0) est une marche fermee de longueur 2k+1 dans T_r.
On teste la bipartition de T_r et on cherche les plus petits ensembles S de coordonnees tels qu'une
bipartition ne depende que de (c_i)_{i in S} (bipartition du graphe quotient, sans boucle).
Usage : python3 transfert.py rmax
"""
import sys
import itertools


def construire(r):
    cols = [c for c in itertools.product(range(3), repeat=r + 1) if c[r] != 0]
    def compat(a, b):
        if a[0] == b[0]:
            return False
        for i in range(r):
            if a[i] == b[i + 1] or b[i] == a[i + 1]:
                return False
        return True
    adj = {c: [d for d in cols if compat(c, d)] for c in cols}
    return cols, adj


def biparti(sommets, aretes):
    """aretes : dict sommet -> ensemble de voisins (sommets du quotient). Renvoie coloration ou None."""
    col = {}
    for s in sommets:
        if s in col:
            continue
        col[s] = 0
        pile = [s]
        while pile:
            u = pile.pop()
            for w in aretes.get(u, ()):
                if w == u:
                    return None
                if w not in col:
                    col[w] = 1 - col[u]; pile.append(w)
                elif col[w] == col[u]:
                    return None
    return col


if __name__ == '__main__':
    rmax = int(sys.argv[1])
    for r in range(1, rmax + 1):
        cols, adj = construire(r)
        actifs = [c for c in cols if adj[c]]
        nA = sum(len(v) for v in adj.values()) // 2
        b = biparti(actifs, {c: set(adj[c]) for c in actifs})
        # composantes
        vus = set(); ncomp = 0
        for c in actifs:
            if c in vus:
                continue
            ncomp += 1; pile = [c]; vus.add(c)
            while pile:
                u = pile.pop()
                for w in adj[u]:
                    if w not in vus:
                        vus.add(w); pile.append(w)
        print(f'r={r}: colonnes={len(cols)} non isolees={len(actifs)} aretes={nA} composantes={ncomp} '
              f'biparti={b is not None}')
        trouve = []
        for taille in range(1, r + 2):
            for S in itertools.combinations(range(r + 1), taille):
                proj = lambda c: tuple(c[i] for i in S)
                Q = {}
                for c in actifs:
                    for d in adj[c]:
                        Q.setdefault(proj(c), set()).add(proj(d))
                bq = biparti(list(Q), Q)
                if bq is not None:
                    trouve.append((S, bq))
            if trouve:
                break
        for S, bq in trouve:
            print(f'   bipartition ne dependant que des niveaux {S} :')
            for key in sorted(bq):
                print(f'      {key} -> {bq[key]}')
