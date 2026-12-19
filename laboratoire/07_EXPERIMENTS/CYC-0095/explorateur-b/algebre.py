"""Algèbre linéaire exacte sur Q (fractions) et polynômes à coefficients rationnels.

Bibliothèque standard seulement. Tout est exact.
Un polynôme est une liste de Fraction [a0, a1, ...] (coefficient de T^i en position i).
"""
from fractions import Fraction as Fr
from itertools import product


# ---------- polynômes ----------

def pnorm(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return pnorm([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pscale(c, p):
    return pnorm([c * a for a in p])


def pmul(p, q):
    if not p or not q:
        return []
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            r[i + j] += a * b
    return pnorm(r)


def peval(p, t):
    v = Fr(0)
    for a in reversed(p):
        v = v * t + a
    return v


def pdeg(p):
    p = pnorm(p)
    return len(p) - 1 if p else -1


def pdivmod(p, q):
    p = pnorm(p)
    q = pnorm(q)
    if not q:
        raise ZeroDivisionError
    quo = [Fr(0)] * max(0, len(p) - len(q) + 1)
    r = list(p)
    while len(r) >= len(q) and r:
        c = r[-1] / q[-1]
        k = len(r) - len(q)
        quo[k] = c
        for i, b in enumerate(q):
            r[k + i] -= c * b
        r = pnorm(r)
    return pnorm(quo), r


def ord_at(p, t):
    """Ordre d'annulation de p en t (p non nul)."""
    p = pnorm(p)
    assert p
    k = 0
    lin = [Fr(-t), Fr(1)]
    while True:
        q, r = pdivmod(p, lin)
        if r:
            return k
        p = q
        k += 1


def pmat_det(N):
    """Déterminant d'une matrice de polynômes (développement par Bareiss naïf via évaluation/interpolation)."""
    k = len(N)
    if k == 0:
        return [Fr(1)]
    D = sum(max(pdeg(N[i][j]), 0) for i in range(k) for j in range(k))
    # borne grossière ; on prend deg_max ligne par ligne
    D = sum(max(max(pdeg(N[i][j]) for j in range(k)), 0) for i in range(k))
    pts = [Fr(i) for i in range(D + 1)]
    vals = [det([[peval(N[i][j], x) for j in range(k)] for i in range(k)]) for x in pts]
    return interpolate(pts, vals)


def interpolate(xs, ys):
    """Polynôme de Lagrange exact."""
    res = []
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        if yi == 0:
            continue
        num = [Fr(1)]
        den = Fr(1)
        for j, xj in enumerate(xs):
            if j != i:
                num = pmul(num, [-xj, Fr(1)])
                den *= (xi - xj)
        res = padd(res, pscale(yi / den, num))
    return res


# ---------- matrices ----------

def det(A):
    A = [list(map(Fr, r)) for r in A]
    n = len(A)
    d = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            if A[r][c] != 0:
                f = A[r][c] / A[c][c]
                for k in range(c, n):
                    A[r][k] -= f * A[c][k]
    return d


def rref(A, ncols=None):
    A = [list(map(Fr, r)) for r in A]
    if not A:
        return [], []
    m = len(A)
    n = ncols if ncols is not None else len(A[0])
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = 1 / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    return A[:r], piv


def rank(A):
    if not A or not A[0]:
        return 0
    return len(rref(A)[0])


def nullspace(A, n):
    """Base du noyau {x : A x = 0}, x dans Q^n."""
    if not A:
        return [[Fr(int(i == j)) for i in range(n)] for j in range(n)]
    R, piv = rref(A, n)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        x = [Fr(0)] * n
        x[f] = Fr(1)
        for i, c in enumerate(piv):
            x[c] = -R[i][f]
        basis.append(x)
    return basis


def solve(A, b, n):
    """Une solution de A x = b (x dans Q^n) ou None."""
    if not A:
        return [Fr(0)] * n
    aug = [list(r) + [bb] for r, bb in zip(A, b)]
    R, piv = rref(aug, n + 1)
    if n in piv:
        return None
    x = [Fr(0)] * n
    for i, c in enumerate(piv):
        x[c] = R[i][n]
    return x


def matmul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Fr(0)) for j in range(len(B[0]))] for i in range(len(A))]


def inverse(A):
    n = len(A)
    aug = [list(map(Fr, A[i])) + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(aug, 2 * n)
    assert piv[:n] == list(range(n))
    return [r[n:] for r in R]


def row_space_basis(vecs, n):
    if not vecs:
        return []
    R, _ = rref(vecs, n)
    return R


def orth_complement(basis, n):
    """Base de l'orthogonal (pour le produit scalaire standard) de l'espace engendré."""
    return nullspace(basis, n) if basis else [[Fr(int(i == j)) for i in range(n)] for j in range(n)]
