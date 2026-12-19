# CYC-0091 explorateur C : degres locaux utilises par les certificats d'enroulement.
# deg_appartenance(H, f, p) = plus petit D tel que f soit dans l'ideal P(H) avec des
# multiplicateurs de degre <= D (Nullstellensatz « f au lieu de 1 »), dans le codage reduit.
# f est donne comme polynome sur les variables x_{v,a} (a in 1..3) : dict {tuple((v,a)...): coef}.
import itertools, sys
from fractions import Fraction

def reduire_poly(f, adj):
    """substitue x_{v,3} = 1 - y_{v,1} - y_{v,2}, multilinearise, annule les monomes impropres.
    renvoie dict {frozenset((v,c)) : coef} (c in {1,2})."""
    out = {}
    for mon, cf in f.items():
        # developpe
        partiels = [({}, cf)]
        for (v, a) in mon:
            nv = []
            for (asg, c) in partiels:
                choix = [(a, 1)] if a != 3 else [(None, 1), (1, -1), (2, -1)]
                for (b, s) in choix:
                    d = dict(asg)
                    if b is not None:
                        if v in d and d[v] != b: continue
                        d[v] = b
                    nv.append((d, c * s))
            partiels = nv
        for (asg, c) in partiels:
            ok = all(not (asg.get(w) == col) for v, col in asg.items() for w in adj[v])
            if not ok: continue
            key = frozenset(asg.items())
            out[key] = out.get(key, 0) + c
    return {k: v for k, v in out.items() if v}

def generateurs(Vs, E, adj, D):
    gens = []
    for (u, v) in E:
        autres = [x for x in Vs if x not in (u, v)]
        for t in range(0, D - 1):
            for S in itertools.combinations(autres, t):
                for cols in itertools.product((1, 2), repeat=t):
                    asg = dict(zip(S, cols))
                    if any(asg.get(w) == c for x, c in asg.items() for w in adj[x]): continue
                    row = {}
                    for a in (None, 1, 2):
                        for b in (None, 1, 2):
                            if a is not None and b is not None and a == b: continue
                            d = dict(asg); sg = 1
                            if a is not None:
                                if any(d.get(w) == a for w in adj[u]): continue
                                d[u] = a; sg = -sg
                            if b is not None:
                                if any(d.get(w) == b for w in adj[v]): continue
                                d[v] = b; sg = -sg
                            key = frozenset(d.items())
                            row[key] = row.get(key, 0) + sg
                    gens.append(row)
    return gens

def dans_span(gens, cible, p):
    cols = {}
    def cid(k):
        if k not in cols: cols[k] = len(cols)
        return cols[k]
    piv = {}
    def red(row):
        row = {cid(k): v % p for k, v in row.items() if v % p}
        while row:
            lead = max(row)
            if lead not in piv: return row
            pr = piv[lead]; f = row[lead] * pow(pr[lead], p - 2, p) % p
            for c, x in pr.items():
                y = (row.get(c, 0) - f * x) % p
                if y: row[c] = y
                else: row.pop(c, None)
        return row
    for g in gens:
        r = red(g)
        if r: piv[max(r)] = r
    return not red(cible)

def deg_appartenance(Vs, E, f, p, Dmax=8):
    adj = {v: set() for v in Vs}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    cible = reduire_poly(f, adj)
    if not cible: return 0
    for D in range(2, Dmax + 1):
        if dans_span(generateurs(Vs, E, adj, D), cible, p):
            return D
    return None

def pas_poly(u, v):
    """step(u->v) = sum_a x_{u,a} x_{v,a+1} - x_{u,a} x_{v,a-1}"""
    f = {}
    for a in (1, 2, 3):
        b = a % 3 + 1; c = (a - 2) % 3 + 1
        f[((u, a), (v, b))] = f.get(((u, a), (v, b)), 0) + 1
        f[((u, a), (v, c))] = f.get(((u, a), (v, c)), 0) - 1
    return f

def add(f, g, s=1):
    h = dict(f)
    for k, v in g.items(): h[k] = h.get(k, 0) + s * v
    return {k: v for k, v in h.items() if v}

def mul(f, g):
    h = {}
    for k1, v1 in f.items():
        for k2, v2 in g.items():
            k = k1 + k2; h[k] = h.get(k, 0) + v1 * v2
    return {k: v for k, v in h.items() if v}

def S_cycle(cyc):
    f = {}
    for i in range(len(cyc)):
        f = add(f, pas_poly(cyc[i], cyc[(i + 1) % len(cyc)]))
    return f

if __name__ == '__main__':
    for p in (3, 5, 7, 1000003):
        # face : 4-cycle a,b,c,b'
        Vs = [0, 1, 2, 3]; E = [(0, 1), (1, 2), (2, 3), (0, 3)]
        print('p', p, 'face S(dQ) :', deg_appartenance(Vs, E, S_cycle([0, 1, 2, 3]), p))
        for l in (3, 5, 7):
            Vs = list(range(l)); E = [(i, (i + 1) % l) for i in range(l)]
            S = S_cycle(Vs)
            f = add(mul(S, S), {(): -9})
            print('   cycle', l, ': S^2-9 :', deg_appartenance(Vs, E, f, p, Dmax=l + 2),
                  '| S lui-meme (S==0 sur les colorations ?)', deg_appartenance(Vs, E, S, p, Dmax=l + 2))
