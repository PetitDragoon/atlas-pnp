#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sondage du cadrage du 11 décembre 2026 (route « Accélérer 3-SAT ») — conception équilibrée.

Question. L'inégalité de chute de rang du cycle 95 dit : pour toute famille F,
la somme sur les points t des chutes ch_F(t) est <= |F| * R. Existe-t-il une
« conception de dimensions » (partages, affectations, d lignes par groupe ; pas un
schéma) qui la satisfait pour TOUTES les familles avec s, rho et q d'ordre n^(2/3) ?
Si oui, la méthode des familles ne peut rien prouver au-dessus de n^(2/3).

Réduction (démontrée dans la fiche). Formule : clause i = {i, s2(i), s3(i)},
appariement mu(clause i) = variable i. En chaque point, un partage des variables
en g groupes de taille s, et alpha_t(clause i) = groupe de la variable i. Pour une
famille F de vecteur indicateur x sur les arcs (variable -> variable appariée à la
clause), m_h - b_h = (B_t x)_h, où B_t est la matrice d'incidence signée
(groupes x arcs). Comme (z - d)_+ <= z^2 / (4d) :
    somme_t ch_F(t) <= (1/(4d)) * somme_t |B_t x|^2 <= lambda * N * |F| / (4d),
où lambda est la plus grande valeur propre de A = (1/N) somme_t B_t^T B_t.
L'inégalité tient donc pour toutes les familles dès que R >= lambda * N / (4d).
L'espérance de B_t^T B_t pour un partage uniforme est (1 - p) fois le laplacien
des arcs, de norme <= 8 (degré total 4) ; p = probabilité que deux variables
soient dans le même groupe.

