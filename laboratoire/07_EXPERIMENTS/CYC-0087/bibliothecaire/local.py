# Degré NS local sur F2 (codage booléen figé) pour S(F) sur un 4-cycle,
# et pour s(u,v)+s(v,u)+1 sur une arête. Programme écrit par le bibliothécaire.
import itertools
def system(nv, edges):
    var = {(v, a): 3*v+a for v in range(nv) for a in range(3)}
    ax = []
    for v in range(nv):
        ax.append([frozenset([var[v, a]]) for a in range(3)] + [frozenset()])  # S
        for a, b in itertools.combinations(range(3), 2):
            ax.append([frozenset([var[v, a], var[v, b]])])  # U
    for (u, v) in edges:
        for a in range(3):
            ax.append([frozenset([var[u, a], var[v, a]])])  # A
    return var, ax
def mlprod(m, poly):
    out = {}
    for t in poly:
        x = m | t
        out[x] = out.get(x, 0) ^ 1
    return frozenset(x for x, c in out.items() if c)
def member(nv, edges, target, dmax):
    var, ax = system(nv, edges)
    N = 3*nv
    for d in range(0, dmax+1):
        rows = []
        for p in ax:
            dp = max(len(t) for t in p)
            if dp > d: continue
            for e in range(0, d-dp+1):
                for m in itertools.combinations(range(N), e):
                    rows.append(mlprod(frozenset(m), p))
        idx = {}
        def vec(poly):
            v = 0
            for t in poly:
                if t not in idx: idx[t] = len(idx)
                v |= 1 << idx[t]
            return v
        basis = {}  # pivot -> vec
        def reduce(v):
            while v:
                p = v.bit_length()-1
                if p in basis: v ^= basis[p]
                else: return v
            return 0
        for r in rows:
            v = reduce(vec(r))
            if v: basis[v.bit_length()-1] = v
        if reduce(vec(target(var))) == 0:
            return d
    return None
def s(var, u, v):
    return [frozenset([var[u, a], var[v, (a+1) % 3]]) for a in range(3)]
def SF(var):
    cyc = [0, 1, 2, 3]; acc = {}
    for u, v in zip(cyc, cyc[1:]+cyc[:1]):
        for t in s(var, u, v): acc[t] = acc.get(t, 0) ^ 1
    return frozenset(t for t, c in acc.items() if c)
print('arête, s(u,v)+s(v,u)+1 :', member(2, [(0, 1)], lambda var: frozenset(set(s(var, 0, 1)) ^ set(s(var, 1, 0)) ^ {frozenset()}), 6))
print('4-cycle, S(F) :', member(4, [(0, 1), (1, 2), (2, 3), (3, 0)], SF, 8))
