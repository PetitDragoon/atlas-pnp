# CYC-0087, explorateur B : réfutation en calcul polynomial de degré d (codage booléen figé), par clôture :
# V = vect{m*p : deg <= d} (quotient multilinéaire, U tués) ; tant que de nouveaux éléments de degré <= d-1
# apparaissent dans V, on ajoute leurs produits par chaque variable. Réfutation ssi 1 est dans V.
# Usage : python3 -B pc_degre.py k r p d   (p = 0 : rationnels exacts)
import sys, itertools, time
from fractions import Fraction
from ns_orbites import graphe

def pc(k, r, p, d):
    t0 = time.time()
    N, E, adj, rot, ref = graphe(k, r)
    # colonnes : monômes multilinéaires, au plus une couleur par sommet, ordonnés par degré
    idx = {}
    for e in range(d+1):
        for vs in itertools.combinations(range(N), e):
            for cs in itertools.product(range(3), repeat=e):
                idx[frozenset(zip(vs, cs))] = len(idx)
    inv_idx = {c: m for m, c in idx.items()}
    deg = lambda c: len(inv_idx[c])
    piv = {}
    def red(row):
        while row:
            c = max(row)
            if c in piv:
                f = row[c]
                for cc, vv in piv[c].items():
                    x = row.get(cc, 0) - f*vv
                    if p: x %= p
                    if x: row[cc] = x
                    else: row.pop(cc, None)
            else:
                inv = pow(row[c], p-2, p) if p else 1/Fraction(row[c])
                piv[c] = {cc: (vv*inv % p if p else vv*inv) for cc, vv in row.items()}
                return c
        return None
    def mul(m, poly):
        out = {}
        for t, cf in poly.items():
            x = m | t
            if len({v for v, a in x}) < len(x): continue
            c = idx[x]; out[c] = (out.get(c, 0) + cf) % p if p else out.get(c, 0) + cf
        return {c: v for c, v in out.items() if v}
    axes = []
    for v in range(N):
        axes.append(({frozenset([(v, a)]): 1 for a in range(3)} | {frozenset(): (p-1 if p else -1)}, 1))
    for e in E:
        u, v = tuple(e)
        for a in range(3): axes.append(({frozenset([(u, a), (v, a)]): 1}, 2))
    nouveaux = []
    for q, dq in axes:
        for e in range(0, d-dq+1):
            for vs in itertools.combinations(range(N), e):
                for cs in itertools.product(range(3), repeat=e):
                    row = mul(frozenset(zip(vs, cs)), q)
                    if row:
                        c = red(row)
                        if c is not None and deg(c) <= d-1: nouveaux.append(c)
    tour = 0
    while nouveaux and 0 not in piv:
        tour += 1
        file = nouveaux; nouveaux = []
        for c in file:
            ligne = piv[c]
            poly = {inv_idx[cc]: vv for cc, vv in ligne.items()}
            for v in range(N):
                for a in range(3):
                    row = mul(frozenset([(v, a)]), poly)
                    if row:
                        c2 = red(row)
                        if c2 is not None and deg(c2) <= d-1: nouveaux.append(c2)
        print(f"   tour {tour} : rang {len(piv)}, nouveaux de degré <= {d-1} : {len(nouveaux)}  [{time.time()-t0:.1f} s]", flush=True)
    return 0 in piv

if __name__ == '__main__':
    k, r, p, d = map(int, sys.argv[1:5])
    print(f"G_{{{k},{r}}} F_{p} : réfutation PC de degré {d} ?", pc(k, r, p, d))
