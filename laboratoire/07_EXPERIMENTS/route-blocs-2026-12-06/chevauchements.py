#!/usr/bin/env python3
"""Contrôles exacts de la lecture du 8 décembre 2026 (Koch 2023, Vollmeier 2025, Ryan 2026).

Lead de la route « Recombiner les blocs ». Aucune dépendance, arithmétique exacte.

1. Les trois cas de rang 3 relevés par CYC-0090 pour deux clauses qui se
   chevauchent ont une écriture à trois termes faite d'indicatrices de
   sous-espaces affines seulement (aucune phase).
2. L'inclusion-exclusion restreinte aux ensembles de clauses violables
   ensemble redonne le compte exact (contrôle sur des 3-CNF aléatoires).
3. Lecture des décompositions (D4) de Koch 2023 et (67) à (71) de Vollmeier
   2025 : l'état « étoile » (2, 1), puissance m, est une combinaison de m + 1
   puissances de directions stabilisatrices à un qubit, pour m ≤ 5.
"""
from fractions import Fraction as F
from itertools import product, combinations
import random


# ---------- 1. Identités affines pour deux clauses qui se chevauchent ----------

def ind(cond):
    return 1 if cond else 0


def controle_identites():
    ok = True
    # (a) une variable commune de signes opposés : (x ou a ou b)(non x ou c ou d)
    for x, a, b, c, d in product((0, 1), repeat=5):
        f = ind(x or a or b) * ind((not x) or c or d)
        g = 1 - ind(x == 0 and a == 0 and b == 0) - ind(x == 1 and c == 0 and d == 0)
        ok &= (f == g)
    # (b) deux variables communes de même signe : (x ou y ou a)(x ou y ou b)
    for x, y, a, b in product((0, 1), repeat=4):
        f = ind(x or y or a) * ind(x or y or b)
        g = 1 - ind(x == 0 and y == 0) + ind(x == 0 and y == 0 and a == 1 and b == 1)
        ok &= (f == g)
    # (c) ternaire et binaire, une variable commune de même signe : (x ou a ou b)(x ou c)
    for x, a, b, c in product((0, 1), repeat=4):
        f = ind(x or a or b) * ind(x or c)
        g = 1 - ind(x == 0 and c == 0) - ind(x == 0 and c == 1 and a == 0 and b == 0)
        ok &= (f == g)
    return ok


# ---------- 2. Inclusion-exclusion sur les ensembles violables ensemble ----------

def compte_direct(n, clauses):
    total = 0
    for v in product((0, 1), repeat=n):
        if all(any(v[i] == s for i, s in cl) for cl in clauses):
            total += 1
    return total


def compte_violables(n, clauses):
    """Somme sur les ensembles S de clauses violables ensemble de (-1)^|S| 2^(n - variables fixées).

    Une clause est violée quand chacun de ses littéraux (i, s) a v[i] = 1 - s.
    Renvoie le compte et le nombre de termes non nuls.
    """
    total, termes = 0, 0
    m = len(clauses)
    for k in range(m + 1):
        for S in combinations(range(m), k):
            fixe, coherent = {}, True
            for j in S:
                for i, s in clauses[j]:
                    if fixe.setdefault(i, 1 - s) != 1 - s:
                        coherent = False
            if coherent:
                termes += 1
                total += (-1) ** k * 2 ** (n - len(fixe))
    return total, termes


def controle_inclusion_exclusion(essais=200, graine=20261208):
    rng = random.Random(graine)
    ok, somme_termes, somme_max = True, 0, 0
    for _ in range(essais):
        n = rng.randint(4, 9)
        m = rng.randint(2, 9)
        clauses = []
        for _ in range(m):
            vs = rng.sample(range(n), 3)
            clauses.append(tuple((i, rng.randint(0, 1)) for i in vs))
        c1 = compte_direct(n, clauses)
        c2, t = compte_violables(n, clauses)
        ok &= (c1 == c2)
        somme_termes += t
        somme_max += 2 ** m
    return ok, somme_termes, somme_max


# ---------- 3. Puissances de l'état étoile (2, 1) ----------
# Nombres de ℚ(i) : couples (réel, imaginaire) de fractions.

def cmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def csub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def cinv(u):
    d = u[0] * u[0] + u[1] * u[1]
    return (u[0] / d, -u[1] / d)


def cpow(u, k):
    r = (F(1), F(0))
    for _ in range(k):
        r = cmul(r, u)
    return r


ZERO, UN, I = (F(0), F(0)), (F(1), F(0)), (F(0), F(1))
DIRECTIONS = [  # les six directions stabilisatrices d'un qubit, (a, b)
    ("(1, 1)", UN, UN),
    ("(1, -1)", UN, (F(-1), F(0))),
    ("(1, 0)", UN, ZERO),
    ("(0, 1)", ZERO, UN),
    ("(1, i)", UN, I),
    ("(1, -i)", UN, (F(0), F(-1))),
]


def puissance_symetrique(a, b, m):
    """(a, b) puissance tensorielle m, lue par poids : entrée a^(m-w) b^w."""
    return [cmul(cpow(a, m - w), cpow(b, w)) for w in range(m + 1)]


def resoudre(colonnes, cible):
    """Résout Σ c_j colonnes[j] = cible sur ℚ(i), matrice carrée ; None si singulière."""
    n = len(cible)
    M = [[colonnes[j][i] for j in range(n)] + [cible[i]] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != ZERO), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = cinv(M[col][col])
        M[col] = [cmul(x, inv) for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != ZERO:
                fac = M[r][col]
                M[r] = [csub(x, cmul(fac, y)) for x, y in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]


def ecrire(c):
    re, im = c
    if im == 0:
        return str(re)
    return f"({re} + {im}i)"


def controle_etoiles():
    lignes = []
    deux = (F(2), F(0))
    for m in range(1, 6):
        cible = puissance_symetrique(deux, UN, m)
        dirs = DIRECTIONS[: m + 1]
        cols = [puissance_symetrique(a, b, m) for _, a, b in dirs]
        sol = resoudre(cols, cible)
        if sol is None:
            lignes.append(f"m = {m} : système singulier")
            continue
        # revérification entrée par entrée
        ok = True
        for w in range(m + 1):
            s = ZERO
            for cj, col in zip(sol, cols):
                p = cmul(cj, col[w])
                s = (s[0] + p[0], s[1] + p[1])
            ok &= (s == cible[w])
        detail = " ; ".join(f"{ecrire(cj)}·{nom}^⊗{m}" for cj, (nom, _, _) in zip(sol, dirs))
        lignes.append(f"m = {m} : {m + 1} termes, identité vérifiée : {ok} — {detail}")
    return lignes


if __name__ == "__main__":
    print("1. Deux clauses qui se chevauchent : écritures à trois indicatrices affines")
    print("   (a) signes opposés, (b) deux variables communes, (c) ternaire et binaire :", controle_identites())
    ok, t, tmax = controle_inclusion_exclusion()
    print("2. Inclusion-exclusion sur les ensembles violables ensemble, 200 formules à trois littéraux")
    print("   comptes égaux au compte direct :", ok)
    print(f"   termes non nuls : {t} sur {tmax} (somme des 2^m)")
    print("3. Puissances de l'état étoile (2, 1) en m + 1 termes produits")
    for ligne in controle_etoiles():
        print("   " + ligne)
