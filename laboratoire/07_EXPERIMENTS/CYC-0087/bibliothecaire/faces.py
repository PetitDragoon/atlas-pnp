# Vérification du bibliothécaire (CYC-0087) : famille de 4-cycles de G_{k,r}
# couvrant chaque arête exactement deux fois, et parité d'orientation.
import sys, itertools
def graph(k, r):
    n = 2*k+1
    V = [(v, i) for i in range(r+1) for v in range(n)] + ['z']
    E = set()
    def add(a, b): E.add(frozenset((a, b)))
    for v in range(n):
        w = (v+1) % n
        add((v, 0), (w, 0))
        for i in range(r):
            add((v, i), (w, i+1)); add((w, i), (v, i+1))
        add('z', (v, r))
    return V, E
def faces(k, r):
    n = 2*k+1; F = []
    for m in range(n):  # bas : (v_m,0)->(v_{m+1},1)->(v_{m+2},0)->(v_{m+1},0)
        F.append([(m, 0), ((m+1) % n, 1), ((m+2) % n, 0), ((m+1) % n, 0)])
    for i in range(r-1):  # niveaux
        for m in range(n):
            F.append([(m, i+1), ((m+1) % n, i), ((m+2) % n, i+1), ((m+1) % n, i+2)])
    for m in range(n):  # sommet z
        F.append([(m, r-1), ((m+1) % n, r), 'z', ((m-1) % n, r)])
    return F
def check(k, r):
    V, E = graph(k, r); F = faces(k, r)
    cnt = {}; dirs = {}
    for f in F:
        assert len(set(f)) == 4
        for a, b in zip(f, f[1:]+f[:1]):
            e = frozenset((a, b)); assert e in E, (a, b)
            cnt[e] = cnt.get(e, 0)+1; dirs.setdefault(e, []).append((a, b))
    assert set(cnt) == E and all(c == 2 for c in cnt.values())
    opp = sum(1 for e, d in dirs.items() if d[0] != d[1])
    # odd girth by BFS on parity double cover
    import collections
    adj = collections.defaultdict(list)
    for e in E:
        a, b = tuple(e); adj[a].append(b); adj[b].append(a)
    best = None
    for s in V:
        dist = {(s, 0): 0}; q = collections.deque([(s, 0)])
        while q:
            x, p = q.popleft()
            for y in adj[x]:
                if (y, 1-p) not in dist:
                    dist[(y, 1-p)] = dist[(x, p)]+1; q.append((y, 1-p))
        if (s, 1) in dist:
            best = dist[(s, 1)] if best is None else min(best, dist[(s, 1)])
    return len(V), len(E), len(F), opp, best
for k in range(1, 7):
    for r in range(1, 7):
        nv, ne, nf, opp, og = check(k, r)
        print(k, r, 'V', nv, 'E', ne, 'faces', nf, 'paires opposées', opp, 'impair' if opp % 2 else 'PAIR', 'maille impaire', og, 'formule', min(2*k+1, 2*r+3))
