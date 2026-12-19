# CYC-0091 : le complexe des carres de G_{k,r} est-il un plan projectif ?
# Liste tous les 4-cycles, verifie : chaque arete dans exactement 2 carres, lien de chaque
# sommet = un cycle, V - E + F = 1, rangs de H_1 sur Q (p grand), F_2, F_3, F_5.
import itertools, sys
from ns import graphe
def rang(M, ncols, p):
    piv = {}; rk = 0
    for row in M:
        row = {c: v % p for c, v in row.items() if v % p}
        while row:
            l = max(row)
            if l not in piv: piv[l] = row; rk += 1; break
            pr = piv[l]; f = row[l] * pow(pr[l], p - 2, p) % p
            for c, x in pr.items():
                y = (row.get(c, 0) - f * x) % p
                if y: row[c] = y
                else: row.pop(c)
    return rk
for k in range(1, 5):
    for r in range(1, 5):
        V, E, idx, z = graphe(k, r)
        adj = {v: set() for v in range(V)}
        for u, v in E: adj[u].add(v); adj[v].add(u)
        eid = {frozenset(e): i for i, e in enumerate(E)}
        carres = set()
        for a in range(V):
            for b, d in itertools.combinations(sorted(adj[a]), 2):
                for c in adj[b] & adj[d]:
                    if c != a and c not in adj[a]:
                        cyc = (a, b, c, d)
                        # forme canonique
                        rots = [cyc[i:] + cyc[:i] for i in range(4)]
                        rots += [tuple(reversed(x)) for x in rots]
                        carres.add(min(rots))
        F = len(carres)
        inc = {i: 0 for i in range(len(E))}
        for q in carres:
            for i in range(4): inc[eid[frozenset((q[i], q[(i+1) % 4]))]] += 1
        bord_ok = all(x == 2 for x in inc.values())
        # matrices de bord orientees
        d1 = []  # lignes = aretes orientees u<v : -u + v  (on calcule rang de d1^T via lignes)
        for (u, v) in E: d1.append({u: -1, v: 1})
        d2 = []
        for q in carres:
            row = {}
            for i in range(4):
                u, v = q[i], q[(i+1) % 4]
                e = eid[frozenset((u, v))]; s = 1 if u < v else -1
                row[e] = row.get(e, 0) + s
            d2.append(row)
        res = []
        for p in (2, 3, 5, 1000003):
            r1 = rang(d1, V, p); r2 = rang(d2, len(E), p)
            res.append(f"H1(F{p if p<100 else 'grand'})={len(E)-r1-r2}")
        print(f"k={k} r={r} V={V} E={len(E)} F={F} V-E+F={V-len(E)+F} chaque arete dans 2 carres={bord_ok} " + " ".join(res))
