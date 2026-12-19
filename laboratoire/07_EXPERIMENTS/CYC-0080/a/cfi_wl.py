"""CYC-0080, explorateur A.  Codages A, B, C des systemes de parites P(G, c),
raffinement de Weisfeiler-Leman (1-WL = raffinement de couleurs, k-WL folklore
sur les k-uplets pour k = 2, 3 ; convention du cycle : k-WL <-> C^{k+1}),
largeur arborescente exacte (programmation dynamique sur les parties).
Bibliotheque standard seulement.  Usage : python3 -B cfi_wl.py [groupe]
"""
import sys, itertools, time
from collections import Counter

# ---------------------------------------------------------------- graphes
def ring(m):
    return m, [(i, (i + 1) % m) for i in range(m)]

def grid(L, M=None, torus=False):
    M = M or L
    idx = lambda i, j: i * M + j
    E = []
    for i in range(L):
        for j in range(M):
            if j + 1 < M or (torus and M > 2): E.append((idx(i, j), idx(i, (j + 1) % M)))
            if i + 1 < L or (torus and L > 2): E.append((idx(i, j), idx((i + 1) % L, j)))
    return L * M, E

def complete(n):
    return n, list(itertools.combinations(range(n), 2))

def k33():
    return 6, [(i, j) for i in range(3) for j in range(3, 6)]

def path(n):
    return n, [(i, i + 1) for i in range(n - 1)]

def tree7():   # arbre a 7 sommets, degres 1, 2, 3
    return 7, [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (3, 6)]

def disjoint(g1, g2):
    n1, E1 = g1; n2, E2 = g2
    return n1 + n2, E1 + [(a + n1, b + n1) for a, b in E2]

def incident(n, E):
    inc = [[] for _ in range(n)]
    for j, (a, b) in enumerate(E):
        inc[a].append(j); inc[b].append(j)
    return inc

# ---------------------------------------------------------------- structures
# Une structure = (n, unaire[list], rel[dict (x,y)->type]) ; type 0 = rien.
class Struct:
    def __init__(self, n):
        self.n = n; self.un = [0] * n; self.rel = {}
    def add(self, x, y, t):
        self.rel[(x, y)] = t

def code_B(G, c, pair=True, sorts=True, circle=None):
    """Codage B : 2 elements-valeurs par arete (2j -> valeur 0, 2j+1 -> valeur 1,
    sans etiquette), un element par affectation locale admise S (aretes a 1).
    incidence type 1 ; paire type 2 (option) ; sortes en couleur unaire (option).
    circle='blocs'  : cercle sur les inconnues, toutes paires de valeurs reliees
    circle='valeurs': cercle sur les valeurs (e_j,i)->(e_j+1,i), etiquetage relatif."""
    n, E = G; inc = incident(n, E)
    m = len(E); locs = []
    for v in range(n):
        for r in range(len(inc[v]) + 1):
            for S in itertools.combinations(inc[v], r):
                if r % 2 == c[v]: locs.append((v, frozenset(S)))
    st = Struct(2 * m + len(locs)); st.locs = locs; st.m = m; st.G = G; st.inc = inc
    for i, (v, S) in enumerate(locs):
        x = 2 * m + i
        if sorts: st.un[x] = 1
        for j in inc[v]:
            y = 2 * j + (1 if j in S else 0)
            st.add(x, y, 1); st.add(y, x, 1)
    if pair:
        for j in range(m):
            st.add(2 * j, 2 * j + 1, 2); st.add(2 * j + 1, 2 * j, 2)
    if circle:
        for j in range(m):
            j2 = (j + 1) % m
            for a in (0, 1):
                for b in (0, 1):
                    if circle == 'valeurs' and a != b: continue
                    x, y = 2 * j + a, 2 * j2 + b
                    st.add(x, y, 3); st.add(y, x, 4)
    return st

def code_A(G, c):
    n, E = G; m = len(E)
    st = Struct(m + n)
    for v in range(n): st.un[m + v] = 1 + c[v]          # couleur = second membre
    for j, (a, b) in enumerate(E):
        for v in (a, b): st.add(j, m + v, 1); st.add(m + v, j, 1)
    return st

