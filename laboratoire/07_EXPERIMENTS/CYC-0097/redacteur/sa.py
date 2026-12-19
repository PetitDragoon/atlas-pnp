"""Semi-anneaux témoins du CYC-0097 (contrôles du rédacteur). Relance : python3 -I -B <script>."""
from itertools import product
from functools import reduce

class SR:
    def __init__(s, name, elems, add, mul, zero, one):
        s.name, s.E, s.add, s.mul, s.zero, s.one = name, list(elems), add, mul, zero, one
    def sum(s, xs):
        return reduce(s.add, xs, s.zero)
    def prod(s, xs):
        return reduce(s.mul, xs, s.one)
    def leq(s, x, y):
        return s.add(x, y) == y

def check_axioms(S):
    E = S.E; bad = []
    for x in E:
        if S.add(x, x) != x: bad.append(('idem', x))
        if S.add(x, S.zero) != x or S.mul(x, S.one) != x or S.mul(x, S.zero) != S.zero: bad.append(('unit', x))
    for x, y in product(E, E):
        if S.add(x, y) != S.add(y, x) or S.mul(x, y) != S.mul(y, x): bad.append(('comm', x, y))
    for x, y, z in product(E, E, E):
        if S.add(S.add(x, y), z) != S.add(x, S.add(y, z)): bad.append(('assoc+', x, y, z))
        if S.mul(S.mul(x, y), z) != S.mul(x, S.mul(y, z)): bad.append(('assoc*', x, y, z))
        if S.mul(x, S.add(y, z)) != S.add(S.mul(x, y), S.mul(x, z)): bad.append(('distr', x, y, z))
    return bad

B = SR('B', [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)
C3 = SR('C3', [0, 1, 2], max, min, 0, 2)  # 0 < m=1 < 1=2
def Bk(k):
    return SR('B^%d' % k, range(1 << k), lambda x, y: x | y, lambda x, y: x & y, 0, (1 << k) - 1)
B2 = Bk(2)
# Lambda = B[eps]/(eps^2) : (a, b) = a + b eps, a, b in {0,1}
Lam = SR('Lambda', [(a, b) for a in (0, 1) for b in (0, 1)],
         lambda x, y: (x[0] | y[0], x[1] | y[1]),
         lambda x, y: (x[0] & y[0], (x[0] & y[1]) | (x[1] & y[0])), (0, 0), (1, 0))
F3 = frozenset({0, 1, 2})
def p3add(x, y):
    u = x | y
    return u if len(u) <= 1 else F3
def p3mul(x, y):
    if not x or not y: return frozenset()
    return frozenset((a + b) % 3 for a in x for b in y)
Pi3 = SR('Pi3', [frozenset(), frozenset({0}), frozenset({1}), frozenset({2}), F3], p3add, p3mul, frozenset(), frozenset({0}))
def PZ(m):
    E = [frozenset(i for i in range(m) if s >> i & 1) for s in range(1 << m)]
    return SR('P(Z%d)' % m, E, lambda x, y: x | y,
              lambda x, y: frozenset((a + b) % m for a in x for b in y), frozenset(), frozenset({0}))
PZ3, PZ4 = PZ(3), PZ(4)
def stacked(s):
    """B^K surmonté d'une chaîne de s - 2^K éléments ; sup, inf ; éléments 0..2^K-1 (bits) puis 2^K.. (chaîne)."""
    K = s.bit_length() - 1; base = 1 << K
    def le(x, y):
        if x < base and y < base: return x & y == x
        if x < base: return True
        if y < base: return False
        return x <= y
    def sup(x, y):
        if x < base and y < base: return x | y
        if le(x, y): return y
        if le(y, x): return x
        return base  # deux éléments incomparables de B^K dont le sup est le sommet de B^K ou au-dessus
    def sup2(x, y):
        if x < base and y < base: return x | y
        return max(x, y) if (x >= base and y >= base) else (y if x < base else x)
    def inf(x, y):
        if x < base and y < base: return x & y
        if x >= base and y >= base: return min(x, y)
        return x if x < base else y
    top = s - 1
    return SR('B^%d+chaine(%d)' % (K, s - base), range(s), sup2, inf, 0, top), K

def u_vals(S, z, n):
    """z : liste de n couples (Z_i0, Z_i1). Rend dict a -> u_a (a tuple de bits)."""
    return {a: S.prod([z[i][a[i]] for i in range(n)]) for a in product((0, 1), repeat=n)}

def H_val(S, u):
    ks = list(u)
    return S.sum([S.mul(u[a], u[b]) for a in ks for b in ks if a != b])

def D_set(S, z, n):
    u = u_vals(S, z, n); h = H_val(S, u)
    return frozenset(a for a in u if S.add(h, S.mul(u[a], u[a])) != h), u, h

def all_points(S, n):
    for flat in product(S.E, repeat=2 * n):
        yield [(flat[2 * i], flat[2 * i + 1]) for i in range(n)]
