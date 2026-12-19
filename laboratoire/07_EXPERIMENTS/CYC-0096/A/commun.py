"""Outils exacts communs (CYC-0096, explorateur A). Python 3 standard seulement.

Variables : V^{(t)}_{a,i}, codées par le triplet (t, a, i), t dans [0,d), a dans [0,n_t), i dans {0,1}
(étiquette i = terme de la décomposition). Un monôme est un tuple trié de variables (avec répétitions).
Un polynôme est un dict monôme -> coefficient. Coefficients : Fraction (p = 0) ou entiers modulo p.
"""
from fractions import Fraction
from itertools import product

R = 2  # nombre de termes

def red(c, p):
    return c % p if p else c

def padd(P, Q, p=0, s=1):
    out = dict(P)
    for m, c in Q.items():
        v = red(out.get(m, 0) + s * c, p)
        if v:
            out[m] = v
        else:
            out.pop(m, None)
    return out

def pmul(P, Q, p=0):
    out = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            m = tuple(sorted(m1 + m2))
            v = red(out.get(m, 0) + c1 * c2, p)
            if v:
                out[m] = v
            else:
                out.pop(m, None)
    return out

def pscal(P, c, p=0):
    out = {}
    for m, v in P.items():
        w = red(v * c, p)
        if w:
            out[m] = w
    return out

def deg(P):
    return max((len(m) for m in P), default=-1)

def multi_indices(dims):
    return list(product(*[range(n) for n in dims]))

def Q(r, J):
    """Monôme Q_{r,J} = prod_t V^{(t)}_{J_t, r}."""
    return tuple(sorted((t, a, r) for t, a in enumerate(J)))

def f(T, dims, J, p=0):
    """Équation f_J = sum_r Q_{r,J} - T_J."""
    P = {Q(r, J): 1 for r in range(R)}
    if T.get(J, 0):
        P = padd(P, {(): T[J]}, p, -1)
    return P

def variables(dims):
    return [(t, a, i) for t, n in enumerate(dims) for a in range(n) for i in range(R)]

# ---------- Tenseurs témoins (indices à partir de 0 : e1 -> 0, e2 -> 1, e3 -> 2) ----------
def tens_I3():
    return {(a, a): 1 for a in range(3)}, (3, 3)

def tens_W():
    return {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}, (2, 2, 2)

def tens_Wcomplete():
    return {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}, (2, 2, 3)

def tens_S():
    T = {}
    def add(J, c=1):
        T[J] = T.get(J, 0) + c
    add((0, 0, 0)); add((1, 1, 1))
    for a in (0, 1):
        for b in (0, 1):
            add((a, b, 2))
    return {J: c for J, c in T.items() if c}, (2, 2, 3)

def tens_unite3():
    return {(a, a, a): 1 for a in range(3)}, (3, 3, 3)

def tens_Wd(d):
    T = {}
    for t in range(d):
        J = tuple(1 if s == t else 0 for s in range(d))
        T[J] = 1
    return T, (2,) * d

TEMOINS = {
    "I3": tens_I3, "W": tens_W, "Wcomplete": tens_Wcomplete, "S": tens_S,
    "unite3": tens_unite3, "W4": lambda: tens_Wd(4),
}