def code_C(G, c):
    """Clauses : pour chaque sommet, une clause par affectation interdite des
    aretes incidentes (largeur = degre <= 3) ; incidence signee : type 1 si le
    litteral est positif, type 2 s'il est negatif."""
    n, E = G; m = len(E); inc = incident(n, E)
    assert max(len(x) for x in inc) <= 3
    clauses = []
    for v in range(n):
        for a in itertools.product((0, 1), repeat=len(inc[v])):
            if sum(a) % 2 != c[v]:                         # affectation interdite
                clauses.append([(j, 2 if a[i] else 1) for i, j in enumerate(inc[v])])
    st = Struct(m + len(clauses))
    for i, cl in enumerate(clauses):
        st.un[m + i] = 1
        for j, s in cl: st.add(m + i, j, s); st.add(j, m + i, s)
    return st

# ---------------------------------------------------------------- solutions (B)
def solutions_B(st):
    """Enumere les choix d'un element-valeur par paire ; compte ceux pour lesquels
    chaque sommet a une affectation locale dont tous les voisins sont choisis."""
    m = st.m; n, E = st.G
    blocks = [[] for _ in range(n)]
    nb = {}
    for i, (v, S) in enumerate(st.locs):
        x = 2 * m + i; blocks[v].append(x)
        nb[x] = [y for y in range(2 * m) if st.rel.get((x, y)) == 1]
    cnt = 0
    for choice in itertools.product((0, 1), repeat=m):
        chosen = {2 * j + choice[j] for j in range(m)}
        if all(any(all(y in chosen for y in nb[x]) for x in blocks[v])
               for v in range(n) if st.inc[v]):
            cnt += 1
    return cnt

def is_iso_map(s1, s2, f):
    if sorted(f) != list(range(s1.n)): return False
    if any(s1.un[x] != s2.un[f[x]] for x in range(s1.n)): return False
    if len(s1.rel) != len(s2.rel): return False
    return all(s2.rel.get((f[x], f[y])) == t for (x, y), t in s1.rel.items())

def path_flip_map(G, c, pathE):
    """Isomorphisme B(G,c) -> B(G,c') echangeant les valeurs sur les aretes du
    chemin, et S -> S symdiff (aretes du chemin en v) ; c' = c + extremites."""
    n, E = G; inc = incident(n, E)
    P = set(pathE)
    deg = Counter()
    for j in P:
        for v in E[j]: deg[v] += 1
    c2 = [(c[v] + deg[v]) % 2 for v in range(n)]
    s1 = code_B(G, c); s2 = code_B(G, c2)
    pos2 = {l: i for i, l in enumerate(s2.locs)}
    m = len(E); f = [None] * s1.n
    for j in range(m):
        for a in (0, 1):
            f[2 * j + a] = 2 * j + (1 - a if j in P else a)
    for i, (v, S) in enumerate(s1.locs):
        f[2 * m + i] = 2 * m + pos2[(v, S ^ (P & set(inc[v])))]
    return s1, s2, f, c2

# ---------------------------------------------------------------- WL
def _canon(tables):
    """tables : liste de listes de signatures ; renumerotation commune."""
    d = {}
    out = [[d.setdefault(s, len(d)) for s in t] for t in tables]
    return out, len(d)

