"""CYC-0080, explorateur C. Codages A, B, C des systemes de parites et k-WL (convention : k-WL = C^{k+1}).

1-WL : raffinement des couleurs d'elements.
2-WL : WL "folklore" sur les couples (equivaut a C^3).
3-WL : WL "folklore" sur les triplets (equivaut a C^4).
Bibliotheque standard seulement. Lancer : python3 -B wl.py [cas...]
"""
import itertools, sys, time
from collections import Counter

# ---------- graphes ----------
def ring(m):
    return list(range(m)), [(i, (i + 1) % m) for i in range(m)]

def grid(L):
    V = [(i, j) for i in range(L) for j in range(L)]
    E = [((i, j), (i, j + 1)) for i in range(L) for j in range(L - 1)] + \
        [((i, j), (i + 1, j)) for i in range(L - 1) for j in range(L)]
    return V, E

def torus(L):
    V = [(i, j) for i in range(L) for j in range(L)]
    E = set()
    for i in range(L):
        for j in range(L):
            for (a, b) in (((i, j), (i, (j + 1) % L)), ((i, j), ((i + 1) % L, j))):
                E.add(tuple(sorted((a, b))))
    return V, sorted(E)

def k4():
    return list(range(4)), list(itertools.combinations(range(4), 2))

def k33():
    return list(range(6)), [(a, b) for a in range(3) for b in range(3, 6)]

def cube():
    V = list(range(8))
    return V, [(a, a ^ (1 << i)) for a in V for i in range(3) if a < a ^ (1 << i)]

