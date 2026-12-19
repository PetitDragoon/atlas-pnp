# Contrôles du bibliothécaire : (1) identité polynomiale sur F2
#   1 = sum_F S(F) + sum_{paires opposées} (s(e)+s(ebar)+1)  pour G_{k,r} ;
# (2) appartenance de 1 à l'espace NS de degré d sur F2 pour de petits graphes.
import itertools, sys
sys.path.insert(0, '/tmp/session')
from faces import graph, faces
def identity(k, r):
    V, E = graph(k, r); F = faces(k, r)
    vid = {v: i for i, v in enumerate(V)}
    def s(u, v):
        return [frozenset([(vid[u], a), (vid[v], (a+1) % 3)]) for a in range(3)]
    acc = {}
    def addp(p):
        for t in p: acc[t] = acc.get(t, 0) ^ 1
    dirs = {}
    for f in F:
        for a, b in zip(f, f[1:]+f[:1]):
            addp(s(a, b)); dirs.setdefault(frozenset((a, b)), []).append((a, b))
    for e, d in dirs.items():
        if d[0] != d[1]:
            a, b = d[0]; addp(s(a, b)); addp(s(b, a)); addp([frozenset()])
    return sorted(t for t, c in acc.items() if c)
for k, r in [(1, 1), (2, 1), (3, 2), (4, 3), (5, 4), (3, 5)]:
    print('identité G', k, r, ':', identity(k, r) == [frozenset()])
def ns_one(nv, edges, d):
    N = 3*nv; var = lambda v, a: 3*v+a
    ax = []
    for v in range(nv):
        ax.append([frozenset([var(v, a)]) for a in range(3)] + [frozenset()])
        for a, b in itertools.combinations(range(3), 2):
            ax.append([frozenset([var(v, a), var(v, b)])])
    for (u, v) in edges:
        for a in range(3): ax.append([frozenset([var(u, a), var(v, a)])])
    idx = {frozenset(): 0}; basis = {}
    def vec(poly):
        x = 0
        for t in poly:
            if t not in idx: idx[t] = len(idx)
            x ^= 1 << idx[t]
        return x
    def reduce(v):
        while v:
            p = v.bit_length()-1
            if p in basis: v ^= basis[p]
            else: return v
        return 0
    for p in ax:
        dp = max(len(t) for t in p)
        for e in range(0, d-dp+1):
            for m in itertools.combinations(range(N), e):
                m = frozenset(m); out = {}
                for t in p:
                    x = m | t; out[x] = out.get(x, 0) ^ 1
                v = reduce(vec([x for x, c in out.items() if c]))
                if v: basis[v.bit_length()-1] = v
    return reduce(1) == 0
K4 = [(a, b) for a, b in itertools.combinations(range(4), 2)]
print('K4 d=2,3 :', ns_one(4, K4, 2), ns_one(4, K4, 3))
for k, r in [(1, 1), (2, 1)]:
    V, E = graph(k, r); vid = {v: i for i, v in enumerate(V)}
    ed = [tuple(vid[x] for x in e) for e in E]
    for d in (2, 3):
        print('G', k, r, 'F2, d =', d, ':', ns_one(len(V), ed, d))
