"""CYC-0080, explorateur B : codages A, B, C des systemes de parites, k-WL (k = 1, 2, 3),
enumeration des solutions, isomorphismes. Bibliotheque standard seulement.

Convention : k-WL est le WL "folklore" de dimension k (couleurs sur les k-uplets),
equivalent a la logique a comptage a k + 1 variables. Pour k = 1 on prend le raffinement
de couleurs (multiset sur w de (type atomique de (v, w), couleur de w)).
"""
from itertools import product, combinations
from collections import Counter


# ---------------------------------------------------------------- graphes
def path(n):
    return list(range(n)), [(i, i + 1) for i in range(n - 1)]


def cycle(m):
    return list(range(m)), [(i, (i + 1) % m) for i in range(m)]


def grid(L):
    V = [(i, j) for i in range(L) for j in range(L)]
    E = [((i, j), (i, j + 1)) for i in range(L) for j in range(L - 1)]
    E += [((i, j), (i + 1, j)) for i in range(L - 1) for j in range(L)]
    return V, E


def torus(L):
    V = [(i, j) for i in range(L) for j in range(L)]
    E = set()
    for i in range(L):
        for j in range(L):
            for (a, b) in (((i, j), (i, (j + 1) % L)), ((i, j), ((i + 1) % L, j))):
                E.add(tuple(sorted((a, b))))
    return V, sorted(E)


def complete(n):
    return list(range(n)), list(combinations(range(n), 2))


def k33():
    return list(range(6)), [(a, b) for a in range(3) for b in range(3, 6)]


def petersen():
    E = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
    E += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return list(range(10)), E


def inc_edges(V, E):
    d = {v: [] for v in V}
    for idx, (a, b) in enumerate(E):
        d[a].append(idx)
        d[b].append(idx)
    return d


# ---------------------------------------------------------------- structures
class Struct:
    def __init__(self):
        self.lab = []          # etiquettes internes (jamais lues par WL)
        self.unary = []        # couleur unaire visible
        self.rel = {}          # nom -> ensemble de couples (i, j)

    def add(self, lab, u):
        self.lab.append(lab)
        self.unary.append(u)
        return len(self.lab) - 1

    def r(self, name, i, j, sym=False):
        self.rel.setdefault(name, set()).add((i, j))
        if sym:
            self.rel[name].add((j, i))

    @property
    def n(self):
        return len(self.lab)


def code_B(V, E, c, colored=False, cyc=None):
    """Codage B. Elements : (e, a) pour a dans {0,1} (unaire 'V'),
    (v, f) pour f affectation locale de parite c(v) (unaire 'L').
    Relations : PAIR (symetrique) entre les deux valeurs d'une arete,
    INC (symetrique) entre (v, f) et (e, f(e)). Aucune etiquette ne dit quelle valeur est 0.
    colored : ajoute le nom du sommet ou de l'arete a la couleur unaire.
    cyc : None, 'inc' (element par inconnue + successeur cyclique),
          'pairs' (successeur entre paires de valeurs), 'all' (cercle par tous les elements)."""
    S = Struct()
    IE = inc_edges(V, E)
    val = {}
    for e in range(len(E)):
        for a in (0, 1):
            val[e, a] = S.add(('val', e, a), 'V' + (str(e) if colored else ''))
        S.r('PAIR', val[e, 0], val[e, 1], sym=True)
    for v in V:
        es = IE[v]
        for f in product((0, 1), repeat=len(es)):
            if sum(f) % 2 != c[v]:
                continue
            x = S.add(('loc', v, f), 'L' + (str(v) if colored else ''))
            for e, a in zip(es, f):
                S.r('INC', x, val[e, a], sym=True)
    m = len(E)
    if cyc == 'inc':
        u = [S.add(('inc', e), 'U') for e in range(m)]
        for e in range(m):
            S.r('VALOF', u[e], val[e, 0])
            S.r('VALOF', u[e], val[e, 1])
            S.r('SUCC', u[e], u[(e + 1) % m])
    elif cyc == 'pairs':
        for e in range(m):
            for a in (0, 1):
                for b in (0, 1):
                    S.r('SUCC', val[e, a], val[(e + 1) % m, b])
    elif cyc == 'all':
        N = S.n
        for i in range(N):
            S.r('SUCC', i, (i + 1) % N)
    return S


