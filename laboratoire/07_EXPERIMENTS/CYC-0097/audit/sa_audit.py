# Commande : python3 -I -B sa_audit.py   (module importé par audit97.py)
# Auditeur CYC-0097. Semi-anneaux finis par tables, objets de l'énoncé, jeux exacts.
# Écrit à partir de spec.md seulement ; aucun programme du cycle n'est importé.
from fractions import Fraction as Fr
from itertools import product, combinations

class SA:
    def __init__(s, nom, el, add, mul, zero, one):
        s.nom, s.el, s.zero, s.one = nom, list(el), zero, one
        s.A = {(x, y): add(x, y) for x in s.el for y in s.el}
        s.M = {(x, y): mul(x, y) for x in s.el for y in s.el}
    def add(s, x, y): return s.A[(x, y)]
    def mul(s, x, y): return s.M[(x, y)]
    def somme(s, xs):
        r = s.zero
        for x in xs: r = s.A[(r, x)]
        return r
    def prod(s, xs):
        r = s.one
        for x in xs: r = s.M[(r, x)]
        return r
    def le(s, x, y): return s.A[(x, y)] == y
    def axiomes(s, absorb=True, commut=True):
        E, err = s.el, []
        for x in E:
            if s.add(x, x) != x: err.append(('idem', x))
            if s.add(x, s.zero) != x: err.append(('zero+', x))
            if s.mul(x, s.one) != x or s.mul(s.one, x) != x: err.append(('un', x))
            if absorb and (s.mul(x, s.zero) != s.zero or s.mul(s.zero, x) != s.zero): err.append(('abs', x))
            for y in E:
                if s.add(x, y) != s.add(y, x): err.append(('+comm', x, y))
                if commut and s.mul(x, y) != s.mul(y, x): err.append(('*comm', x, y))
                for w in E:
                    if s.add(s.add(x, y), w) != s.add(x, s.add(y, w)): err.append(('+ass',))
                    if s.mul(s.mul(x, y), w) != s.mul(x, s.mul(y, w)): err.append(('*ass',))
                    if s.mul(x, s.add(y, w)) != s.add(s.mul(x, y), s.mul(x, w)): err.append(('dg',))
                    if s.mul(s.add(y, w), x) != s.add(s.mul(y, x), s.mul(w, x)): err.append(('dd',))
        if s.zero == s.one: err.append(('0=1',))
        return err

