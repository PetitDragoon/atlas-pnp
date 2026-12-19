"""Verification exacte, valeur par valeur, des ecritures explicites.

1. Identite de parite (reelle) pour m clauses binaires :
     C_2^{(x)m} = 2^{1-m} * sum_{S de cardinal pair} v^{(x)S} (x) 1^{(x)S^c}
                  - delta^{(x)m},
   avec v = (-1)^delta = 1 - 2 delta.  2^{m-1} + 1 termes reels.
   m = 2 : identite publiee (3 termes) ; m = 3 : 5 termes reels.
2. Contraction : C_3 (x) C_3 contractee par <0| sur la derniere variable du
   bloc x et par <+| sur la derniere variable du bloc y donne exactement
   (1 - delta) (x) (2 - delta) sur F_2^2 x F_2^2 ; C_2^{(x)3} contractee par
   <+| sur une variable des blocs 1 et 2 donne (1,2) (x) (1,2) (x) C_2.
3. Ecritures a 3 termes de (a - delta) (x) (a - delta) :
     (a - d)(x)(a - d) = (a^2 - a/2) 1 + (a/2) v (x) v + (1 - 2a) d (x) d.
"""
from fractions import Fraction
import itertools


def C(k, x):
    return 0 if x == 0 else 1


def delta(x):
    return 1 if x == 0 else 0


def v(x):
    return 1 - 2 * delta(x)


# 1. identite de parite
for m in (2, 3, 4, 5):
    bad = 0
    nterms = 2 ** (m - 1) + 1
    for xs in itertools.product(range(4), repeat=m):
        lhs = 1
        for x in xs:
            lhs *= C(2, x)
        rhs = Fraction(0)
        for S in itertools.product((0, 1), repeat=m):
            if sum(S) % 2:
                continue
            t = 1
            for s, x in zip(S, xs):
                t *= v(x) if s else 1
            rhs += Fraction(t, 2 ** (m - 1))
        d = 1
        for x in xs:
            d *= delta(x)
        rhs -= d
        if rhs != lhs:
            bad += 1
    print(f"identite de parite, m = {m} : {4 ** m} valeurs, {bad} ecarts, "
          f"{nterms} termes reels")

# 2. contractions
bad = 0
for x in range(4):
    for y in range(4):
        lhs = C(3, x | (0 << 2)) * (C(3, y) + C(3, y | 4))
        rhs = (1 - delta(x)) * (2 - delta(y))
        bad += lhs != rhs
print(f"contraction de C_3 (x) C_3 en (1-d)(x)(2-d) : 16 valeurs, {bad} ecarts")
bad = 0
for x1, y1, z in itertools.product(range(2), range(2), range(4)):
    lhs = sum(C(2, x1 | (a << 1)) for a in range(2)) * \
        sum(C(2, y1 | (b << 1)) for b in range(2)) * C(2, z)
    rhs = (1, 2)[x1] * (1, 2)[y1] * C(2, z)
    bad += lhs != rhs
print(f"contraction de C_2^3 en (1,2)(x)(1,2)(x)C_2 : 16 valeurs, {bad} ecarts")

# 3. (a - d)(x)(a - d) en trois termes, a parcourant des entiers de Gauss
bad = 0
for (ar, ai) in [(1, 0), (2, 0), (1, 1), (1, -1), (3, 2), (-5, 7)]:
    a = complex(ar, ai)
    for x in range(4):
        for y in range(4):
            lhs = (a - delta(x)) * (a - delta(y))
            rhs = (a * a - a / 2) + (a / 2) * v(x) * v(y) + (1 - 2 * a) * delta(x) * delta(y)
            bad += abs(lhs - rhs) > 0      # entiers et demi-entiers : exact en flottant
print(f"(a-d)(x)(a-d) = (a^2-a/2) + (a/2) v(x)v + (1-2a) d(x)d : {bad} ecarts")