def code_A(V, E, c):
    S = Struct()
    x = [S.add(('x', e), 'X') for e in range(len(E))]
    for v in V:
        q = S.add(('q', v), 'Q%d' % c[v])
        for e in inc_edges(V, E)[v]:
            S.r('INC', q, x[e], sym=True)
    return S


def code_C(V, E, c):
    """Clauses : pour chaque sommet v et chaque affectation locale a de parite != c(v),
    la clause qui l'exclut : litteral positif x_e si a_e = 0, negatif si a_e = 1."""
    IE = inc_edges(V, E)
    assert max(len(IE[v]) for v in V) <= 3
    S = Struct()
    x = [S.add(('x', e), 'X') for e in range(len(E))]
    for v in V:
        es = IE[v]
        for a in product((0, 1), repeat=len(es)):
            if sum(a) % 2 == c[v]:
                continue
            k = S.add(('cl', v, a), 'K')
            for e, ae in zip(es, a):
                S.r('NEG' if ae else 'POS', k, x[e])
    return S


# ---------------------------------------------------------------- k-WL conjoint
def atp(S, t, rels):
    k = len(t)
    out = [S.unary[i] for i in t]
    for i in range(k):
        for j in range(k):
            out.append(t[i] == t[j])
            for R in rels:
                out.append((t[i], t[j]) in S.rel.get(R, ()))
    return tuple(out)


def wl(S1, S2, k, maxrounds=50):
    """Raffinement conjoint. Rend (verdict, tour) : 'separe' au tour r, ou 'confond'."""
    rels = sorted(set(S1.rel) | set(S2.rel))
    Ss = [S1, S2]
    if S1.n != S2.n:
        return ('separe', 0)
    n = S1.n
    tuples = list(product(range(n), repeat=k))
    pal = {}
    cols = []
    for S in Ss:
        cols.append([pal.setdefault(atp(S, t, rels), len(pal)) for t in tuples])
    if Counter(cols[0]) != Counter(cols[1]):
        return ('separe', 0)
    ncls = len(set(cols[0]) | set(cols[1]))
    pw = [n ** (k - 1 - i) for i in range(k)]
    if k == 1:
        atps = [[[pal.setdefault(atp(S, (v, w), rels), len(pal)) for w in range(n)] for v in range(n)]
                for S in Ss]
    for r in range(1, maxrounds + 1):
        pal2 = {}
        new = []
        for si, S in enumerate(Ss):
            col = cols[si]
            nc = []
            for ti, t in enumerate(tuples):
                if k == 1:
                    A = atps[si][ti]
                    sig = sorted(zip(A, col))
                else:
                    bases = [ti - t[i] * pw[i] for i in range(k)]
                    if k == 2:
                        b0, b1 = bases
                        p0, p1 = pw
                        sig = sorted((col[b0 + w * p0], col[b1 + w * p1]) for w in range(n))
                    else:
                        b0, b1, b2 = bases
                        p0, p1, p2 = pw
                        sig = sorted((col[b0 + w * p0], col[b1 + w * p1], col[b2 + w * p2])
                                     for w in range(n))
                nc.append(pal2.setdefault((col[ti], tuple(sig)), len(pal2)))
            new.append(nc)
        cols = new
        if Counter(cols[0]) != Counter(cols[1]):
            return ('separe', r)
        m = len(set(cols[0]) | set(cols[1]))
        if m == ncls:
            return ('confond', r)
        ncls = m
    return ('indecis', maxrounds)


# ---------------------------------------------------------------- enumeration (O2)
def solutions(V, E, c):
    IE = inc_edges(V, E)
    cnt = 0
    for x in product((0, 1), repeat=len(E)):
        if all(sum(x[e] for e in IE[v]) % 2 == c[v] for v in V):
            cnt += 1
    return cnt


