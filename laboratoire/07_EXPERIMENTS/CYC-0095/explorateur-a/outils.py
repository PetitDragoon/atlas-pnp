"""Outils exacts (fractions) pour CYC-0095, explorateur A.

Polynômes : listes de Fraction, coefficient de T^i à l'indice i.
Matrices : listes de listes.
Bibliothèque standard seulement.
"""
from fractions import Fraction as Fr
import itertools


# ---------- polynômes ----------

def pnorm(p):
    p = [Fr(x) for x in p]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p if p else [Fr(0)]


def padd(p, q):
    n = max(len(p), len(q))
    return pnorm([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pscal(a, p):
    return pnorm([Fr(a) * x for x in p])


def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            r[i + j] += a * b
    return pnorm(r)


def peval(p, t):
    v = Fr(0)
    for c in reversed(p):
        v = v * t + c
    return v


def pdeg(p):
    p = pnorm(p)
    return -1 if (len(p) == 1 and p[0] == 0) else len(p) - 1


def ordre_racine(p, t):
    """Multiplicité de t comme racine de p (p non nul)."""
    p = pnorm(p)
    assert pdeg(p) >= 0
    m = 0
    while True:
        # division synthétique par (T - t)
        n = len(p) - 1
        if n < 0:
            break
        q = [Fr(0)] * n
        acc = Fr(0)
        for i in range(n, -1, -1):
            acc = acc * t + p[i]
            if i > 0:
                q[i - 1] = acc
        reste = acc
        if reste != 0 or n == 0:
            break
        m += 1
        p = pnorm(q)
    return m


def facteur(t):
    """Le polynôme 1 - T/t."""
    return [Fr(1), Fr(-1) / Fr(t)]


def prod_facteurs(points):
    p = [Fr(1)]
    for t in points:
        p = pmul(p, facteur(t))
    return p


# ---------- algèbre linéaire exacte ----------

def rang(M):
    M = [[Fr(x) for x in ligne] for ligne in M]
    if not M or not M[0]:
        return 0
    nl, nc = len(M), len(M[0])
    r = 0
    for c in range(nc):
        piv = None
        for i in range(r, nl):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(nl):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == nl:
            break
    return r


def det(M):
    M = [[Fr(x) for x in ligne] for ligne in M]
    n = len(M)
    d = Fr(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fr(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d


def inverse(M):
    n = len(M)
    A = [[Fr(x) for x in M[i]] + [Fr(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        p = A[c][c]
        A[c] = [x / p for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [ligne[n:] for ligne in A]


def matmul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Fr(0)) for j in range(len(B[0]))] for i in range(len(A))]


def resoudre(A, b):
    """Résout A x = b exactement. Rend (x, None) si soluble, (None, y) sinon,
    où y vérifie y A = 0 et y b != 0 (certificat de Fredholm)."""
    nl = len(A)
    nc = len(A[0]) if nl else 0
    M = [[Fr(x) for x in A[i]] + [Fr(b[i])] + [Fr(1 if i == j else 0) for j in range(nl)] for i in range(nl)]
    r = 0
    pivots = []
    for c in range(nc):
        piv = next((i for i in range(r, nl) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        p = M[r][c]
        M[r] = [x / p for x in M[r]]
        for i in range(nl):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[r])]
        pivots.append(c)
        r += 1
    for i in range(r, nl):
        if M[i][nc] != 0:
            y = M[i][nc + 1:]
            return None, y
    x = [Fr(0)] * nc
    for i, c in enumerate(pivots):
        x[c] = M[i][nc]
    return x, None


# ---------- matrices de polynômes ----------

def pmat_eval(N, t):
    return [[peval(p, t) for p in ligne] for ligne in N]


def pmat_det(N, degmax):
    """Déterminant d'une matrice de polynômes, par évaluation en degmax+1 points
    entiers et interpolation de Lagrange exacte."""
    pts = [Fr(i) for i in range(degmax + 1)]
    vals = [det(pmat_eval(N, x)) for x in pts]
    # interpolation de Newton
    coef = list(vals)
    n = len(pts)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (pts[i] - pts[i - j])
    p = [Fr(0)]
    for i in range(n - 1, -1, -1):
        p = padd(pmul(p, [-pts[i], Fr(1)]), [coef[i]])
    return pnorm(p)
