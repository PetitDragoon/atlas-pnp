"""CYC-0093, explorateur B : outils communs (bibliothèque standard seulement).

Calculs exacts en entiers et en fractions quand c'est possible.
"""
from fractions import Fraction
from itertools import product, combinations, permutations
from math import comb, exp, log, sqrt, ceil, floor
import random


def dist(x, y):
    """Distance de Hamming entre deux horaires (tuples)."""
    return sum(1 for a, b in zip(x, y) if a != b)


def rho2(m, R):
    """rho_2(m, R) = P[Bin(2m, 1/2) >= m + R], en fraction exacte."""
    if R <= 0:
        return Fraction(sum(comb(2 * m, k) for k in range(max(0, m + R), 2 * m + 1)), 4 ** m)
    if m + R > 2 * m:
        return Fraction(0)
    return Fraction(sum(comb(2 * m, k) for k in range(m + R, 2 * m + 1)), 4 ** m)


def rho_pi(m, R, pi):
    """P[S >= R], S somme de m variables valant +1, -1 avec proba pi chacune, 0 sinon.
    pi est une Fraction. Calcul exact par convolution."""
    loi = {0: Fraction(1)}
    for _ in range(m):
        nouv = {}
        for v, p in loi.items():
            for dv, q in ((1, pi), (-1, pi), (0, 1 - 2 * pi)):
                if q:
                    nouv[v + dv] = nouv.get(v + dv, 0) + p * q
        loi = nouv
    return sum((p for v, p in loi.items() if v >= R), Fraction(0))


def pi_equilibre(r):
    """Probabilité d'un écart +1 à une position où a et d diffèrent,
    quand xi_t est une partie uniforme de taille floor(r/2)."""
    k = r // 2
    return Fraction(k * (r - k), r * (r - 1))


def arcs(X, R):
    """Arcs u -> w (u != w) quand dist(d_u, a_w) <= R - 1. X liste de couples (a, d)."""
    n = len(X)
    A = [[False] * n for _ in range(n)]
    for i, (a, d) in enumerate(X):
        for j, (b, e) in enumerate(X):
            if i != j and dist(d, b) <= R - 1:
                A[i][j] = True
    return A


def Bprime(X, R):
    return [i for i, (a, d) in enumerate(X) if dist(a, d) >= R]


def est_acyclique(S, A):
    """Le sous-graphe induit sur S est-il sans cycle orienté ?"""
    S = list(S)
    reste = set(S)
    while reste:
        puits = [u for u in reste if not any(A[u][w] for w in reste if w != u)]
        if not puits:
            return False
        for u in puits:
            reste.discard(u)
    return True


def max_acyclique(X, R, limite=22):
    """Plus grand U inclus dans B' induisant un graphe sans cycle (recherche exhaustive).
    Minorant de c_X(R) sur tout corps."""
    B = Bprime(X, R)
    A = arcs(X, R)
    if len(B) > limite:
        return None
    meilleur = 0
    # recherche par taille décroissante
    for k in range(len(B), 0, -1):
        for S in combinations(B, k):
            if est_acyclique(S, A):
                return k
    return 0


def min_couverture_cliques(X, R, limite=14):
    """Plus petit nombre de cliques bidirigées couvrant B' (exhaustif) : majorant de c_X(R)
    sur tout corps (proposition 8 du cycle 89, dont la preuve vaut pour tout X)."""
    B = Bprime(X, R)
    A = arcs(X, R)
    if len(B) > limite:
        return None
    if not B:
        return 0
    meilleur = [len(B)]

    def rec(restants, nb):
        if nb >= meilleur[0]:
            return
        if not restants:
            meilleur[0] = nb
            return
        u = restants[0]
        autres = restants[1:]
        # cliques contenant u, choisies parmi les voisins bidirigés
        voisins = [w for w in autres if A[u][w] and A[w][u]]
        # énumérer les sous-ensembles cliques de voisins (petite taille)
        def cliques(cands, courant):
            yield courant
            for idx, w in enumerate(cands):
                if all(A[w][z] and A[z][w] for z in courant):
                    yield from cliques(cands[idx + 1:], courant + [w])
        for C in cliques(voisins, []):
            rec([w for w in autres if w not in C], nb + 1)

    rec(B, 0)
    return meilleur[0]


def rang_rationnel(Mat):
    """Rang exact d'une matrice de Fractions (élimination de Gauss)."""
    M = [list(map(Fraction, ligne)) for ligne in Mat]
    rang = 0
    nlig = len(M)
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = None
        for i in range(rang, nlig):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rang], M[piv] = M[piv], M[rang]
        for i in range(nlig):
            if i != rang and M[i][c] != 0:
                f = M[i][c] / M[rang][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rang])]
        rang += 1
    return rang


def compte_potentiel(X, phi, R):
    return sum(1 for (a, d) in X if phi(d) - phi(a) >= R)
