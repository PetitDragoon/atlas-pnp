"""CYC-0082, explorateur A : noyau indépendant pour le cas nº 16.

Écrit pour ce cycle, sans reprendre cas16.py ni les scripts du jet. Conventions :
- un point x de {0,1}^n est un entier, le bit i (poids 2^i) est la coordonnée i ;
- f est une liste de 2^n bits ;
- pliage par le bit de poids fort : les variables SAT sont les points 1 <= x < 2^(n-1),
  f(x) pour x >= 2^(n-1) vaut 1 - f(~x) ; f(0) = 0 (idempotence), donc f(1...1) = 1.

Une symétrie : pour toute application c : [n] -> A, les cinq lignes R_j (bit i de R_j = j-ième
lettre de c(i)) ne sont pas toutes envoyées sur 0.
"""
import itertools
from fractions import Fraction
from math import comb, factorial

A = ("00111", "01011", "01100", "01101", "10001", "10010")
# LETTRE[a][j] : j-ième lettre (j = 0..4) du mot a
LETTRE = [[int(w[j]) for j in range(5)] for w in A]


def lignes_de(c, n):
    """Les cinq lignes (entiers) de la matrice dont la colonne i est A[c[i]]."""
    r = [0] * 5
    for i, a in enumerate(c):
        for j in range(5):
            if LETTRE[a][j]:
                r[j] |= 1 << i
    return r


def toutes_les_lignes(n):
    """Génère les 6^n quintuplets de lignes, par une récursion incrémentale."""
    pile = [(0, (0, 0, 0, 0, 0))]
    while pile:
        i, r = pile.pop()
        if i == n:
            yield r
            continue
        b = 1 << i
        for a in range(6):
            L = LETTRE[a]
            pile.append((i + 1, tuple(r[j] | (b if L[j] else 0) for j in range(5))))


def est_symetrie(f, n):
    """Contrôle direct, sans solveur : aucune matrice à colonnes dans A ne donne cinq zéros.
    Vérifie aussi le pliage et l'idempotence."""
    plein = (1 << n) - 1
    if f[0] != 0 or f[plein] != 1:
        return False
    if any(f[x] + f[plein ^ x] != 1 for x in range(1 << n)):
        return False
    # recherche en profondeur, élague dès qu'une ligne partielle ne peut plus... (pas d'élagage
    # sûr : on parcourt les 6^n feuilles)
    for r in toutes_les_lignes(n):
        if not (f[r[0]] or f[r[1]] or f[r[2]] or f[r[3]] or f[r[4]]):
            return False
    return True


# ---------- codage SAT ----------

def litteral(x, n):
    """Littéral DIMACS de « f(x) = 1 » ; True si toujours vrai, False si toujours faux."""
    moitie = 1 << (n - 1)
    plein = (1 << n) - 1
    if x == 0:
        return False
    if x == plein:
        return True
    if x < moitie:
        return x
    return -(plein ^ x)


def clauses_symetrie(n):
    """Clauses « f(R_1) ou ... ou f(R_5) » dédupliquées, variables 1 .. 2^(n-1)-1."""
    vues = set()
    for r in toutes_les_lignes(n):
        lits = set()
        vraie = False
        for x in r:
            l = litteral(x, n)
            if l is True:
                vraie = True
                break
            if l is not False:
                lits.add(l)
        if vraie:
            continue
        if any(-l in lits for l in lits):
            continue
        vues.add(frozenset(lits))
    return [sorted(c) for c in vues]


def valeurs_depuis_modele(vrais, n):
    """f complète (liste de bits) depuis l'ensemble des variables vraies."""
    moitie = 1 << (n - 1)
    plein = (1 << n) - 1
    f = [0] * (1 << n)
    for x in range(1, moitie):
        f[x] = 1 if x in vrais else 0
    for x in range(moitie, 1 << n):
        f[x] = 1 - f[plein ^ x]
    f[0] = 0
    f[plein] = 1
    return f


# ---------- influences ----------

def pivots(f, n, i):
    """Liste des poids |y| (y sur les n-1 autres coordonnées) des arêtes de direction i où f change."""
    b = 1 << i
    res = []
    for x in range(1 << n):
        if not x & b and f[x] != f[x | b]:
            res.append(bin(x).count("1"))
    return res


def influence_p(f, n, i, p):
    """Influence biaisée Inf^(p)_i (p flottant ou Fraction)."""
    s = 0
    for k in pivots(f, n, i):
        s += p ** k * (1 - p) ** (n - 1 - k)
    return s


def influence_shapley(f, n, i):
    """Valeur de Shapley exacte : intégrale sur p de Inf^(p)_i (formule d'Owen),
    via int_0^1 p^k (1-p)^(m-k) dp = k!(m-k)!/(m+1)!, m = n-1."""
    m = n - 1
    s = Fraction(0)
    for k in pivots(f, n, i):
        s += Fraction(factorial(k) * factorial(m - k), factorial(m + 1))
    return s


def influences(f, n, p=None):
    if p is None:
        return [influence_shapley(f, n, i) for i in range(n)]
    return [influence_p(f, n, i, p) for i in range(n)]


def est_unate(f, n):
    """Chaque coordonnée est croissante ou décroissante. Renvoie (booléen, liste des coordonnées mixtes)."""
    mixtes = []
    for i in range(n):
        b = 1 << i
        monte = descend = False
        for x in range(1 << n):
            if not x & b:
                if f[x] < f[x | b]:
                    monte = True
                elif f[x] > f[x | b]:
                    descend = True
        if monte and descend:
            mixtes.append(i)
    return (not mixtes, mixtes)


def majorite(n):
    return [1 if bin(x).count("1") * 2 > n else 0 for x in range(1 << n)]


def table(f, n):
    """Ensemble des points de valeur 1, écrits x_1 ... x_n (coordonnée 0 à gauche)."""
    return [format(x, f"0{n}b")[::-1] for x in range(1 << n) if f[x]]
