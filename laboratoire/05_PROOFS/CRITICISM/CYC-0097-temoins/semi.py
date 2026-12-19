"""Semi-anneaux finis par tables, et objets de l'énoncé CYC-0097 (u_a, H, D).
Écrit par le contradicteur à partir des définitions de l'énoncé figé."""
import itertools

class Semi:
    def __init__(self, nom, elems, add, mul, zero, one, noms=None):
        self.nom = nom
        self.s = len(elems)
        self.elems = elems
        idx = {e: i for i, e in enumerate(elems)}
        self.A = [[idx[add(x, y)] for y in elems] for x in elems]
        self.M = [[idx[mul(x, y)] for y in elems] for x in elems]
        self.z = idx[zero]; self.o = idx[one]
        self.noms = noms or [str(e) for e in elems]
    def add(self, x, y): return self.A[x][y]
    def mul(self, x, y): return self.M[x][y]
    def le(self, x, y): return self.A[x][y] == y
    def somme(self, it):
        r = self.z
        for x in it: r = self.A[r][x]
        return r

def from_tables(nom, A, M, z, o):
    S = Semi.__new__(Semi)
    S.nom = nom; S.s = len(A); S.elems = list(range(len(A)))
    S.A = A; S.M = M; S.z = z; S.o = o; S.noms = [str(i) for i in range(len(A))]
    return S

def axiomes(S, commut=True, absorb=True):
    R = range(S.s); A, M = S.A, S.M; err = []
    for x in R:
        if A[x][x] != x: err.append(('idem', x))
        if A[x][S.z] != x: err.append(('zero', x))
        if M[x][S.o] != x or M[S.o][x] != x: err.append(('un', x))
        if absorb and (M[x][S.z] != S.z or M[S.z][x] != S.z): err.append(('absorb', x))
        for y in R:
            if A[x][y] != A[y][x]: err.append(('addcomm', x, y))
            if commut and M[x][y] != M[y][x]: err.append(('mulcomm', x, y))
            for w in R:
                if A[A[x][y]][w] != A[x][A[y][w]]: err.append(('addass', x, y, w))
                if M[M[x][y]][w] != M[x][M[y][w]]: err.append(('mulass', x, y, w))
                if M[x][A[y][w]] != A[M[x][y]][M[x][w]]: err.append(('distg', x, y, w))
                if M[A[y][w]][x] != A[M[y][x]][M[w][x]]: err.append(('distd', x, y, w))
    if S.z == S.o: err.append(('0=1',))
    return err

# ---------- témoins ----------
def B():
    return Semi('B', [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)

def C3():
    return Semi('C3', [0, 1, 2], max, min, 0, 2, ['0', 'm', '1'])

def Bk(K):
    full = (1 << K) - 1
    return Semi('B^%d' % K, list(range(1 << K)), lambda x, y: x | y, lambda x, y: x & y, 0, full)

def Lam():
    el = [(0, 0), (1, 0), (0, 1), (1, 1)]  # a*1 + b*eps
    return Semi('Lambda', el, lambda x, y: (x[0] | y[0], x[1] | y[1]),
                lambda x, y: (x[0] & y[0], (x[0] & y[1]) | (x[1] & y[0])), (0, 0), (1, 0),
                ['0', '1', 'e', '1+e'])

def Pi3():
    F = frozenset([0, 1, 2])
    el = [frozenset(), frozenset([0]), frozenset([1]), frozenset([2]), F]
    def add(x, y):
        u = x | y
        return u if len(u) <= 1 else F
    def mul(x, y):
        if not x or not y: return frozenset()
        return frozenset((a + b) % 3 for a in x for b in y)
    return Semi('Pi3', el, add, mul, frozenset(), frozenset([0]), ['{}', '{0}', '{1}', '{2}', 'F3'])

def PZ(m):
    el = list(range(1 << m))  # masque de parties de Z_m
    def mul(x, y):
        r = 0
        for a in range(m):
            if x >> a & 1:
                for b in range(m):
                    if y >> b & 1: r |= 1 << ((a + b) % m)
        return r
    def nm(x): return '{' + ','.join(str(a) for a in range(m) if x >> a & 1) + '}'
    return Semi('P(Z%d)' % m, el, lambda x, y: x | y, mul, 0, 1, [nm(x) for x in el])

def Ltreillis(s):
    """B^K surmonté d'une chaîne de s - 2^K éléments, K = floor(log2 s)."""
    K = s.bit_length() - 1
    b = 1 << K
    def leq(x, y):
        if x < b and y < b: return x & y == x
        if x < b: return True
        if y < b: return False
        return x <= y
    def join(x, y):
        if x < b and y < b: return x | y
        return max(x, y) if (x >= b or y >= b) and not (x < b and y >= b) and not (y < b and x >= b) else (y if x < b else x)
    def meet(x, y):
        if x < b and y < b: return x & y
        if x < b and y >= b: return x
        if y < b and x >= b: return y
        return min(x, y)
    top = s - 1 if s > b else b - 1
    return Semi('L%d' % s, list(range(s)), join, meet, 0, top)

def M2B():
    """Matrices booléennes 2x2 (non commutatif). bit (2i+j) = coefficient (i,j)."""
    def g(x, i, j): return x >> (2 * i + j) & 1
    def mul(x, y):
        r = 0
        for i in range(2):
            for j in range(2):
                if any(g(x, i, k) and g(y, k, j) for k in range(2)): r |= 1 << (2 * i + j)
        return r
    return Semi('M2(B)', list(range(16)), lambda x, y: x | y, mul, 0, 0b1001)

# ---------- objets de l'énoncé ----------
def indices(n): return list(itertools.product((0, 1), repeat=n))

def u_all(S, z, n):
    """z : liste de 2n éléments, z[2i+c] = Z_{i+1,c}. Facteurs dans l'ordre des coordonnées."""
    res = {}
    for a in indices(n):
        r = S.o
        for i in range(n): r = S.M[r][z[2 * i + a[i]]]
        res[a] = r
    return res

def H_of(S, u):
    r = S.z
    ks = list(u)
    for a in ks:
        for b in ks:
            if a != b: r = S.A[r][S.M[u[a]][u[b]]]
    return r

def D_of(S, z, n):
    u = u_all(S, z, n); h = H_of(S, u)
    G = {a: S.A[h][S.M[u[a]][u[a]]] for a in u}
    return [a for a in u if G[a] != h], h, G, u

def nu_beta(S, kmax=None):
    """nu (familles admissibles) et beta (irrédondantes), membres distincts."""
    R = range(S.s)
    def admissible(F):
        for i, y in enumerate(F):
            cr = S.somme(S.M[F[j]][F[k]] for j in range(len(F)) for k in range(len(F)) if j != k)
            if S.le(S.M[y][y], cr): return False
        return True
    def irred(F):
        for i, y in enumerate(F):
            if S.le(y, S.somme(F[j] for j in range(len(F)) if j != i)): return False
        return True
    res = {}
    for nomf, pred in (('nu', admissible), ('beta', irred)):
        best = 0; temoins = None; k = 1
        while True:
            if kmax and k > kmax: break
            found = [F for F in itertools.combinations(R, k) if pred(F)]
            if not found: break
            best = k; temoins = found; k += 1
        res[nomf] = (best, temoins)
    return res
