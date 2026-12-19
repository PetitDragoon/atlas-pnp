# Module commun de l'explorateur A, CYC-0097 (importé par les scripts qn_*.py).
# Aucun calcul à l'import. Python 3, bibliothèque standard seulement.
"""Semi-anneaux témoins, prolongement masqué et ensembles D(z).

Un semi-anneau est un objet avec : elems (liste, ou None si infini), add, mul,
zero, one, nom. Les éléments sont hachables.
"""
import itertools
from functools import reduce


class SA:
    def __init__(self, nom, elems, add, mul, zero, one):
        self.nom, self.elems, self.add, self.mul = nom, elems, add, mul
        self.zero, self.one = zero, one

    def somme(self, xs):
        return reduce(self.add, xs, self.zero)

    def prod(self, xs):
        return reduce(self.mul, xs, self.one)

    def le(self, x, y):  # ordre naturel
        return self.add(x, y) == y

    def verifier_axiomes(self):
        E = self.elems
        a, m = self.add, self.mul
        for x in E:
            assert a(x, x) == x, (self.nom, 'idempotence', x)
            assert a(x, self.zero) == x and m(x, self.one) == x
            assert m(x, self.zero) == self.zero
        for x, y in itertools.product(E, E):
            assert a(x, y) == a(y, x) and m(x, y) == m(y, x)
        for x, y, w in itertools.product(E, E, E):
            assert a(a(x, y), w) == a(x, a(y, w))
            assert m(m(x, y), w) == m(x, m(y, w))
            assert m(x, a(y, w)) == a(m(x, y), m(x, w)), (self.nom, x, y, w)
        assert self.zero != self.one
        return True


# --- 𝔹
B = SA('B', [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)
# --- C3 : 0 < m < 1 codés 0 < 1 < 2, max et min
C3 = SA('C3', [0, 1, 2], max, min, 0, 2)
# --- 𝔹² : couples
B2 = SA('B2', [(i, j) for i in (0, 1) for j in (0, 1)],
        lambda x, y: (x[0] | y[0], x[1] | y[1]),
        lambda x, y: (x[0] & y[0], x[1] & y[1]), (0, 0), (1, 1))
# --- Λ = 𝔹[ε]/(ε²) : élément (p, q) = p·1 ⊕ q·ε
LAM = SA('Lambda', [(p, q) for p in (0, 1) for q in (0, 1)],
         lambda x, y: (x[0] | y[0], x[1] | y[1]),
         lambda x, y: (x[0] & y[0], (x[0] & y[1]) | (x[1] & y[0])),
         (0, 0), (1, 0))
# --- Π3 : plats affines de F3 ; codage : frozenset
F3 = frozenset({0, 1, 2})
_plats = [frozenset(), frozenset({0}), frozenset({1}), frozenset({2}), F3]


def _pjoin(x, y):
    u = x | y
    return u if len(u) <= 1 else F3


def _mink(x, y):
    return frozenset((i + j) % 3 for i in x for j in y)


PI3 = SA('Pi3', _plats, _pjoin, _mink, frozenset(), frozenset({0}))
# --- 𝒫(ℤ3)
_parts = [frozenset(c) for k in range(4) for c in itertools.combinations(range(3), k)]
PZ3 = SA('PZ3', _parts, lambda x, y: x | y, _mink, frozenset(), frozenset({0}))
# --- ℤ_max (infini) : -inf codé float('-inf')
NEG = float('-inf')
ZMAX = SA('Zmax', None, max, lambda x, y: x + y, NEG, 0)

FINIS = [B, C3, B2, LAM, PI3, PZ3]


# --- objets de l'énoncé
def indices(n):
    return list(itertools.product((0, 1), repeat=n))


def u_vals(S, z, n):
    """z : tuple de n couples (Z_{i,0}, Z_{i,1}). Renvoie {a: u_a(z)}."""
    return {a: S.prod(z[i][a[i]] for i in range(n)) for a in indices(n)}


def H_val(S, u):
    ks = list(u)
    return S.somme(S.mul(u[a], u[b]) for a in ks for b in ks if a != b)


def D_set(S, z, n):
    u = u_vals(S, z, n)
    h = H_val(S, u)
    return frozenset(a for a in u if S.add(h, S.mul(u[a], u[a])) != h), u, h


def fhat(S, u, h, f):
    """f : ensemble des a où f vaut 1."""
    return S.somme([h] + [S.mul(u[a], u[a]) for a in f])


def points(S, n):
    E = S.elems
    for flat in itertools.product(E, repeat=2 * n):
        yield tuple((flat[2 * i], flat[2 * i + 1]) for i in range(n))


def coherent(S, w):
    return tuple((S.one, S.zero) if c == 0 else (S.zero, S.one) for c in w)
