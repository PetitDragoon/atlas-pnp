"""Sondage du lead de la route « blocs » (6 décembre 2026) : compter « système XOR + t clauses binaires »
avec trois termes par paire de clauses au lieu de quatre. Bibliothèque standard, entiers exacts, graine fixée.

Identité contrôlée. Pour une clause binaire, notons d l'indicatrice « la clause est fausse » (ses deux littéraux
sont faux : c'est un sous-espace affine) et v = 1 - 2d = (-1)^d (phase quadratique). L'indicatrice de la clause
vaut 1 - d = (1 + v)/2. Pour deux clauses :
    (1 - d1)(1 - d2) = 1/2 - d1 d2 + (1/2) v1 v2.
Chaque terme est soit une constante, soit l'indicatrice d'un sous-espace affine, soit une phase quadratique :
sa somme sur les solutions d'un système XOR se calcule en temps polynomial (somme de caractère quadratique).
"""
import random, itertools, json, sys
from fractions import Fraction

# ---------- somme exacte de (-1)^Q(z) sur F_2^N, Q quadratique : élimination, temps polynomial
def somme_quadratique(N, quad, lin, c):
    """quad : dict i -> set(j) symétrique (termes z_i z_j, i != j) ; lin : liste de bits ; c : bit."""
    quad = {i: set(quad.get(i, ())) for i in range(N)}
    lin = list(lin); vivants = set(range(N)); facteur = 1
    while vivants:
        i = next(iter(vivants))
        if not quad[i]:
            if lin[i]:
                return 0
            facteur *= 2; vivants.discard(i); continue
        j = next(iter(quad[i]))
        K = quad[i] - {j}; e0 = lin[i]
        # retirer i
        for k in quad[i]:
            quad[k].discard(i)
        quad[i] = set(); vivants.discard(i)
        # substituer z_j = e0 + somme_{k dans K} z_k dans le reste
        voisins_j = set(quad[j])
        for m in voisins_j:
            quad[m].discard(j)
        quad[j] = set(); vivants.discard(j)
        if lin[j]:
            c ^= e0
            for k in K:
                lin[k] ^= 1
        for m in voisins_j:
            if e0:
                lin[m] ^= 1
            for k in K:
                if k == m:
                    lin[m] ^= 1
                elif k in quad[m]:
                    quad[m].discard(k); quad[k].discard(m)
                else:
                    quad[m].add(k); quad[k].add(m)
        facteur *= 2
    return -facteur if c else facteur

def somme_brute(N, quad, lin, c):
    s = 0
    for z in range(1 << N):
        q = c
        for i in range(N):
            if (z >> i) & 1:
                q ^= lin[i]
                for j in quad.get(i, ()):
                    if j > i and (z >> j) & 1:
                        q ^= 1
        s += -1 if q else 1
    return s

# ---------- instance : n variables, équations XOR (masque, second membre), clauses binaires ((var, signe), (var, signe))
def lit_faux(l):           # contrainte affine « le littéral est faux » : x_var = 1 - signe
    v, s = l
    return (1 << v, 0 if s else 1)

def compte_brut(n, xors, clauses):
    tot = 0
    for x in range(1 << n):
        if any(bin(x & m).count("1") % 2 != b for m, b in xors):
            continue
        if all(any(((x >> v) & 1) == s for v, s in cl) for cl in clauses):
            tot += 1
    return tot

def terme(n, contraintes, phases):
    """Somme sur x de [contraintes affines] * (-1)^(somme des produits d'affines de `phases`).
    Chaque contrainte (masque, b) devient une variable auxiliaire y : (1/2) somme_y (-1)^(y (m.x + b))."""
    k = len(contraintes); N = n + k
    quad = {i: set() for i in range(N)}; lin = [0] * N; c = 0
    def bascule(i, j):
        if j in quad[i]: quad[i].discard(j); quad[j].discard(i)
        else: quad[i].add(j); quad[j].add(i)
    for t, (m, b) in enumerate(contraintes):
        y = n + t
        if b: lin[y] ^= 1
        for i in range(n):
            if (m >> i) & 1: bascule(y, i)
    for (a, b2) in phases:                  # produit de deux formes affines « littéral faux » : (x_u + e)(x_w + f)
        (u, e), (w, f) = a, b2
        if u == w:
            # (x+e)(x+f) = x(1+e+f) + ef
            if (1 + e + f) % 2: lin[u] ^= 1
            c ^= e & f
        else:
            bascule(u, w)
            if f: lin[u] ^= 1
            if e: lin[w] ^= 1
            c ^= e & f
    return Fraction(somme_quadratique(N, quad, lin, c), 1 << k), (N, quad, lin, c, k)

