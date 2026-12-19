"""CYC-0091, A : composantes du graphe des états de colonne T_r (z de couleur 0) et degré
minimal, sur F_p, d'une fonction « côté » obtenue en retournant des composantes de [K > 0].
Usage : python3 -B composantes.py rmax"""
import sys, itertools
from degre_cote import K, coefficients, degre

def compat(a, b, r):
    if a[0] == b[0]: return False
    for i in range(r):
        if a[i] == b[i+1] or a[i+1] == b[i]: return False
    return True

rmin, rmax = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, int(sys.argv[1]))
for r in range(rmin, rmax+1):
    E = [c for c in itertools.product(range(3), repeat=r+1) if c[r] != 0]
    ix = {c: i for i, c in enumerate(E)}
    par = list(range(len(E)))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    nar = 0
    for a in E:
        for b in E:
            if ix[a] < ix[b] and compat(a, b, r):
                nar += 1
                assert K(a, r) == -K(b, r)
                par[f(ix[a])] = f(ix[b])
    comps = {}
    for c in E: comps.setdefault(f(ix[c]), []).append(c)
    cl = list(comps.values())
    tailles = sorted(len(x) for x in cl)
    msg = f"r={r} : {len(E)} états, {nar} arêtes, {len(cl)} composantes, tailles {tailles[:8]}{'...' if len(tailles)>8 else ''}"
    if len(cl) <= 12:
        base = {c: (1 if K(c, r) > 0 else 0) for c in E}
        best = {}
        for flips in itertools.product((0, 1), repeat=len(cl) - 1):
            g = dict(base)
            for fl, comp in zip(flips, cl[1:]):
                if fl:
                    for c in comp: g[c] = 1 - g[c]
            co = coefficients(g, r)
            for p in (0, 3, 5, 7):
                dg = degre(co, p)
                best[p] = min(best.get(p, 99), dg)
        msg += " ; degré minimal sur les retournements : " + ", ".join(f"{'Q' if p==0 else 'F_'+str(p)}={best[p]}" for p in best)
    print(msg, flush=True)
