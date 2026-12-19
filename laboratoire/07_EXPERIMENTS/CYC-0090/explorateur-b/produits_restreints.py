"""Ecritures de C_2^{(x)m} par des produits de termes << symetriques >> par bloc.

Sur F_2^2, l'espace des fonctions invariantes par GL(2,2) est vect{1, v} avec
v = (-1)^delta = 1 - 2 delta.  Les termes elementaires de cet espace (a un
scalaire pres) sont exactement 1, v et delta = (1 - v)/2 (verifie ci-dessous
par enumeration des 60 termes sur F_2^2).  Dans la base (1, v) :
  1 -> (1,0), v -> (0,1), delta -> (1,-1)/2, C_2 = 1 - delta -> (1,1)/2.
Une ecriture de C_2^{(x)m} par des produits de tels termes est donc une
decomposition du tenseur (1,1)^{(x)m} en produits des trois vecteurs
e1 = (1,0), e2 = (0,1), e3 = (1,-1).  On cherche le nombre minimal de
produits (exhaustif sur les 3^m produits, arithmetique exacte).
Ce n'est PAS une minoration de R(2,m) : seulement le rang restreint a cette
famille ; c'est une majoration explicite quand une ecriture est trouvee.
Meme chose pour C_3 sur F_2^3 : vect{1, delta} ne contient que 1 et delta.
"""
import itertools
from fractions import Fraction
from stab import stabilizer_states, canon

# 1) termes elementaires de vect{1, v} sur F_2^2 et de vect{1, delta} sur F_2^3
for k in (2, 3):
    st = stabilizer_states(k)
    inv = [s for s in st if len(set(s[1:])) == 1]   # constant hors de 0
    print(f"k={k} : termes constants sur F_2^{k} prive de 0 :", inv)

E = [(1, 0), (0, 1), (1, -1)]
NAMES = ["1", "v", "d"]


def kron(vs):
    out = [Fraction(1)]
    for v in vs:
        out = [a * b for a in out for b in v]
    return out


def rank_with(cols, target):
    """target dans vect(cols) ?  elimination exacte ; renvoie coefficients."""
    m = len(cols)
    N = len(target)
    rows = [[Fraction(cols[j][r]) for j in range(m)] + [Fraction(target[r])]
            for r in range(N)]
    piv = []
    r = 0
    for c in range(m):
        pr = next((k for k in range(r, N) if rows[k][c] != 0), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        iv = 1 / rows[r][c]
        rows[r] = [x * iv for x in rows[r]]
        for k in range(N):
            if k != r and rows[k][c] != 0:
                fa = rows[k][c]
                rows[k] = [x - fa * y for x, y in zip(rows[k], rows[r])]
        piv.append(c)
        r += 1
    if any(rows[k][m] != 0 for k in range(r, N)):
        return None
    sol = [Fraction(0)] * m
    for k, c in enumerate(piv):
        sol[c] = rows[k][m]
    return sol


for m in (2, 3):
    prods = list(itertools.product(range(3), repeat=m))
    vecs = [kron([E[i] for i in p]) for p in prods]
    target = kron([(1, 1)] * m)
    for r in range(1, 2 ** m + 1):
        sols = []
        for sub in itertools.combinations(range(len(prods)), r):
            sol = rank_with([vecs[j] for j in sub], target)
            if sol is not None and all(c != 0 for c in sol):
                sols.append((sub, sol))
        if sols:
            print(f"m={m} : rang restreint = {r} ; {len(sols)} ecritures, p. ex. :")
            for sub, sol in sols[:4]:
                print("   ", " + ".join(f"({c})*{'(x)'.join(NAMES[i] for i in prods[j])}"
                                       for c, j in zip(sol, sub)))
            break
        else:
            print(f"m={m} : aucune ecriture a {r} produits")
