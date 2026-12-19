"""Écritures de C_2^{(x)m} par des produits de facteurs dans {1, d, v}
(explorateur C, CYC-0090).

Sur F_2^2, les seuls termes élémentaires (à un scalaire près) de span{1, d}
sont 1, d = delta_0 et v = 1 - 2d (vérifié ici par énumération). On cherche
le plus petit nombre de produits u_1 (x) ... (x) u_m, u_i dans {1, d, v},
dont l'espace engendré contient C_2^{(x)m} (calcul exact en rationnels dans
la base {1, d}^{(x)m}). Donne des majorations réelles (rationnelles).
Usage : python3 -B produits_1dv.py m
"""
import sys
from fractions import Fraction
from itertools import product, combinations
from stab import stabilizer_states

# contrôle : termes élémentaires de span{1, d} sur 2 bits
S2 = stabilizer_states(2)
inspan = []
for s in S2:
    # s dans span{1, d} ssi constant sur les trois points non nuls
    vals = s[1:]
    if len(set(vals)) == 1:
        inspan.append(s)
print("termes élémentaires de span{1,d} sur 2 bits :", inspan)

m = int(sys.argv[1])
# coordonnées dans la base (1, d) : 1 -> (1,0), d -> (0,1), v -> (1,-2)
fac = {"1": (1, 0), "d": (0, 1), "v": (1, -2)}
C2 = (1, -1)


def kron(vs):
    out = [Fraction(1)]
    for v in vs:
        out = [a * b for a in out for b in v]
    return out


target = kron([C2] * m)
prods = list(product("1dv", repeat=m))
vecs = {p: kron([fac[c] for c in p]) for p in prods}


def rank(rows):
    rows = [r[:] for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


for r in range(1, 2 ** m + 2):
    found = []
    for sub in combinations(prods, r):
        rows = [vecs[p] for p in sub]
        rk = rank(rows)
        if rk == r and rank(rows + [target]) == r:
            found.append(sub)
    if found:
        print("m =", m, ": minimum", r, "produits ;", len(found), "écritures ; exemples :")
        for sub in found[:6]:
            print("   ", [" ".join(p) for p in sub])
        break
