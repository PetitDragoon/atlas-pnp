"""CYC-0098 · B · exploration de la structure des certificats (restrictions du support).

Cherche un certificat de degré D dont les multiplicateurs n'emploient que des indices intérieurs
dans K et des indices extérieurs dans R (les équations f_{ij} restent entières, et les (i, j)
retenus sont dans R x R). Sert à deviner une famille ; ne sert à aucune valeur de la table.
Usage : python3 -I structure.py n p D nbK nbR
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns


def essai(n, p, D, K, R):
    F = ns.Corps(p)
    cols = [c for c in ns.construire(n, D)
            if c[1] in R and c[2] in R and all(
                (ns.nom_var(n, v)[2] in K and ns.nom_var(n, v)[1] in R) if ns.nom_var(n, v)[0] == "x"
                else (ns.nom_var(n, v)[1] in K and ns.nom_var(n, v)[2] in R) for v in c[0])]
    pivots = {}
    for (m, i, j) in cols:
        v = {}
        for (u, c) in ns.produit(n, m, i, j):
            v[u] = F.c(v.get(u, 0) + c)
        v = {u: c for u, c in v.items() if c != 0}
        while v:
            top = max(v, key=ns.cle)
            if top in pivots:
                pv = pivots[top]
                f = v[top] * F.inv(pv[top])
                for u, c in pv.items():
                    nv = F.c(v.get(u, 0) - f * c)
                    if nv == 0:
                        v.pop(u, None)
                    else:
                        v[u] = nv
            else:
                pivots[top] = v
                if top == ():
                    return True, len(cols)
                break
    return False, len(cols)


if __name__ == "__main__":
    n, p, D, nk, nr = map(int, sys.argv[1:6])
    ok, nc = essai(n, p, D, set(range(nk)), set(range(nr)))
    print(f"n={n} p={p} D={D} K=[{nk}] R=[{nr}] : {nc} colonnes, certificat : {ok}")
