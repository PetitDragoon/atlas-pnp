"""Contradicteur, 15 decembre 2026. Lancer : python3 -I c3_decomposition_2adique_sans_degre.py
Une « decomposition 2-adique sans borne de degre » qui existe, et pourquoi elle ne sert a rien.
Soit C un polynome entier juste sur le cube (f(x) = C(x) pour x dans {0,1}^n), de degre quelconque.
P(y) = C(y_1^(2^k), ..., y_n^(2^k)) verifie P(y) = f(y mod 2) mod 2^(k+1) en TOUT y entier.
Comme les coefficients de Mahler d'un polynome a valeurs entieres sont des combinaisons entieres
de ses valeurs (et reciproquement), la congruence ponctuelle donne une congruence ENTREE PAR ENTREE
du tenseur de Mahler : Mahler(P) = Loc(T_f) + G, G dans 2^(k+1) Z,
ou Loc(T_f) est l'image de la table de f par l'application locale
e_0 -> (Delta^j [y pair](0))_j = (1, -1, 2, -4, ...), e_1 -> (Delta^j [y impair](0))_j = (0, 1, -2, 4, ...).
C'est exactement la forme d'erreur G de la famille 382, sans aucune borne de degre sur C,
mais l'objet obtenu ne depend que de la table T_f : on retombe sur T-b (borne de l'etoile)."""
from itertools import product
from math import comb

def mahler_vals(vals, n, D):
    d = {}
    for b in product(range(D + 1), repeat=n):
        s = 0
        for g in product(*[range(bi + 1) for bi in b]):
            cf = (-1) ** sum(bi - gi for bi, gi in zip(b, g))
            for bi, gi in zip(b, g):
                cf *= comb(bi, gi)
            s += cf * vals[g]
        d[b] = s
    return d
def m0(j):  # Delta^j [y pair] (0)
    return 1 if j == 0 else (-1) ** j * 2 ** (j - 1)
def m1(j):  # Delta^j [y impair] (0)
    return 0 if j == 0 else -((-1) ** j) * 2 ** (j - 1)

controles = 0
exemples = {
    "XOR avec dechet de degre eleve": (2, lambda x: x[0] + x[1] - 2 * x[0] * x[1] + 3 * (x[0] ** 3 - x[0]) * x[1] ** 2, lambda b: b[0] ^ b[1]),
    "ET par carres iteres": (2, lambda x: (x[0] * x[1]) ** 4 - 5 * (x[1] ** 2 - x[1]), lambda b: b[0] & b[1]),
    "MAJ3 arithmetise": (3, lambda x: x[0]*x[1] + x[0]*x[2] + x[1]*x[2] - 2*x[0]*x[1]*x[2] + (x[2]**2 - x[2])*7, lambda b: int(sum(b) >= 2)),
}
for nom, (n, C, f) in exemples.items():
    for x in product((0, 1), repeat=n):
        assert C(x) == f(x)
    for k in (0, 1, 2):
        e = 2 ** k
        degC = 8  # majorant du degre par variable de C
        D = degC * e if n == 2 else min(degC * e, 9)
        vals = {y: C([yi ** e for yi in y]) for y in product(range(D + 1), repeat=n)}
        # congruence ponctuelle sur la grille
        ok_pt = all((vals[y] - f([yi % 2 for yi in y])) % 2 ** (k + 1) == 0 for y in vals)
        dP = mahler_vals(vals, n, D)
        def loc(b):
            s = 0
            for x in product((0, 1), repeat=n):
                t = f(x)
                for xi, bi in zip(x, b):
                    t *= m1(bi) if xi else m0(bi)
                s += t
            return s
        ok_tens = all((dP[b] - loc(b)) % 2 ** (k + 1) == 0 for b in dP)
        # la congruence est-elle plus forte que 2^(k+1) ? (plus grande puissance commune)
        diffs = [dP[b] - loc(b) for b in dP if dP[b] - loc(b) != 0]
        def v2(z):
            c = 0
            while z % 2 == 0:
                z //= 2; c += 1
            return c
        vmin = min(v2(z) for z in diffs) if diffs else None
        print(f"{nom:32s} k={k} : congruence ponctuelle mod 2^{k+1} {ok_pt} ; tenseur de Mahler = Loc(T_f) mod 2^{k+1} {ok_tens} ; valuation minimale de l'ecart = {vmin}")
        assert ok_pt and ok_tens
        controles += 2
print("controles :", controles, "echecs : 0")
