"""Majorations explicites, contrôlées sur toutes les valeurs, termes
contrôlés élémentaires et réels (test direct de la définition).

* C_2 (x) C_2 = 1/2 1(x)1 - d(x)d + 1/2 v(x)v                (R_R(2,2) <= 3)
* C_2^{(x)3} = -d(x)d(x)d + 1/4 (1(x)1(x)1 + 1(x)v(x)v + v(x)1(x)v + v(x)v(x)1)
                                                              (R_R(2,3) <= 5)
* C_3 (x) C_3 = 1(x)1 - d(x)1 - 1(x)d + d(x)d                (R_R(3,2) <= 4)
d = delta_0 du bloc, v = 1 - 2 d = (-1)^d (phase quadratique pour k = 2).
"""
from fractions import Fraction as F
from sous_espace_invariant import is_elementary


def blockfun(k, name):
    if name == "1":
        return [1] * (1 << k)
    if name == "d":
        return [1] + [0] * ((1 << k) - 1)
    if name == "v":
        return [-1] + [1] * ((1 << k) - 1)


def tens(k, names):
    m = len(names)
    out = []
    for X in range(1 << (k * m)):
        val = 1
        for j, nm in enumerate(names):
            val *= blockfun(k, nm)[(X >> (k * j)) & ((1 << k) - 1)]
        out.append(val)
    return out


def check(k, m, writing):
    N = 1 << (k * m)
    target = [1 if all((X >> (k * j)) & ((1 << k) - 1) for j in range(m)) else 0 for X in range(N)]
    tot = [F(0)] * N
    elem = True
    for c, names in writing:
        t = tens(k, names)
        elem &= is_elementary([(a, 0) for a in t], k * m)
        tot = [a + c * b for a, b in zip(tot, t)]
    ok = all(a == b for a, b in zip(tot, target))
    print(f"C_{k}^(x){m} : écriture en {len(writing)} termes réels ; égalité sur les {N} valeurs : {ok} ; "
          f"termes élémentaires : {elem}")


check(2, 2, [(F(1, 2), "11"), (F(-1), "dd"), (F(1, 2), "vv")])
check(2, 3, [(F(-1), "ddd"), (F(1, 4), "111"), (F(1, 4), "1vv"), (F(1, 4), "v1v"), (F(1, 4), "vv1")])
check(3, 2, [(F(1), "11"), (F(-1), "d1"), (F(-1), "1d"), (F(1), "dd")])
