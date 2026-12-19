# -*- coding: utf-8 -*-
"""E8 et E9 : identités et contractions, vérifiées sur toutes les valeurs, en rationnels exacts.
Chaque terme employé dans E8 est donné par un témoin (A, l, q) et évalué par la formule
littérale g(x) = 1_A(x) i^l(x) (-1)^q(x) ; A est contrôlé comme sous-espace affine
(non vide, stable par x+y+z), q comme polynôme de degré <= 2."""
from fractions import Fraction
from itertools import product

from termes import cible


def bits(x, n):
    return [(x >> j) & 1 for j in range(n)]


def est_affine(A):
    s = set(A)
    return len(s) > 0 and all((a ^ b ^ c) in s for a in s for b in s for c in s)


def evaluer_terme(n, A, l, q):
    """A : ensemble de points ; l : liste de coefficients (forme linéaire) ; q : liste de
    monômes (tuples d'indices de variables, () pour la constante). Renvoie la table des
    valeurs (couples de Fraction = parties réelle et imaginaire)."""
    assert est_affine(A), "A n'est pas un sous-espace affine"
    assert all(len(m) <= 2 for m in q), "q de degre > 2"
    I = {0: (1, 0), 1: (0, 1)}
    out = []
    for x in range(1 << n):
        if x not in A:
            out.append((Fraction(0), Fraction(0)))
            continue
        b = bits(x, n)
        lv = sum(c * bj for c, bj in zip(l, b)) % 2
        qv = 0
        for m in q:
            p = 1
            for j in m:
                p &= b[j]
            qv ^= p
        re, im = I[lv]
        s = -1 if qv else 1
        out.append((Fraction(s * re), Fraction(s * im)))
    return out


def delta_poly(vars_):
    """Polynôme de delta(z) = prod (1 + z_j) pour deux variables : 1 + z1 + z2 + z1 z2."""
    a, b = vars_
    return [(), (a,), (b,), (a, b)]


def combinaison(termes, coeffs):
    N = len(termes[0])
    out = []
    for x in range(N):
        re = sum(c * t[x][0] for c, t in zip(coeffs, termes))
        im = sum(c * t[x][1] for c, t in zip(coeffs, termes))
        out.append((re, im))
    return out


def C(k, z):
    return 0 if z == 0 else 1


if __name__ == "__main__":
    ok_total = True
    # ------------------------------------------------ E8 (a) : C3 (x) C3 sur F_2^6
    n = 6
    zero3x = {x for x in range(64) if x & 7 == 0}           # x1=x2=x3=0 (bits 0..2)
    zero3y = {x for x in range(64) if (x >> 3) & 7 == 0}    # y1=y2=y3=0 (bits 3..5)
    tout = set(range(64))
    l0 = [0] * n
    t11 = evaluer_terme(n, tout, l0, [])
    td1 = evaluer_terme(n, zero3x, l0, [])
    t1d = evaluer_terme(n, zero3y, l0, [])
    tdd = evaluer_terme(n, zero3x & zero3y, l0, [])
    gauche = [(Fraction(C(3, x & 7) * C(3, x >> 3)), Fraction(0)) for x in range(64)]
    droite = combinaison([t11, td1, t1d, tdd], [1, -1, -1, 1])
    okA = gauche == droite
    print("E8 (a) C3(x)C3 = 1(x)1 - d(x)1 - 1(x)d + d(x)d sur les 64 points : %s" % ("OK" if okA else "ECHEC"))
    print("       termes : 1(x)1 [A=F_2^6, l=0, q=0], d(x)1 [A={x=0}, |A|=%d], 1(x)d [A={y=0}, |A|=%d], "
          "d(x)d [A={0}, |A|=%d] ; tous A affines (controle de stabilite)"
          % (len(zero3x), len(zero3y), len(zero3x & zero3y)))
    # ------------------------------------------------ E8 (b) : C2^(x)3 sur F_2^6, blocs (0,1),(2,3),(4,5)
    b1, b2, b3 = (0, 1), (2, 3), (4, 5)
    t111 = evaluer_terme(n, tout, l0, [])
    t1vv = evaluer_terme(n, tout, l0, delta_poly(b2) + delta_poly(b3))
    tv1v = evaluer_terme(n, tout, l0, delta_poly(b1) + delta_poly(b3))
    tvv1 = evaluer_terme(n, tout, l0, delta_poly(b1) + delta_poly(b2))
    tddd = evaluer_terme(n, {0}, l0, [])
    gauche = [(Fraction(C(2, x & 3) * C(2, (x >> 2) & 3) * C(2, x >> 4)), Fraction(0)) for x in range(64)]
    q4 = Fraction(1, 4)
    droite = combinaison([t111, t1vv, tv1v, tvv1, tddd], [q4, q4, q4, q4, -1])
    okB = gauche == droite
    # contrôle de v : (-1)^delta = 1 - 2 delta sur chaque bloc
    v_ok = all(evaluer_terme(2, set(range(4)), [0, 0], delta_poly((0, 1)))[z][0] == (1 - 2 * (z == 0))
               for z in range(4))
    print("E8 (b) C2^(x)3 = 1/4(1(x)1(x)1 + 1(x)v(x)v + v(x)1(x)v + v(x)v(x)1) - d(x)d(x)d sur les 64 points : %s"
          % ("OK" if okB else "ECHEC"))
    print("       v = (-1)^d avec d(z1,z2) = 1 + z1 + z2 + z1 z2 (degre 2) ; controle v = 1 - 2d : %s"
          % ("OK" if v_ok else "ECHEC"))
    print("       termes : 1(x)v(x)v, v(x)1(x)v, v(x)v(x)1 [A=F_2^6, l=0, q = somme de deux d(bloc), degre 2], "
          "d(x)d(x)d [A={0}]")
    # ------------------------------------------------ E9 : contractions de C3 (x) C3
    def C33(x1, x2, x3, y1, y2, y3):
        return (1 if (x1, x2, x3) != (0, 0, 0) else 0) * (1 if (y1, y2, y3) != (0, 0, 0) else 0)
    nP, Psi = cible("Psi")     # bits : x1, x2, y
    okP = True
    for x1, x2, y1 in product((0, 1), repeat=3):
        s = sum(C33(x1, x2, 0, y1, y2, y3) for y2 in (0, 1) for y3 in (0, 1))
        idx = x1 + 2 * x2 + 4 * y1
        okP &= (Psi[idx] == (s, 0))
    nE5, f5 = cible("E5")      # bits : x1, x2, y1, y2
    ok5 = True
    for x1, x2, y1, y2 in product((0, 1), repeat=4):
        s = sum(C33(x1, x2, 0, y1, y2, y3) for y3 in (0, 1))
        idx = x1 + 2 * x2 + 4 * y1 + 8 * y2
        ok5 &= (f5[idx] == (s, 0))
    print("E9 (a) x3=0, somme sur y2,y3 de C3(x)C3 = Psi = C2 (x) (3,4) sur les 8 points : %s" % ("OK" if okP else "ECHEC"))
    print("E9 (b) x3=0, somme sur y3 de C3(x)C3 = (1-d) (x) (2-d) sur les 16 points : %s" % ("OK" if ok5 else "ECHEC"))
    print("VERDICT : %s" % ("tout OK" if (okA and okB and v_ok and okP and ok5) else "au moins un ECHEC"))