Ce que le programme mesure : lambda par itération de la puissance, en flottants,
pour N partages tirés au hasard. C'est une indication (flottant, aléatoire), pas
une preuve ; la preuve attendue passe par une borne de concentration matricielle.
"""
import math
import random
import time


def formule(n, rng):
    while True:
        s2 = list(range(n))
        s3 = list(range(n))
        rng.shuffle(s2)
        rng.shuffle(s3)
        if all(len({i, s2[i], s3[i]}) == 3 for i in range(n)):
            return [(s2[i], i) for i in range(n)] + [(s3[i], i) for i in range(n)]


def partages(n, s, N, rng):
    out = []
    for _ in range(N):
        perm = list(range(n))
        rng.shuffle(perm)
        lab = [0] * n
        for pos, v in enumerate(perm):
            lab[v] = pos // s
        out.append(lab)
    return out


def applique(arcs, parts, g, x):
    y = [0.0] * len(arcs)
    for lab in parts:
        z = [0.0] * g
        for a, (u, w) in enumerate(arcs):
            lu, lw = lab[u], lab[w]
            if lu != lw:
                xa = x[a]
                z[lu] += xa
                z[lw] -= xa
        for a, (u, w) in enumerate(arcs):
            lu, lw = lab[u], lab[w]
            if lu != lw:
                y[a] += z[lu] - z[lw]
    return y


def lambda_max(arcs, parts, g, rng, iters=60):
    x = [rng.gauss(0, 1) for _ in arcs]
    lam = 0.0
    for _ in range(iters):
        nx = math.sqrt(sum(v * v for v in x))
        x = [v / nx for v in x]
        y = applique(arcs, parts, g, x)
        lam = sum(a * b for a, b in zip(x, y)) / len(parts)
        x = y
    return lam


def pire_famille(arcs, parts, g, n, d, rng, essais=200):
    """Recherche locale : famille (au plus un arc par variable de départ) qui maximise
    somme_t ch_F(t) / |F| ; rend le meilleur rapport trouvé."""
    par_queue = {}
    for a, (u, w) in enumerate(arcs):
        par_queue.setdefault(u, []).append(a)

    def valeur(choix):
        tot = 0
        for lab in parts:
            z = [0] * g
            for a in choix.values():
                u, w = arcs[a]
                lu, lw = lab[u], lab[w]
                if lu != lw:
                    z[lu] += 1
                    z[lw] -= 1
            tot += sum(max(0, v - d) for v in z)
        return tot

    best = 0.0
    for _ in range(3):
        choix = {u: rng.choice(par_queue[u]) for u in range(n) if rng.random() < 0.5}
        rapport = valeur(choix) / max(1, len(choix))
        for _ in range(essais):
            u = rng.randrange(n)
            ancien = choix.get(u)
            options = [None] + par_queue[u]
            nouveau = rng.choice([o for o in options if o != ancien])
            if nouveau is None:
                choix.pop(u, None)
            else:
                choix[u] = nouveau
            r2 = valeur(choix) / len(choix) if choix else -1.0
            if r2 >= rapport:
                rapport = r2
            else:
                if ancien is None:
                    choix.pop(u, None)
                else:
                    choix[u] = ancien
        if choix:
            best = max(best, valeur(choix) / len(choix))
    return best


def geometrie_affine(p, rng):
    """Contrôle EXACT (entiers). Variables = points de AG(3, p) ; un point t par direction de plans
    (p^2 + p + 1 directions) ; groupes = les p plans parallèles. Deux points distincts sont dans le
    même plan pour exactement p + 1 directions, donc somme_t B_t^T B_t = p^2 * (d^T d), où d est la
    matrice d'incidence sommets x arcs. On vérifie l'identité case par case, puis la borne
    somme_t ch_F(t) <= p^2 * |d x_F|^2 / (4d) <= 3 p^2 |F| / (4d) sur des familles cherchées
    (|d x_F|^2 <= 3|F| : au plus un arc sortant et deux arcs entrants par sommet)."""
    n = p ** 3
    pts = [(a, b, c) for a in range(p) for b in range(p) for c in range(p)]
    dirs = [(1, b, c) for b in range(p) for c in range(p)] + [(0, 1, c) for c in range(p)] + [(0, 0, 1)]
    assert len(dirs) == p * p + p + 1
    parts = [[(u[0] * x[0] + u[1] * x[1] + u[2] * x[2]) % p for x in pts] for u in dirs]
    # chaque paire de points distincts partage un plan pour exactement p + 1 directions
    for _ in range(4000):
        i, j = rng.sample(range(n), 2)
        assert sum(1 for lab in parts if lab[i] == lab[j]) == p + 1
    arcs = formule(n, rng)
    m = len(arcs)
    ok = True
    paires = [(rng.randrange(m), rng.randrange(m)) for _ in range(20000)] if p > 3 else \
             [(a, b) for a in range(m) for b in range(m)]
    for a, b in paires:
        (u, w), (u2, w2) = arcs[a], arcs[b]
        gram = sum((lab[u] == lab[u2]) - (lab[u] == lab[w2]) - (lab[w] == lab[u2]) + (lab[w] == lab[w2])
                   for lab in parts)
        lap = (u == u2) - (u == w2) - (w == u2) + (w == w2)
        if gram != p * p * lap:
            ok = False
    assert ok
    d = p
    par_queue = {}
    for a, (u, w) in enumerate(arcs):
        par_queue.setdefault(u, []).append(a)

    def somme_chutes(choix):
        tot = 0
        for lab in parts:
            z = [0] * p
            for a in choix.values():
                u, w = arcs[a]
                if lab[u] != lab[w]:
                    z[lab[u]] += 1
                    z[lab[w]] -= 1
            tot += sum(max(0, v - d) for v in z)
        return tot

    def norme(choix):
        deg = {}
        for a in choix.values():
            u, w = arcs[a]
            deg[u] = deg.get(u, 0) + 1
            deg[w] = deg.get(w, 0) - 1
        return sum(v * v for v in deg.values())

    pire = 0.0
    viol = 0
    for essai in range(60):
        prob = rng.choice((0.2, 0.5, 0.8, 1.0))
        choix = {u: rng.choice(par_queue[u]) for u in range(n) if rng.random() < prob}
        if not choix:
            continue
        # familles structurées une fois sur deux : toutes les variables d'un demi-espace d'une direction
        if essai % 2 == 0:
            lab = rng.choice(parts)
            choix = {u: rng.choice(par_queue[u]) for u in range(n) if lab[u] < (p + 1) // 2}
        sc = somme_chutes(choix)
        k = len(choix)
        # entiers : 4 d * somme des chutes <= p^2 * |d x|^2 <= 3 p^2 k
        if not (4 * d * sc <= p * p * norme(choix) <= 3 * p * p * k):
            viol += 1
        pire = max(pire, sc / k)
    assert viol == 0
    R = -(-3 * p * p // (4 * d))
    N = len(dirs)
    q = -(-(3 * n * R + 1) // N) - 1
    print("AG(3,%d) : n=%d, s=%d, %d points, identité somme_t B^T B = p^2 * d^T d vérifiée (%d cases), "
          "bornes entières sans violation sur 60 familles ; pire rapport somme_t ch/|F| trouvé %.3f "
          "pour un seuil 3p^2/(4d) = %.2f ; avec d=%d : R=%d, q=%d, rho=%d, s=%d, s*rho*q/n^2=%.2f"
          % (p, n, p * p, N, len(paires), pire, 3 * p * p / (4 * d), d, R, q, p * d, p * p,
             p * p * p * d * q / n ** 2))


def main():
    rng = random.Random(20261211)
    print("Sondage : conception équilibrée — flottants, graine 20261211")
    print("n, s, g, N, lambda mesuré, borne d'espérance 8(1-p), d = ceil(n^(1/3)), "
          "R minimal = lambda*N/(4d), q+1 >= 3nR/N, rho = g*d, produit s*rho*q / n^2")
    t0 = time.time()
    for n, s in ((216, 36), (512, 64), (1000, 100)):
        g = n // s
        arcs = formule(n, rng)
        d = math.ceil(n ** (1.0 / 3))
        p = (s - 1) / (n - 1)
        for N in (g, s, 4 * s):
            if n == 1000 and N == 4 * s:
                N = 2 * s
            parts = partages(n, s, N, rng)
            lam = lambda_max(arcs, parts, g, rng, iters=40 if n < 1000 else 25)
            R = lam * N / (4 * d)
            q = 3 * n * R / N
            rho = g * d
            print("n=%4d s=%3d g=%2d N=%3d  lambda=%6.2f  8(1-p)=%.2f  d=%2d  R>=%7.1f  q+1>=%7.1f  rho=%3d  "
                  "s*rho*q/n^2=%.2f" % (n, s, g, N, lam, 8 * (1 - p), d, R, q, rho, s * rho * q / n ** 2))
    print("temps : %.0f s" % (time.time() - t0))
    # recherche locale d'une mauvaise famille, sur la plus petite taille
    n, s = 216, 36
    g = n // s
    arcs = formule(n, rng)
    d = math.ceil(n ** (1.0 / 3))
    N = s
    parts = partages(n, s, N, rng)
    lam = lambda_max(arcs, parts, g, rng, iters=40)
    r = pire_famille(arcs, parts, g, n, d, rng)
    print("recherche locale (n=216, s=36, N=36, d=%d) : meilleur rapport somme_t ch_F(t)/|F| trouvé = %.2f ; "
          "borne lambda*N/(4d) = %.2f" % (d, r, lam * N / (4 * d)))
    for p in (3, 5, 7):
        geometrie_affine(p, rng)
    print("temps total : %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
