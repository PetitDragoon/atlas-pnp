# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B semianneaux.py
"""Semi-anneaux témoins du cycle 97 et objets u_a, H, G_a, f̂.

Lancé seul, vérifie les axiomes (associativité, commutativité de ⊕,
distributivité des deux côtés, idempotence, absorption, 0 ≠ 1) sur les
semi-anneaux finis, et la commutativité de ⊗ quand elle est annoncée.
"""
import itertools


class SR:
    def __init__(self, nom, elems, add, mul, zero, one, comm=True):
        self.nom, self.elems = nom, list(elems)
        self.add, self.mul, self.zero, self.one = add, mul, zero, one
        self.comm = comm

    def le(self, x, y):
        return self.add(x, y) == y

    def somme(self, xs):
        s = self.zero
        for x in xs:
            s = self.add(s, x)
        return s

    def prod(self, xs):
        p = self.one
        for x in xs:
            p = self.mul(p, x)
        return p


B = SR("B", [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)
C3 = SR("C3", [0, 1, 2], max, min, 0, 2)  # 0 < m=1 < 1=2
B2 = SR("B2", list(itertools.product([0, 1], repeat=2)),
        lambda x, y: (x[0] | y[0], x[1] | y[1]),
        lambda x, y: (x[0] & y[0], x[1] & y[1]), (0, 0), (1, 1))
# Λ = B[ε]/(ε²) : (c0, c1) = c0 + c1 ε
LAM = SR("Lambda", list(itertools.product([0, 1], repeat=2)),
         lambda x, y: (x[0] | y[0], x[1] | y[1]),
         lambda x, y: (x[0] & y[0], (x[0] & y[1]) | (x[1] & y[0])), (0, 0), (1, 0))
F3 = frozenset([0, 1, 2])


def _pi_add(x, y):
    u = x | y
    return u if len(u) <= 1 else F3


def _mink(x, y, m=3):
    return frozenset((a + b) % m for a in x for b in y)


PI3 = SR("Pi3", [frozenset(), frozenset([0]), frozenset([1]), frozenset([2]), F3],
         _pi_add, _mink, frozenset(), frozenset([0]))
PZ3 = SR("P(Z3)", [frozenset(s) for k in range(4) for s in itertools.combinations(range(3), k)],
         lambda x, y: x | y, _mink, frozenset(), frozenset([0]))
C3C3 = SR("C3xC3", list(itertools.product([0, 1, 2], repeat=2)),
          lambda x, y: (max(x[0], y[0]), max(x[1], y[1])),
          lambda x, y: (min(x[0], y[0]), min(x[1], y[1])), (0, 0), (2, 2))


# Matrices 2x2 sur B : semi-anneau idempotent NON commutatif
def _mm(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a & e) | (b & g), (a & f) | (b & h), (c & e) | (d & g), (c & f) | (d & h))


MAT2 = SR("Mat2(B)", list(itertools.product([0, 1], repeat=4)),
          lambda x, y: tuple(p | q for p, q in zip(x, y)), _mm, (0, 0, 0, 0), (1, 0, 0, 1), comm=False)

NINF = float("-inf")


def zmax(fenetre):
    """ℤ_max restreint à une fenêtre (pour énumérer ; les produits sortent de la fenêtre)."""
    return SR("Zmax", [NINF] + list(fenetre), max, lambda x, y: x + y, NINF, 0)


FINIS = [B, C3, B2, LAM, PI3, PZ3]


# ---------- objets du cycle ----------
def indices(n):
    return list(itertools.product([0, 1], repeat=n))


def u(S, z, a):
    """z : tuple de 2n valeurs, z[2*i + c] = Z_{i,c}."""
    return S.prod(z[2 * i + c] for i, c in enumerate(a))


def us(S, z, n):
    return {a: u(S, z, a) for a in indices(n)}


def H(S, U):
    return S.somme(S.mul(U[a], U[b]) for a in U for b in U if a != b)


def fhat(S, U, h, supp):
    return S.add(h, S.somme(S.mul(U[a], U[a]) for a in supp))


def Dset(S, U, h):
    return frozenset(a for a in U if not S.le(S.mul(U[a], U[a]), h))


def points(S, n):
    return itertools.product(S.elems, repeat=2 * n)


def verifier_axiomes(S):
    E, ok = S.elems, []
    for x, y, w in itertools.product(E, repeat=3):
        if S.add(S.add(x, y), w) != S.add(x, S.add(y, w)): return "assoc +"
        if S.mul(S.mul(x, y), w) != S.mul(x, S.mul(y, w)): return "assoc *"
        if S.mul(x, S.add(y, w)) != S.add(S.mul(x, y), S.mul(x, w)): return "distrib g"
        if S.mul(S.add(y, w), x) != S.add(S.mul(y, x), S.mul(w, x)): return "distrib d"
    for x, y in itertools.product(E, repeat=2):
        if S.add(x, y) != S.add(y, x): return "comm +"
        if S.comm and S.mul(x, y) != S.mul(y, x): return "comm *"
    for x in E:
        if S.add(x, x) != x: return "idempotence"
        if S.add(x, S.zero) != x or S.mul(x, S.one) != x or S.mul(S.one, x) != x: return "neutres"
        if S.mul(x, S.zero) != S.zero or S.mul(S.zero, x) != S.zero: return "absorption"
    if S.zero == S.one: return "0 = 1"
    noncomm = any(S.mul(x, y) != S.mul(y, x) for x, y in itertools.product(E, repeat=2))
    return "ok" + (" (produit non commutatif)" if noncomm else "")


if __name__ == "__main__":
    for S in FINIS + [C3C3, MAT2]:
        print(f"{S.nom:8s} |S|={len(S.elems):3d} axiomes : {verifier_axiomes(S)}")
