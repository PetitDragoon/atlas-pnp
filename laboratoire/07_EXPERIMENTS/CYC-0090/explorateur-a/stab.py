"""Termes élémentaires (états stabilisateurs non normalisés) sur F_2^n.

Un terme est stocké, à un scalaire près, comme un tuple de longueur 2^n
d'exposants : -1 pour la valeur 0, e in {0,1,2,3} pour la valeur i^e.
Normalisation : la première valeur non nulle vaut 1 (exposant 0).
Le point x de F_2^n est l'entier sum x_j 2^j.

Énumération : pour chaque sous-espace affine A = x0 + vect(b_1..b_k)
(base échelonnée réduite, x0 nul sur les pivots), toutes les fonctions
t -> i^{l(t)} (-1)^{q(t)} avec l linéaire en t et q quadratique sans
constante (partie linéaire r, termes croisés).  C'est l'ensemble des
1_A i^{l(x)} (-1)^{q(x)} de l'énoncé, à un scalaire près (voir le rapport,
section Dérivation, lemme 0).
"""
from itertools import product, combinations

P = 1000000009            # premier, P = 1 mod 4
I = None                  # racine carrée de -1 mod P
for g in range(2, 100):
    c = pow(g, (P - 1) // 4, P)
    if c * c % P == P - 1:
        I = c
        break
UNITS = [1, I, P - 1, P - I]   # i^0, i^1, i^2, i^3 mod P


def rref_subspaces(n, k):
    """Toutes les bases échelonnées réduites de sous-espaces de dim k de F_2^n.
    Renvoie des couples (base, pivots) ; base = liste d'entiers."""
    out = []
    for piv in combinations(range(n), k):
        # positions libres de la ligne j : bits > piv[j] qui ne sont pas des pivots
        free = []
        for j in range(k):
            free.append([b for b in range(piv[j] + 1, n) if b not in piv])
        sizes = [len(f) for f in free]
        for choice in product(*[range(1 << s) for s in sizes]):
            basis = []
            for j in range(k):
                v = 1 << piv[j]
                for t, b in enumerate(free[j]):
                    if (choice[j] >> t) & 1:
                        v |= 1 << b
                basis.append(v)
            out.append((basis, piv))
    return out


def stabilizer_states(n):
    """Liste de tous les termes élémentaires sur F_2^n, à un scalaire près."""
    N = 1 << n
    seen = set()
    states = []
    for k in range(n + 1):
        for basis, piv in rref_subspaces(n, k):
            nonpiv = [b for b in range(n) if b not in piv]
            for off in range(1 << len(nonpiv)):
                x0 = 0
                for t, b in enumerate(nonpiv):
                    if (off >> t) & 1:
                        x0 |= 1 << b
                # points de A indexés par t
                pts = []
                for t in range(1 << k):
                    x = x0
                    for j in range(k):
                        if (t >> j) & 1:
                            x ^= basis[j]
                    pts.append(x)
                pairs = list(combinations(range(k), 2))
                for lmask in range(1 << k):
                    for rmask in range(1 << k):
                        for cmask in range(1 << len(pairs)):
                            vec = [-1] * N
                            for t in range(1 << k):
                                l = bin(t & lmask).count("1") & 1
                                q = bin(t & rmask).count("1")
                                for c, (a, b) in enumerate(pairs):
                                    if (cmask >> c) & 1 and (t >> a) & 1 and (t >> b) & 1:
                                        q += 1
                                vec[pts[t]] = (l + 2 * (q & 1)) & 3
                            key = normalize(vec)
                            if key not in seen:
                                seen.add(key)
                                states.append(key)
    return states


def normalize(vec):
    for e in vec:
        if e >= 0:
            s = e
            break
    return tuple(-1 if e < 0 else (e - s) & 3 for e in vec)


def count_formula(n):
    tot = 1 << n
    for j in range(1, n + 1):
        tot *= (1 << j) + 1
    return tot


def to_modp(st):
    return [0 if e < 0 else UNITS[e] for e in st]


def to_gauss(st):
    """Valeurs exactes dans Z[i], sous forme de couples (re, im)."""
    tab = {-1: (0, 0), 0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
    return [tab[e] for e in st]


def gauss_to_modp(v):
    return [(a + b * I) % P for (a, b) in v]


if __name__ == "__main__":
    for n in range(1, 5):
        S = stabilizer_states(n)
        print(n, len(S), count_formula(n), len(S) == count_formula(n))
