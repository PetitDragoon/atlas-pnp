"""Contradicteur, 15 decembre 2026. Bibliotheque standard ; lancer : python3 -I c1_idempotents_et_mahler.py
1. Idempotent ponctuel : phi(y) = y^(2^q) verifie phi^2 - phi = 0 mod 2^(q+1) en tout entier y,
   sans etre constant modulo 2^q. Le lemme des idempotents ne vaut que coefficient par coefficient.
2. Base de Mahler (binomiaux C(x,k)) : pour un polynome entier P de degre quelconque,
   (a) le coefficient d_beta est divisible par prod beta_i! ;
   (b) la partie beta dans {0,1}^n est exactement le representant multilineaire (Mobius des valeurs sur le cube) ;
   (c) P ∈ I (nul sur le cube) <=> d_beta = 0 pour beta dans {0,1}^n.
   Le passage monomes -> Mahler est une application locale entiere unimodulaire (triangulaire) par variable."""
from itertools import product
from math import comb, factorial
import random

controles = 0
# 1. idempotent ponctuel
for q in range(1, 7):
    m = 2 ** (q + 1)
    for y in range(-300, 301):
        v = y ** (2 ** q)
        assert (v * v - v) % m == 0
        controles += 1
    assert (0 ** (2 ** q)) % 2 ** q == 0 and (1 ** (2 ** q)) % 2 ** q == 1
print("1. y^(2^q) : phi^2 - phi = 0 mod 2^(q+1) en 601 entiers, q = 1..6 ; phi(0)=0, phi(1)=1 (non constant)")
# formellement, y^(2^q) n'est pas idempotent : (y^(2^q))^2 - y^(2^q) a des coefficients +-1
print("   formellement : (y^2)^2 - y^2 = y^4 - y^2, coefficients +-1, non divisibles par 2")

# 2. Mahler en n = 3 variables
random.seed(15122026)
n, D = 3, 6
def evalP(P, x):
    s = 0
    for a, c in P.items():
        t = c
        for xi, ai in zip(x, a):
            t *= xi ** ai
        s += t
    return s
def mahler(P, n, D):
    # d_beta = Delta^beta P (0) = sum_{gamma <= beta} (-1)^{|beta-gamma|} prod C(beta_i, gamma_i) P(gamma)
    vals = {g: evalP(P, g) for g in product(range(D + 1), repeat=n)}
    d = {}
    for b in product(range(D + 1), repeat=n):
        s = 0
        for g in product(*[range(bi + 1) for bi in b]):
            sg = (-1) ** sum(bi - gi for bi, gi in zip(b, g))
            cf = 1
            for bi, gi in zip(b, g):
                cf *= comb(bi, gi)
            s += sg * cf * vals[g]
        d[b] = s
    return d
for essai in range(30):
    P = {a: random.randint(-9, 9) for a in product(range(D + 1), repeat=n) if random.random() < 0.3}
    d = mahler(P, n, D)
    for b, v in d.items():
        f = 1
        for bi in b:
            f *= factorial(bi)
        assert v % f == 0
        controles += 1
    # (b) partie {0,1} = Mobius des valeurs sur le cube
    for b in product((0, 1), repeat=n):
        mob = sum((-1) ** sum(bi - gi for bi, gi in zip(b, g)) * evalP(P, g)
                  for g in product(*[range(bi + 1) for bi in b]))
        assert mob == d[b]
        controles += 1
# (c) un element de I : x1^5 x2 - x1 x2 + 7 x3 (x3^2 - x3) est nul sur le cube
P = {(5, 1, 0): 1, (1, 1, 0): -1, (0, 0, 3): 7, (0, 0, 2): -7}
d = mahler(P, n, D)
assert all(d[b] == 0 for b in product((0, 1), repeat=n))
assert any(v != 0 for v in d.values())
controles += 1
# valuation 2-adique de beta! : seuls les beta de "poids 2-adique" < q comptent modulo 2^q
def v2(k):
    c = 0
    while k % 2 == 0 and k:
        k //= 2; c += 1
    return c
print("2. Mahler : divisibilite par prod beta_i!, partie {0,1} = representant multilineaire, I = composantes hors {0,1} :",
      "ok sur 30 polynomes aleatoires de degre <= 6 par variable")
print("   v2(k!) pour k = 0..12 :", [v2(factorial(k)) for k in range(13)])
print("controles :", controles, "echecs : 0")
