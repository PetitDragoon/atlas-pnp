"""Semi-anneaux témoins finis et objets u_a, H, G_a (CYC-0097, explorateur C)."""
from itertools import product


class SR:
    def __init__(self, name, elems, add, mul, zero, one):
        self.name, self.E, self.add, self.mul, self.zero, self.one = name, list(elems), add, mul, zero, one

    def le(self, x, y):
        return self.add(x, y) == y

    def check(self):
        E, a, m = self.E, self.add, self.mul
        for x in E:
            assert a(x, x) == x, ("idem", x)
            assert a(x, self.zero) == x and m(x, self.one) == x and m(x, self.zero) == self.zero
            for y in E:
                assert a(x, y) == a(y, x) and m(x, y) == m(y, x)
                for z in E:
                    assert a(a(x, y), z) == a(x, a(y, z))
                    assert m(m(x, y), z) == m(x, m(y, z))
                    assert m(x, a(y, z)) == a(m(x, y), m(x, z))
        assert self.zero != self.one
        return True


def B():
    return SR("B", [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)


def C3():  # 0 < m=1 < 1=2
    return SR("C3", [0, 1, 2], max, min, 0, 2)


def B2():
    E = list(product([0, 1], repeat=2))
    return SR("B2", E, lambda x, y: (x[0] | y[0], x[1] | y[1]), lambda x, y: (x[0] & y[0], x[1] & y[1]), (0, 0), (1, 1))


def Lam():  # (alpha, beta) = alpha + beta*eps
    E = list(product([0, 1], repeat=2))
    add = lambda x, y: (x[0] | y[0], x[1] | y[1])
    mul = lambda x, y: (x[0] & y[0], (x[0] & y[1]) | (x[1] & y[0]))
    return SR("Lambda", E, add, mul, (0, 0), (1, 0))


def Pi3():
    F = frozenset([0, 1, 2])
    E = [frozenset(), frozenset([0]), frozenset([1]), frozenset([2]), F]

    def add(x, y):
        u = x | y
        return u if len(u) <= 1 else F

    def mul(x, y):
        if not x or not y:
            return frozenset()
        return frozenset((i + j) % 3 for i in x for j in y)
    return SR("Pi3", E, add, mul, frozenset(), frozenset([0]))


def PZ3():
    E = list(range(8))  # bitmask

    def mul(x, y):
        r = 0
        for i in range(3):
            if x >> i & 1:
                for j in range(3):
                    if y >> j & 1:
                        r |= 1 << ((i + j) % 3)
        return r
    return SR("P(Z3)", E, lambda x, y: x | y, mul, 0, 1)


ALL = [B, C3, B2, Lam, Pi3, PZ3]


def sum_(S, xs):
    r = S.zero
    for x in xs:
        r = S.add(r, x)
    return r


def prod_(S, xs):
    r = S.one
    for x in xs:
        r = S.mul(r, x)
    return r


def indices(n):
    return list(product([0, 1], repeat=n))


def ux(S, n, z):
    """z : tuple de longueur 2n, z[2*i+c] = Z_{i,c}. Renvoie dict a -> u_a(z)."""
    return {a: prod_(S, [z[2 * i + a[i]] for i in range(n)]) for a in indices(n)}


def Hval(S, n, x):
    idx = list(x)
    return sum_(S, [S.mul(x[a], x[b]) for a in idx for b in idx if a != b])


def D_of(S, n, z, square=True, mask=True):
    x = ux(S, n, z)
    h = Hval(S, n, x) if mask else S.zero
    out = []
    for a in x:
        t = S.mul(x[a], x[a]) if square else x[a]
        if S.add(h, t) != h:
            out.append(a)
    return out


def partition(S, n, z):
    """Valeurs : 'bot' -> H(z), a -> G_a(z)."""
    x = ux(S, n, z)
    h = Hval(S, n, x)
    vals = {'bot': h}
    for a in x:
        vals[a] = S.add(h, S.mul(x[a], x[a]))
    return vals