def wl(structs, k, maxrounds=100, verbose=False):
    """Renvoie ('separe', tour) ou ('confond', tours) pour deux structures."""
    n = [s.n for s in structs]
    # couleurs initiales : type atomique des k-uplets
    tabs = []
    for s in structs:
        N = s.n; t = []
        for tup in itertools.product(range(N), repeat=k):
            t.append((tuple(s.un[x] for x in tup),
                      tuple((tup[i] == tup[j], s.rel.get((tup[i], tup[j]), 0))
                            for i in range(k) for j in range(k) if i != j)))
        tabs.append(t)
    cols, nc = _canon(tabs)
    for r in range(maxrounds + 1):
        if Counter(cols[0]) != Counter(cols[1]):
            return ('separe', r)
        if verbose: print('   tour', r, 'classes', nc, flush=True)
        new = []
        for s, col in zip(structs, cols):
            N = s.n
            H = (lambda x: x) if N ** (k + 1) <= 3_000_000 else hash   # exact si petit
            if k == 1:
                adj = [[] for _ in range(N)]
                for (x, y), t in s.rel.items(): adj[x].append((t, y))
                sig = [(col[x], tuple(sorted((t, col[y]) for t, y in adj[x]))) for x in range(N)]
            elif k == 2:
                sig = [(col[a * N + b], H(tuple(sorted(zip(col[b::N], col[a * N:(a + 1) * N])))))
                       for a in range(N) for b in range(N)]
            else:
                N2 = N * N; sig = []
                for a in range(N):
                    for b in range(N):
                        base = a * N2 + b * N; s3 = col[base:base + N]
                        for cc in range(N):
                            sig.append((col[base + cc], H(tuple(sorted(zip(
                                col[b * N + cc::N2], col[a * N2 + cc:(a + 1) * N2:N], s3))))))
            new.append(sig)
        cols2, nc2 = _canon(new)
        if nc2 == nc:
            return ('confond', r)
        cols, nc = cols2, nc2
    return ('indecis', maxrounds)

def first_level(s0, s1, kmax=3, nmax3=60):
    res = {}
    for k in range(1, kmax + 1):
        if k == 3 and s0.n > nmax3: res[k] = ('non calcule',); break
        t = time.time(); res[k] = wl([s0, s1], k) + (round(time.time() - t, 1),)
        if res[k][0] == 'separe': break
    return res

# ---------------------------------------------------------------- largeur arborescente
def treewidth(G):
    """Algorithme exact en O*(2^n) : TW(S) = min_v max(TW(S-v), |Q(S-v, v)|)."""
    n, E = G
    nbr = [0] * n
    for a, b in E: nbr[a] |= 1 << b; nbr[b] |= 1 << a
    def Q(S, v):
        seen = 1 << v; front = 1 << v; out = 0
        while front:
            x = (front & -front).bit_length() - 1; front &= front - 1
            nb = nbr[x] & ~seen; seen |= nb
            inside = nb & S; out |= nb & ~S
            front |= inside
        return bin(out).count('1')
    full = (1 << n) - 1
    TW = [0] * (1 << n); TW[0] = -1
    for S in range(1, 1 << n):
        best = n; T = S
        while T:
            v = (T & -T).bit_length() - 1; T &= T - 1
            S2 = S & ~(1 << v)
            val = max(TW[S2], Q(S2, v))
            if val < best: best = val
        TW[S] = best
    return TW[full]

# ---------------------------------------------------------------- campagnes
def charge(n, ones=()):
    c = [0] * n
    for v in ones: c[v] = 1
    return c

