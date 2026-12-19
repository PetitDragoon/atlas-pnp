"""CYC-0087, rédacteur : outils communs (bibliothèque standard seulement).

Codage de la cible Lean (06_LEAN/CYC-0087/cible.lean.txt) :
  sommet (v, i) -> i*n + v  (0 <= v < n = 2k+1, 0 <= i <= r) ; z -> (r+1)*n.
  couleurs 0, 1, 2 (= 1, 2, 3 de l'énoncé), a+1 calculé modulo 3.
  variable x_{u,a} -> indice 3*u + a.
Polynôme = dict {monôme : coefficient}, monôme = tuple trié d'indices (répétitions permises),
coefficients entiers ou Fraction.
"""
from fractions import Fraction


def var(u, a):
    return 3 * u + (a % 3)


def mono(*vs):
    return tuple(sorted(vs))


def padd(p, q, c=1):
    r = dict(p)
    for m, x in q.items():
        y = r.get(m, 0) + c * x
        if y:
            r[m] = y
        else:
            r.pop(m, None)
    return r


def pmul(p, q):
    r = {}
    for m1, x1 in p.items():
        for m2, x2 in q.items():
            m = tuple(sorted(m1 + m2))
            y = r.get(m, 0) + x1 * x2
            if y:
                r[m] = y
            else:
                r.pop(m)
    return r


def pscal(p, c):
    return {m: c * x for m, x in p.items() if c * x}


def deg(p):
    return max((len(m) for m in p), default=-1)


def ml(p):
    """Réduction multilinéaire (x^2 -> x)."""
    r = {}
    for m, x in p.items():
        mm = tuple(sorted(set(m)))
        y = r.get(mm, 0) + x
        if y:
            r[mm] = y
        else:
            r.pop(mm)
    return r


# --- axiomes du codage figé -------------------------------------------------
def ax_S(u):
    p = {mono(var(u, a)): 1 for a in range(3)}
    p[()] = -1
    return p


def ax_A(u, v, a):
    return {mono(var(u, a), var(v, a)): 1}


def ax_U(u, a, b):
    return {mono(var(u, a), var(u, b)): 1}


def ax_B(u, a):
    return {mono(var(u, a), var(u, a)): 1, mono(var(u, a)): -1}


def s(u, v):
    """Pas montant : s(u,v) = sum_a x_{u,a} x_{v,a+1} (orientation de la cible Lean)."""
    return {mono(var(u, a), var(v, a + 1)): 1 for a in range(3)}


def rho(u, v):
    return padd(s(u, v), s(v, u), -1)


def Xsum(u):
    return {mono(var(u, a)): 1 for a in range(3)}


# --- graphe G_{k,r} = M_r(C_n), codage Lean ------------------------------------
class Graphe:
    def __init__(self, n, r):
        self.n, self.r = n, r
        self.z = (r + 1) * n
        self.N = self.z + 1
        E = set()
        for v in range(n):
            w = (v + 1) % n
            E.add(frozenset((self.som(v, 0), self.som(w, 0))))
            for i in range(r):
                E.add(frozenset((self.som(v, i), self.som(w, i + 1))))
                E.add(frozenset((self.som(w, i), self.som(v, i + 1))))
            E.add(frozenset((self.z, self.som(v, r))))
        self.E = E

    def som(self, v, i):
        return i * self.n + (v % self.n)

    def adj(self, u, v):
        return frozenset((u, v)) in self.E


# --- termes « coefficient x monôme x axiome » au format de la cible Lean ----------
# terme = (c, m, (etiq, u, v, a, b)), m = liste de (sommet, couleur)
def poly_terme(t):
    c, m, (e, u, v, a, b) = t
    p = {(): c}
    for (w, col) in m:
        p = pmul(p, {mono(var(w, col)): 1})
    if e == 0:
        ax = ax_S(u)
    elif e == 1:
        ax = ax_A(u, v, a)
    elif e == 2:
        ax = ax_U(u, a, b)
    else:
        ax = ax_B(u, a)
    return pmul(p, ax)


def somme_termes(T):
    tot = {}
    for t in T:
        tot = padd(tot, poly_terme(t))
    return tot