def B():   return SA('B', [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)
def C3():  return SA('C3', [0, 1, 2], max, min, 0, 2)          # 0 < m < 1 codés 0 < 1 < 2
def B2():  return SA('B2', range(4), lambda x, y: x | y, lambda x, y: x & y, 0, 3)
def Bk(k): return SA('B%d' % k, range(2 ** k), lambda x, y: x | y, lambda x, y: x & y, 0, 2 ** k - 1)
def Lam():  # a + b eps codé 2a + b ; (a,b)(c,d) = (ac, ad or bc)
    def mul(x, y):
        a, b, c, d = x >> 1, x & 1, y >> 1, y & 1
        return ((a & c) << 1) | ((a & d) | (b & c))
    return SA('Lambda', range(4), lambda x, y: x | y, mul, 0, 2)
def Pi3():  # plats de F3 : 'v' (vide), 0, 1, 2, 'F'
    el = ['v', 0, 1, 2, 'F']
    def add(x, y):
        pts = set()
        for t in (x, y):
            if t == 'F': pts |= {0, 1, 2}
            elif t != 'v': pts.add(t)
        return 'v' if not pts else (pts.pop() if len(pts) == 1 else 'F')
    def mul(x, y):
        if 'v' in (x, y): return 'v'
        if 'F' in (x, y): return 'F'
        return (x + y) % 3
    return SA('Pi3', el, add, mul, 'v', 0)
def PZ(m):  # parties de Z_m en masques de bits
    def mul(x, y):
        r = 0
        for i in range(m):
            if x >> i & 1:
                for j in range(m):
                    if y >> j & 1: r |= 1 << ((i + j) % m)
        return r
    return SA('P(Z%d)' % m, range(2 ** m), lambda x, y: x | y, mul, 0, 1)

# --- objets de l'énoncé ---
def indices(n): return list(product((0, 1), repeat=n))
def uvals(S, n, z):  # z = ((Z10, Z11), ..., (Zn0, Zn1))
    return {a: S.prod([z[i][a[i]] for i in range(n)]) for a in indices(n)}
def Hval(S, n, u):
    V = indices(n)
    return S.somme([S.mul(u[a], u[b]) for a in V for b in V if a != b])
def Dset(S, n, z):
    u = uvals(S, n, z); H = Hval(S, n, u)
    return frozenset(a for a in indices(n) if S.add(H, S.mul(u[a], u[a])) != H), u, H
def points(S, n):
    for t in product(S.el, repeat=2 * n):
        yield tuple((t[2 * i], t[2 * i + 1]) for i in range(n))

# --- invariants nu et beta ---
def admissible(S, fam):
    cr = S.somme([S.mul(x, y) for i, x in enumerate(fam) for j, y in enumerate(fam) if i != j])
    return all(not S.le(S.mul(x, x), cr) for x in fam)
def irredondante(S, fam):
    return all(not S.le(x, S.somme([y for j, y in enumerate(fam) if j != i])) for i, x in enumerate(fam))
def plus_grand(S, pred):
    best, m = 0, 1
    while True:
        trouve = [f for f in combinations(S.el, m) if pred(S, f)]
        if not trouve: return best, None
        best, m = m, m + 1
def familles(S, pred, m): return [f for f in combinations(S.el, m) if pred(S, f)]

# --- simplexe exact (Bland) : max c.x, A x <= b, x >= 0, b >= 0 ---
def simplexe(A, b, c):
    m, n = len(A), len(c)
    T = [[Fr(v) for v in A[i]] + [Fr(int(i == k)) for k in range(m)] + [Fr(b[i])] for i in range(m)]
    z = [Fr(-v) for v in c] + [Fr(0)] * m + [Fr(0)]
    base = [n + i for i in range(m)]
    while True:
        e = next((j for j in range(n + m) if z[j] < 0), None)
        if e is None: break
        rows = [(T[i][-1] / T[i][e], base[i], i) for i in range(m) if T[i][e] > 0]
        if not rows: raise ValueError('non borné')
        _, _, r = min(rows)
        p = T[r][e]; T[r] = [v / p for v in T[r]]
        for i in range(m):
            if i != r and T[i][e] != 0:
                f = T[i][e]; T[i] = [vi - f * vr for vi, vr in zip(T[i], T[r])]
        if z[e] != 0:
            f = z[e]; z = [vi - f * vr for vi, vr in zip(z, T[r])]
        base[r] = e
    return z[-1]

def valeur_couverture(ensembles, univers):
    """max_lambda min_{e in univers} lambda(S contient e), lambda loi sur `ensembles`."""
    ens = list(ensembles); U = list(univers)
    if not U: return Fr(1)
    # variables : t, lambda_S ; t - sum lambda_S [e in S] <= 0 ; sum lambda <= 1
    A = [[1] + [-(1 if e in S else 0) for S in ens] for e in U]
    A.append([0] + [1] * len(ens))
    b = [0] * len(U) + [1]
    c = [1] + [0] * len(ens)
    return simplexe(A, b, c)

# --- jeu exact sur les arbres adaptatifs ---
def maximaux(fam):
    fam = set(fam)
    return frozenset(s for s in fam if not any(s < t for t in fam))

def options(partitions, entrees, q, mode):
    """Ensembles de succès maximaux des arbres déterministes (au plus q évaluations).
    entrées : 0 = f nulle, 1 + k = delta du k-ième indice. partitions : liste de dict entrée -> classe.
    mode 'dec' : réponse nul / non nul ; mode 'res' : réponse aucun / un indice."""
    memo = {}
    def leaf(C):
        if mode == 'dec':
            return {frozenset({0}), C - {0}} if 0 in C else {C}
        return {frozenset({e}) for e in C}
    def rec(C, k):
        key = (C, k)
        if key in memo: return memo[key]
        res = set(leaf(C))
        if k > 0:
            res |= rec(C, k - 1)
            vus = set()
            for P in partitions:
                parts = {}
                for e in C: parts.setdefault(P[e], set()).add(e)
                if len(parts) < 2: continue
                parts = frozenset(frozenset(p) for p in parts.values())
                if parts in vus: continue
                vus.add(parts)
                acc = {frozenset()}
                for p in parts:
                    acc = maximaux(a | o for a in acc for o in rec(p, k - 1))
                res |= acc
        memo[key] = maximaux(res)
        return memo[key]
    return rec(frozenset(entrees), q)

def erreur_jeu(partitions, N, q, mode):
    E = range(N + 1)
    ops = options(partitions, E, q, mode)
    v = valeur_couverture(ops, E)
    return 1 - v, ops

def partition_point(S, n, z):
    D, u, H = Dset(S, n, z)
    V = indices(n)
    P = {0: H}
    for k, a in enumerate(V): P[1 + k] = S.add(H, S.mul(u[a], u[a]))
    return P, D