def forme_fausse(l):       # indicatrice « littéral faux » comme forme affine x_v + e : vaut 1 ssi x_v = 1 - signe
    v, s = l
    return (v, s)          # x_v + s vaut 1 ssi x_v != s... attention : faux ssi x_v = 1 - s, soit x_v + s = 1

def compte_par_paires(n, xors, clauses, controle=False):
    paires = [clauses[i:i + 2] for i in range(0, len(clauses), 2)]
    total = Fraction(0); termes = 0
    choix = [("U", "D", "V") if len(p) == 2 else ("U", "D") for p in paires]
    for sel in itertools.product(*choix):
        coef = Fraction(1); contraintes = list(xors); phases = []
        for p, s in zip(paires, sel):
            if len(p) == 2:
                if s == "U": coef *= Fraction(1, 2)
                elif s == "D":
                    coef *= -1
                    for cl in p: contraintes += [lit_faux(l) for l in cl]
                else:
                    coef *= Fraction(1, 2)
                    for cl in p: phases.append((forme_fausse(cl[0]), forme_fausse(cl[1])))
            else:                               # clause isolée : 1 - d
                if s == "D":
                    coef *= -1
                    contraintes += [lit_faux(l) for l in p[0]]
        val, brut = terme(n, contraintes, phases)
        if controle:
            N, quad, lin, c, k = brut
            if N <= 14:
                assert somme_brute(N, quad, lin, c) == val * (1 << k)
        total += coef * val; termes += 1
    assert total.denominator == 1
    return int(total), termes

def instance(rng, n, nx, t):
    xors = [(rng.randrange(1, 1 << n), rng.randrange(2)) for _ in range(nx)]
    clauses = []
    for _ in range(t):
        u, w = rng.sample(range(n), 2) if rng.random() < 0.9 else (rng.randrange(n),) * 2
        clauses.append(((u, rng.randrange(2)), (w, rng.randrange(2))))
    return xors, clauses

if __name__ == "__main__":
    rng = random.Random(20261206)
    # 1. identité sur une paire, table complète
    ok = all((1 - d1) * (1 - d2) == Fraction(1, 2) - d1 * d2 + Fraction(1, 2) * (1 - 2 * d1) * (1 - 2 * d2)
             for d1 in (0, 1) for d2 in (0, 1))
    print("identité de paire sur les quatre cas :", ok)
    # 2. somme quadratique polynomiale contre force brute
    for _ in range(400):
        N = rng.randrange(1, 9)
        quad = {i: set() for i in range(N)}
        for i in range(N):
            for j in range(i + 1, N):
                if rng.random() < 0.4: quad[i].add(j); quad[j].add(i)
        lin = [rng.randrange(2) for _ in range(N)]; c = rng.randrange(2)
        assert somme_quadratique(N, quad, lin, c) == somme_brute(N, quad, lin, c)
    print("somme de caractère quadratique : 400 contrôles contre la force brute, tous concordants")
    # 3. comptage par paires contre énumération
    essais = nuls = 0; bilan = {}
    for _ in range(600):
        n = rng.randrange(3, 11); nx = rng.randrange(0, n); t = rng.randrange(0, 9)
        xors, clauses = instance(rng, n, nx, t)
        ref = compte_brut(n, xors, clauses)
        val, termes = compte_par_paires(n, xors, clauses, controle=(essais < 60))
        assert val == ref, (n, xors, clauses, val, ref)
        essais += 1; nuls += ref == 0
        bilan[t] = (termes, 2 ** t)
    print(f"comptage par paires : {essais} instances concordantes avec l'énumération, dont {nuls} sans solution")
    print("termes employés (par paires) contre inclusion-exclusion, selon t :")
    for t in sorted(bilan):
        print(f"  t = {t} : {bilan[t][0]} contre {bilan[t][1]}")
    # 4. une instance plus grande, hors de portée de l'énumération des 2^t sous-ensembles... mais contrôlable sur n
    n, nx, t = 18, 6, 14
    xors, clauses = instance(rng, n, nx, t)
    ref = compte_brut(n, xors, clauses)
    val, termes = compte_par_paires(n, xors, clauses)
    print(f"instance n={n}, {nx} XOR, t={t} : {val} solutions par paires ({termes} termes, contre {2**t}), énumération : {ref}")
    assert val == ref