def coherent_choices(S):
    """Choix coherents lus dans la structure seule (sans etiquettes) : un element par
    classe PAIR, et pour chaque classe de sommets (elements L touchant les memes paires)
    exactement un element L dont tous les voisins INC sont choisis."""
    n = S.n
    pair = {}
    for (i, j) in S.rel['PAIR']:
        pair.setdefault(min(i, j), max(i, j))
    pairs = sorted(pair.items())
    pid = {}
    for k, (a, b) in enumerate(pairs):
        pid[a] = pid[b] = k
    nb = {i: set() for i in range(n)}
    for (i, j) in S.rel['INC']:
        nb[i].add(j)
    locs = [i for i in range(n) if S.unary[i].startswith('L')]
    classes = {}
    for x in locs:
        classes.setdefault(frozenset(pid[y] for y in nb[x]), []).append(x)
    cnt = 0
    for ch in product((0, 1), repeat=len(pairs)):
        chosen = {pairs[k][ch[k]] for k in range(len(pairs))}
        if all(sum(1 for x in cl if nb[x] <= chosen) == 1 for cl in classes.values()):
            cnt += 1
    return cnt


# ---------------------------------------------------------------- isomorphisme (O3)
def refine(S, nb, col):
    while True:
        sig = [(col[v], tuple(sorted((R, col[w]) for (R, w) in nb[v]))) for v in range(S.n)]
        d = {}
        for s in sorted(set(sig)):
            d[s] = len(d)
        new = [d[s] for s in sig]
        if len(set(new)) == len(set(col)):
            return new
        col = new


def isomorphic(S1, S2):
    """Individualisation-raffinement exhaustif (petites structures seulement)."""
    if S1.n != S2.n:
        return False
    rels = sorted(set(S1.rel) | set(S2.rel))
    if any(len(S1.rel.get(R, ())) != len(S2.rel.get(R, ())) for R in rels):
        return False
    n = S1.n
    nbs = []
    for S in (S1, S2):
        nb = [[] for _ in range(n)]
        for R in rels:
            for (i, j) in S.rel.get(R, ()):
                nb[i].append((R + '>', j))
                nb[j].append((R + '<', i))
        nbs.append(nb)
    # joint refinement via disjoint union
    U = Struct()
    U.lab = S1.lab + S2.lab
    unb = nbs[0] + [[(R, j + n) for (R, j) in l] for l in nbs[1]]
    pal = {}
    col0 = [pal.setdefault(u, len(pal)) for u in S1.unary + S2.unary]
    U.unary = S1.unary + S2.unary

    def rec(col):
        col = refine(U, unb, col)
        a, b = Counter(col[:n]), Counter(col[n:])
        if a != b:
            return False
        if len(set(col[:n])) == n:
            f = {}
            pos = {c: j for j, c in enumerate(col[n:])}
            f = [pos[col[i]] for i in range(n)]
            for R in rels:
                if {(f[i], f[j]) for (i, j) in S1.rel.get(R, ())} != S2.rel.get(R, set()):
                    return False
            return True
        cnt = Counter(col[:n])
        c = min((k for k in cnt if cnt[k] > 1), key=lambda k: (cnt[k], k))
        x = next(i for i in range(n) if col[i] == c)
        M = max(col) + 1
        for y in range(n, 2 * n):
            if col[y] == c:
                nc = list(col)
                nc[x] = M
                nc[y] = M
                if rec(nc):
                    return True
        return False

    return rec(col0)


def flip_iso(V, E, c, F):
    """phi_F : (e,a) -> (e, a + [e in F]), (v,f) -> (v, f + 1_F). Verifie que c'est un
    isomorphisme de B(G,c) sur B(G, c + bord(F))."""
    IE = inc_edges(V, E)
    c2 = {v: (c[v] + sum(1 for e in IE[v] if e in F)) % 2 for v in V}
    S1, S2 = code_B(V, E, c), code_B(V, E, c2)
    idx2 = {l: i for i, l in enumerate(S2.lab)}
    f = []
    for l in S1.lab:
        if l[0] == 'val':
            f.append(idx2['val', l[1], (l[2] + (l[1] in F)) % 2])
        else:
            v, g = l[1], l[2]
            f.append(idx2['loc', v, tuple((a + (e in F)) % 2 for e, a in zip(IE[v], g))])
    ok = len(set(f)) == S1.n == S2.n and all(
        {(f[i], f[j]) for (i, j) in S1.rel[R]} == S2.rel[R] for R in S1.rel)
    return ok, c2