def main(group):
    out = print
    if group in ('tw', 'all'):
        out('== largeur arborescente exacte ==')
        for name, G in [('anneau 5', ring(5)), ('grille 2x2', grid(2)), ('grille 3x3', grid(3)),
                        ('grille 4x4', grid(4)), ('tore 3x3', grid(3, torus=True)),
                        ('tore 4x4', grid(4, torus=True)), ('K4', complete(4)), ('K33', k33()),
                        ('arbre 7', tree7())]:
            t = time.time(); out(f'  {name:12s} tw = {treewidth(G)}  ({time.time()-t:.1f} s)', flush=True)
        n, E = grid(3); Gs = (n + len(E), [(a, n + j) for j, (a, b) in enumerate(E)] + [(b, n + j) for j, (a, b) in enumerate(E)])
        out(f'  subdivision de la grille 3x3 : tw = {treewidth(Gs)}')
    if group in ('sol', 'all'):
        out('== solutions par enumeration dans B, isomorphismes par chemins ==')
        for name, G in [('anneau 4', ring(4)), ('grille 3x3', grid(3)), ('K4', complete(4)), ('arbre 7', tree7())]:
            n, E = G
            s0 = code_B(G, charge(n)); s1 = code_B(G, charge(n, [0]))
            out(f'  {name:10s} |B|={s0.n}  sol(c=0)={solutions_B(s0)}  sol(c=1_v)={solutions_B(s1)}'
                f'  attendu 2^(|E|-|V|+1)={2**(len(E)-n+1)}')
        n, E = grid(3)
        pathE = [E.index((0, 1)), E.index((1, 2)), E.index((2, 5))]   # chemin 0-1-2-5
        s0, s2, f, c2 = path_flip_map(grid(3), charge(n), pathE)
        out(f'  grille 3x3 : B(c=0) -> B(c=1_0+1_5) par echange sur le chemin 0-1-2-5 :'
            f' isomorphisme = {is_iso_map(s0, s2, f)} ; charges image {c2}')
        G2 = disjoint(ring(3), ring(3))
        out(f'  deux triangles disjoints, charges 1 sur un sommet de chaque :'
            f' sol = {solutions_B(code_B(G2, charge(6, [0, 3])))}')
    if group in ('wl', 'all'):
        out('== premier niveau separant, codage B (paires et sortes incluses) ==')
        cases = [('chemin 3', path(3)), ('arbre 7', tree7()), ('anneau 3', ring(3)), ('anneau 4 = grille 2x2', grid(2)),
                 ('anneau 6', ring(6)), ('K4 (cubique)', complete(4)), ('K33 (cubique)', k33()),
                 ('grille 3x3', grid(3))]
        for name, G in cases:
            n, E = G
            out(f'  {name:22s} |B|={code_B(G, charge(n)).n:3d} ->',
                first_level(code_B(G, charge(n)), code_B(G, charge(n, [0]))), flush=True)
    if group in ('variantes', 'all'):
        out('== variantes de B (sans paires/sortes : graphe CFI de la subdivision) ==')
        for name, G in [('arbre 7', tree7()), ('anneau 4', ring(4)), ('K4', complete(4))]:
            n, E = G
            out(f'  {name:10s} nu ->', first_level(code_B(G, charge(n), pair=False, sorts=False),
                                                code_B(G, charge(n, [0]), pair=False, sorts=False)), flush=True)
        out('== grands cas : 2-WL seulement ==')
        for name, G in [('grille 4x4', grid(4)), ('tore 3x3', grid(3, torus=True))]:
            n, E = G
            s0, s1 = code_B(G, charge(n)), code_B(G, charge(n, [0]))
            t = time.time(); out(f'  {name:10s} |B|={s0.n} 1-WL', wl([s0, s1], 1), '2-WL', wl([s0, s1], 2),
                                 f'({time.time()-t:.0f} s)', flush=True)
        out('== non connexe : deux triangles ==')
        G2 = disjoint(ring(3), ring(3))
        a, b, c = code_B(G2, charge(6)), code_B(G2, charge(6, [0])), code_B(G2, charge(6, [0, 3]))
        out('  c=0 contre 1_u        ', first_level(a, b))
        out('  c=0 contre 1_u + 1_w  ', first_level(a, c), '(1_u+1_w : charge paire, sans solution)')
        out('  1_u contre 1_u + 1_w  ', first_level(b, c))
    if group in ('AC', 'all'):
        out('== codages A et C ==')
        for name, G in [('anneau 4', ring(4)), ('K4', complete(4)), ('K33', k33()), ('grille 2x3', grid(2, 3)),
                        ('arbre 7', tree7())]:
            n, E = G
            out(f'  {name:10s} A ->', first_level(code_A(G, charge(n)), code_A(G, charge(n, [0])), kmax=1),
                ' C ->', first_level(code_C(G, charge(n)), code_C(G, charge(n, [0])), kmax=1))
    if group in ('cercle', 'all'):
        out('== R5 : cercle ajoute au codage B ==')
        for name, G, k in [('anneau 6', ring(6), 1), ('K4', complete(4), 2), ('grille 3x3', grid(3), 2)]:
            n, E = G
            for mode in ('blocs', 'valeurs'):
                s0 = code_B(G, charge(n), circle=mode); s1 = code_B(G, charge(n, [0]), circle=mode)
                out(f'  {name:10s} cercle sur {mode:8s} : {k}-WL ->', wl([s0, s1], k),
                    '; premier niveau ->', first_level(s0, s1, kmax=k + 1), flush=True)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'all')
