"""CYC-0098 · explorateur A : le « calcul des discriminants mixtes » (d-calcul).

Pour M = X Y = sum_a U_a (U_a = x_{.,a} y_{a,.}, de rang un) et S ⊆ [n], on note
d_S = det((YX)_{S,S}) le discriminant mixte des U_a, a ∈ S (d_∅ = 1).
Relation (S, j), démontrée dans le rapport (lemme 2) : pour s = |S|, j >= 1,
    P_{S,j} = sum_{T ⊆ [n]∖S, |T| = j} d_{S∪T} - C(N - s, j) d_S  ∈  J,
avec des produits g·f de degré <= 2(s + j).

Le d-calcul au cran K : inconnues formelles z_S (|S| <= K), relations (S, j) avec
s + j <= K, et z_∅ = 1. S'il est incompatible, une combinaison des P_{S,j} vaut une
constante non nulle : c'est un certificat de degré <= 2K (théorème A du rapport).

Usage : python3 -I dcalc.py p n [N] [Kmax]
  affiche, pour K = 1..Kmax, « compatible » ou « certificat » (incompatible).
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebre import Elim, binom


def sous_ensembles(n, K):
    res = []
    for s in range(K + 1):
        for c in combinations(range(n), s):
            m = 0
            for a in c:
                m |= 1 << a
            res.append(m)
    return res


def relations(p, n, N, K):
    """Liste de (S, j, dict variable -> coefficient)."""
    rels = []
    for S in sous_ensembles(n, K - 1):
        s = bin(S).count("1")
        comp = [a for a in range(n) if not (S >> a) & 1]
        for j in range(1, K - s + 1):
            row = {}
            for T in combinations(comp, j):
                m = S
                for a in T:
                    m |= 1 << a
                row[m] = (row.get(m, 0) + 1) % p
            c = binom(N - s, j) % p
            row[S] = (row.get(S, 0) - c) % p
            row = {k: v for k, v in row.items() if v}
            rels.append((S, j, row))
    return rels


def certificat(p, n, N, K):
    """Cherche lambda avec sum lambda_r P_r = constante non nulle (formellement).
    Renvoie (liste de (S, j, lambda), constante) ou None."""
    rels = relations(p, n, N, K)
    nr = len(rels)
    vars_ = sous_ensembles(n, K)
    # lignes : une par variable S ; colonnes : relations ; second membre : [S = 0]
    lignes = {S: {} for S in vars_}
    for r, (_, _, row) in enumerate(rels):
        for S, c in row.items():
            lignes[S][r] = c
    E = Elim(p, nr)
    # ordre : grands ensembles d'abord
    for S in sorted(vars_, key=lambda m: -bin(m).count("1")):
        row = dict(lignes[S])
        if S == 0:
            row[nr] = 1
        if not E.ajoute(row):
            return None
    x = E.solution()
    lam = [(rels[r][0], rels[r][1], v) for r, v in x.items()]
    return lam, rels


def verifie_formel(p, n, N, lam):
    """Recalcule sum lambda P_{S,j} formellement : doit valoir {∅: c} avec c != 0."""
    tot = {}
    for S, j, l in lam:
        s = bin(S).count("1")
        comp = [a for a in range(n) if not (S >> a) & 1]
        for T in combinations(comp, j):
            m = S
            for a in T:
                m |= 1 << a
            tot[m] = (tot.get(m, 0) + l) % p
        tot[S] = (tot.get(S, 0) - l * binom(N - s, j)) % p
    tot = {k: v for k, v in tot.items() if v}
    return tot


def seuil(p, n, N=None, Kmax=None):
    N = n + 1 if N is None else N
    Kmax = n if Kmax is None else Kmax
    for K in range(1, Kmax + 1):
        res = certificat(p, n, N, K)
        if res is not None:
            lam, _ = res
            tot = verifie_formel(p, n, N, lam)
            assert list(tot) == [0] and tot[0] != 0, tot
            return K, lam, tot[0]
    return None, None, None


if __name__ == "__main__":
    p, n = int(sys.argv[1]), int(sys.argv[2])
    N = int(sys.argv[3]) if len(sys.argv) > 3 else n + 1
    Kmax = int(sys.argv[4]) if len(sys.argv) > 4 else n
    K, lam, c = seuil(p, n, N, Kmax)
    if K is None:
        print(f"p={p} n={n} N={N} : d-calcul compatible jusqu'au cran {Kmax}")
    else:
        print(f"p={p} n={n} N={N} : certificat au cran K={K} (degré 2K={2*K}), "
              f"{len(lam)} relations, constante {c}")