def petersen():
    V = list(range(10))
    E = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + \
        [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return V, E

def path(n):
    return list(range(n)), [(i, i + 1) for i in range(n - 1)]

def star(d):
    return list(range(d + 1)), [(0, i) for i in range(1, d + 1)]

def tree7():  # arbre irregulier
    return list(range(7)), [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (5, 6)]

def incident(V, E):
    inc = {v: [] for v in V}
    for i, (a, b) in enumerate(E):
        inc[a].append(i); inc[b].append(i)
    return inc

# ---------- structures : (n, couleurs unaires, matrice d'etiquettes binaires symetriques) ----------
INC, PAIR, SAMEV, NEXT, POS, NEG = 1, 2, 3, 4, 5, 6

def mk(n):
    return [0] * n, [[0] * n for _ in range(n)]

def setrel(M, a, b, lab):
    M[a][b] = lab; M[b][a] = lab

def code_B(V, E, c, aux=True, cycle=None):
    """Codage B. Elements-valeurs 2i, 2i+1 pour l'arete i (sans dire lequel vaut 0).
    Pour chaque sommet v, un element par affectation locale de parite c(v), relie (INC)
    aux elements-valeurs qu'elle emploie. aux=True ajoute PAIR (deux valeurs d'une meme
    inconnue) et SAMEV (deux affectations d'un meme sommet).
    cycle='inconnues' : cercle sur les inconnues (toute valeur de e_i reliee a toute valeur de e_{i+1}).
    cycle='valeurs'   : cercle qui enfile les valeurs (valeur b de e_i reliee a valeur b de e_{i+1})."""
    inc = incident(V, E)
    locs = []
    for v in V:
        for a in itertools.product((0, 1), repeat=len(inc[v])):
            if sum(a) % 2 == c.get(v, 0):
                locs.append((v, a))
    n = 2 * len(E) + len(locs)
    col, M = mk(n)
    for k, (v, a) in enumerate(locs):
        x = 2 * len(E) + k
        col[x] = 1
        for e, b in zip(inc[v], a):
            setrel(M, x, 2 * e + b, INC)
    if aux:
        for e in range(len(E)):
            setrel(M, 2 * e, 2 * e + 1, PAIR)
        for k, (v, a) in enumerate(locs):
            for k2, (v2, a2) in enumerate(locs):
                if k < k2 and v == v2:
                    setrel(M, 2 * len(E) + k, 2 * len(E) + k2, SAMEV)
    m = len(E)
    if cycle == 'inconnues':
        for i in range(m):
            j = (i + 1) % m
            for b in (0, 1):
                for b2 in (0, 1):
                    setrel(M, 2 * i + b, 2 * j + b2, NEXT)
    elif cycle == 'valeurs':
        for i in range(m):
            j = (i + 1) % m
            for b in (0, 1):
                setrel(M, 2 * i + b, 2 * j + b, NEXT)
    return n, col, M

def code_A(V, E, c):
    n = len(E) + len(V)
    col, M = mk(n)
    for k, v in enumerate(V):
        col[len(E) + k] = 1 + c.get(v, 0)
    idx = {v: len(E) + k for k, v in enumerate(V)}
    for i, (a, b) in enumerate(E):
        setrel(M, i, idx[a], INC); setrel(M, i, idx[b], INC)
    return n, col, M

def code_C(V, E, c):
    """Clauses : pour chaque sommet, une clause par affectation interdite (parite != c(v)).
    Le litteral de x_e est positif si l'affectation interdite met x_e a 0."""
    inc = incident(V, E)
    assert max(len(inc[v]) for v in V) <= 3
    clauses = []
    for v in V:
        for a in itertools.product((0, 1), repeat=len(inc[v])):
            if sum(a) % 2 != c.get(v, 0):
                clauses.append([(e, NEG if b else POS) for e, b in zip(inc[v], a)])
    n = len(E) + len(clauses)
    col, M = mk(n)
    for k, cl in enumerate(clauses):
        col[len(E) + k] = 1
        for e, s in cl:
            setrel(M, e, len(E) + k, s)
    return n, col, M

# ---------- fait elementaire par enumeration ----------
def solvable(V, E, c):
    inc = incident(V, E)
    for x in itertools.product((0, 1), repeat=len(E)):
        if all(sum(x[e] for e in inc[v]) % 2 == c.get(v, 0) for v in V):
            return True
    return False

def solvable_B(S):
    """Solution du codage B lue sur la structure seule : un element-valeur par paire PAIR
    et, pour chaque classe SAMEV, un element local dont tous les voisins INC sont choisis."""
    n, col, M = S
    vals = [x for x in range(n) if col[x] == 0]
    pairs = sorted({tuple(sorted((x, y))) for x in vals for y in vals if M[x][y] == PAIR})
    locs = [x for x in range(n) if col[x] == 1]
    groups = []
    seen = set()
    for x in locs:
        if x in seen: continue
        g = [x] + [y for y in locs if M[x][y] == SAMEV]
        seen.update(g); groups.append(g)
    for ch in itertools.product((0, 1), repeat=len(pairs)):
        chosen = {p[b] for p, b in zip(pairs, ch)}
        if all(any(all(y in chosen for y in range(n) if M[x][y] == INC) for x in g) for g in groups):
            return True
    return False

# ---------- WL ----------
def wl1(structs, maxr=200):
    cols = [list(S[1]) for S in structs]
    for r in range(maxr + 1):
        hs = [Counter(c) for c in cols]
        if any(h != hs[0] for h in hs): return ('separe', r)
        D = {}
        new = []
        for (n, _, M), c in zip(structs, cols):
            nc = []
            for x in range(n):
                sig = (c[x], tuple(sorted((M[x][y], c[y]) for y in range(n) if M[x][y])))
                nc.append(D.setdefault(sig, len(D)))
            new.append(nc)
        if len(D) == len(set(itertools.chain.from_iterable(cols))):
            return ('confond', r)
        cols = new
    return ('?', maxr)

def wl2(structs, maxr=200):
    D = {}
    cols = []
    for n, col, M in structs:
        cols.append([[D.setdefault((col[a], col[b], a == b, M[a][b]), len(D)) for b in range(n)] for a in range(n)])
    ncol = len(D)
    for r in range(maxr + 1):
        hs = [Counter(itertools.chain.from_iterable(c)) for c in cols]
        if any(h != hs[0] for h in hs): return ('separe', r)
        D = {}
        new = []
        for (n, _, _), C in zip(structs, cols):
            CT = [list(x) for x in zip(*C)]  # CT[b][w] = C[w][b]
            nc = []
            for a in range(n):
                Ca = C[a]; row = []
                for b in range(n):
                    sig = (Ca[b], tuple(sorted(zip(Ca, CT[b]))))
                    row.append(D.setdefault(sig, len(D)))
                nc.append(row)
            new.append(nc)
        if len(D) == ncol: return ('confond', r)
        ncol = len(D); cols = new
    return ('?', maxr)

def wl3(structs, maxr=200):
    D = {}
    cols = []
    for n, col, M in structs:
        C = [0] * (n ** 3)
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    C[(a * n + b) * n + c] = D.setdefault(
                        (col[a], col[b], col[c], a == b, a == c, b == c, M[a][b], M[a][c], M[b][c]), len(D))
        cols.append(C)
    ncol = len(D)
    for r in range(maxr + 1):
        hs = [Counter(c) for c in cols]
        if any(h != hs[0] for h in hs): return ('separe', r)
        D = {}
        new = []
        for (n, _, _), C in zip(structs, cols):
            nn = n * n
            NC = [0] * (n ** 3)
            for a in range(n):
                for b in range(n):
                    for c in range(n):
                        i = (a * n + b) * n + c
                        sig = (C[i], tuple(sorted(zip(C[b * n + c::nn],
                                                      C[a * nn + c: a * nn + nn: n],
                                                      C[a * nn + b * n: a * nn + b * n + n]))))
                        NC[i] = D.setdefault(sig, len(D))
            new.append(NC)
        if len(D) == ncol: return ('confond', r)
        ncol = len(D); cols = new
    return ('?', maxr)

# ---------- largeur arborescente exacte (programmation dynamique sur les sous-ensembles) ----------
def treewidth(V, E):
    idx = {v: i for i, v in enumerate(V)}
    n = len(V)
    adj = [0] * n
    for a, b in E:
        adj[idx[a]] |= 1 << idx[b]; adj[idx[b]] |= 1 << idx[a]
    def q(S, v):  # sommets hors S + {v} atteignables depuis v par des chemins dans S
        seen = 1 << v; stack = [v]; out = 0
        while stack:
            u = stack.pop()
            nb = adj[u] & ~seen
            seen |= nb
            out |= nb & ~S
            inner = nb & S
            while inner:
                low = inner & -inner; stack.append(low.bit_length() - 1); inner ^= low
        return bin(out & ~(1 << v)).count('1')
    INF = 10 ** 9
    TW = {0: -1}
    for size in range(1, n + 1):
        NT = {}
        for comb in itertools.combinations(range(n), size):
            S = 0
            for v in comb: S |= 1 << v
            best = INF
            for v in comb:
                Sv = S & ~(1 << v)
                t = max(TW[Sv], q(Sv, v))
                if t < best: best = t
            NT[S] = best
        TW = NT
    return TW[(1 << n) - 1]
