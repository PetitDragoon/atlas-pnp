"""Contractions à un bit de C_k (k = 2, 3) : phi_s = sum_a s(a) C_k(x, a),
s terme élémentaire sur les k-1 autres bits ; phi_s = (S - s(0), S).
On écrit phi = (1, alpha) et on range les alpha non élémentaires en classes
sous le groupe de Clifford à un bit (groupe octaédral, 24 éléments)."""
from fractions import Fraction as F
from stab import stabilizer_states, to_gauss
from test_clifford import orbit


def gdiv(a, b):
    n = b[0] * b[0] + b[1] * b[1]
    return (F(a[0] * b[0] + a[1] * b[1], n), F(a[1] * b[0] - a[0] * b[1], n))


for k in (2, 3):
    alphas = set()
    for s in stabilizer_states(k - 1):
        g = to_gauss(s)
        S = (sum(x[0] for x in g), sum(x[1] for x in g))
        p0 = (S[0] - g[0][0], S[1] - g[0][1])
        alphas.add("inf" if p0 == (0, 0) else gdiv(S, p0))
    O0 = orbit((F(0), F(0)))
    ns = [a for a in alphas if a not in O0]
    classes = []
    for a in ns:
        if not any(a in c for c in classes):
            classes.append(orbit(a))
    print(f"k = {k} : {len(alphas)} valeurs de alpha, {len(ns)} non élémentaires, {len(classes)} classes de Clifford")
    for c in classes:
        mem = sorted((a for a in ns if a in c), key=str)
        show = [(f"{a[0]}+{a[1]}i" if a[1] > 0 else f"{a[0]}{a[1]}i") if a[1] else str(a[0]) for a in mem]
        print(f"   classe : valeurs obtenues {show} ; contient 2 : {(F(2), F(0)) in c} ; contient 1+i : {(F(1), F(1)) in c}")
