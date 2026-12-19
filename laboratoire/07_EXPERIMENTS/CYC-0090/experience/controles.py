# -*- coding: utf-8 -*-
"""Contrôles positifs et contre-épreuves par force brute de recherche.py.

  python3 -B controles.py petit          n = 2 : force brute sur toutes les parties de 1 à 4 termes
                                         (60 termes) comparée à recherche.lancer, cibles aléatoires
                                         et plantées
  python3 -B controles.py paires3        n = 3 : force brute sur les 582 660 paires comparée à r = 2
  python3 -B controles.py plante N R S   cible = somme de R termes tirés au hasard (graine S) sur F_2^N,
                                         coefficients entiers de Gauss non nuls au hasard ;
                                         la recherche doit retrouver l'ensemble planté au niveau R.
"""
import random
import sys
import time
from itertools import combinations

import recherche
from termes import lire_termes, representer, vecteur, texte_q


def cible_aleatoire(n, rnd, zeros=0.0):
    N = 1 << n
    return [(0, 0) if rnd.random() < zeros else (rnd.randint(-4, 4), rnd.randint(-4, 4)) for _ in range(N)]


def cible_plantee(n, r, rnd, termes):
    idx = sorted(rnd.sample(range(len(termes)), r))
    co = []
    for _ in range(r):
        while True:
            c = (rnd.randint(-3, 3), rnd.randint(-3, 3))
            if c != (0, 0):
                break
        co.append(c)
    N = 1 << n
    f = [(0, 0)] * N
    for c, i in zip(co, idx):
        v = vecteur(termes[i])
        f = [(a[0] + c[0] * z[0] - c[1] * z[1], a[1] + c[0] * z[1] + c[1] * z[0]) for a, z in zip(f, v)]
    return f, tuple(idx), co


def force_brute(f, termes, rmax):
    """Niveaux 1 et 2 toujours calculés (la recherche les calcule toujours), puis arrêt au
    premier niveau non vide, comme la recherche."""
    V = [vecteur(t) for t in termes]
    out = {}
    for r in range(1, rmax + 1):
        out[r] = set()
        for G in combinations(range(len(termes)), r):
            st, co = representer(f, [V[i] for i in G])
            if st == "ok" and all(z != (0, 0) for z in co):   # écriture à coefficients tous non nuls
                out[r].add(G)
        if r >= 2 and any(out[s] for s in range(1, r + 1)):
            break  # niveau minimal atteint : la recherche s'arrête aussi ici
    return out


def comparer(f, n, rmax, termes, etiquette, garder=None):
    t0 = time.time()
    fb = force_brute(f, termes, rmax)
    t1 = time.time()
    res = recherche.lancer(n, f, rmax, procs=12, journal=lambda s: None, garder=garder)
    t2 = time.time()
    lignes = []
    ok = True
    for r in range(1, rmax + 1):
        if r not in res:
            # la recherche ne lance pas r si une écriture plus courte existe
            plus_court = any(fb.get(s) for s in range(1, r))
            lignes.append("r=%d non lance (ecriture plus courte : %s)" % (r, plus_court))
            ok &= plus_court
            continue
        trouve = set(tuple(sorted(i)) for i, _ in res[r])
        egal = trouve == fb[r]
        ok &= egal
        lignes.append("r=%d : force brute %d, recherche %d, egaux %s" % (r, len(fb[r]), len(trouve), egal))
    print("  %s : %s | brute %.1f s, recherche %.1f s -> %s" % (etiquette, " ; ".join(lignes), t1 - t0, t2 - t1,
                                                                  "OK" if ok else "ECHEC"))
    sys.stdout.flush()
    return ok


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "petit":
        termes = lire_termes(2)
        rnd = random.Random(1)
        tout_ok = True
        print("n=2, %d termes ; comparaison exhaustive force brute / recherche.lancer, r <= 4" % len(termes))
        for k in range(2):
            tout_ok &= comparer(cible_aleatoire(2, rnd), 2, 4, termes, "aleatoire pleine %d" % k)
        for k in range(3):
            tout_ok &= comparer(cible_aleatoire(2, rnd, zeros=0.4), 2, 4, termes, "aleatoire a zeros %d" % k)
        for r in (1, 2, 3, 4):
            for k in range(3):
                f, idx, co = cible_plantee(2, r, rnd, termes)
                tout_ok &= comparer(f, 2, 4, termes, "plantee r=%d %s" % (r, idx))
        print("VERDICT petit : %s" % ("OK" if tout_ok else "ECHEC"))
    elif mode == "sous4":
        # n = 3, sous-famille aléatoire de 60 termes : force brute r <= 4 contre la recherche
        # restreinte à la même sous-famille (cibles = sommes plantées de 4 termes de la famille)
        tous = lire_termes(3)
        rnd = random.Random(4)
        tout_ok = True
        for k in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
            garder = sorted(rnd.sample(range(len(tous)), 60))
            termes = [tous[i] for i in garder]
            f, idx, co = cible_plantee(3, 4, rnd, termes)
            tout_ok &= comparer(f, 3, 4, termes, "sous-famille %d, plantee r=4 %s" % (k, idx), garder=garder)
        print("VERDICT sous4 : %s" % ("OK" if tout_ok else "ECHEC"))
    elif mode == "paires3":
        termes = lire_termes(3)
        rnd = random.Random(2)
        tout_ok = True
        for k in range(1):
            tout_ok &= comparer(cible_aleatoire(3, rnd), 3, 2, termes, "aleatoire %d" % k)
        for k in range(2):
            f, idx, co = cible_plantee(3, 2, rnd, termes)
            tout_ok &= comparer(f, 3, 2, termes, "plantee r=2 %s" % (idx,))
        for k in range(1):
            f, idx, co = cible_plantee(3, 1, rnd, termes)
            tout_ok &= comparer(f, 3, 2, termes, "plantee r=1 %s" % (idx,))
        print("VERDICT paires3 : %s" % ("OK" if tout_ok else "ECHEC"))
    elif mode == "plante":
        n, r, s = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        termes = lire_termes(n)
        rnd = random.Random(s)
        f, idx, co = cible_plantee(n, r, rnd, termes)
        print("n=%d, r=%d, graine %d : termes plantes %s, coefficients %s" % (n, r, s, idx, co))
        t0 = time.time()
        res = recherche.lancer(n, f, r, procs=12, journal=lambda x: (print(x), sys.stdout.flush()))
        trouve = set(tuple(sorted(i)) for i, _ in res.get(r, []))
        plus_courts = sum(len(res.get(k, [])) for k in range(1, r))
        ok = idx in trouve
        print("  ensemble plante retrouve au niveau r=%d : %s ; ecritures a r termes trouvees : %d ; "
              "ecritures plus courtes : %d ; %.1f s" % (r, ok, len(trouve), plus_courts, time.time() - t0))
        for i, c in res.get(r, []):
            print("   ", i, [texte_q(z) for z in c])
        print("VERDICT plante n=%d r=%d graine %d : %s" % (n, r, s, "OK" if ok else
                                                           ("NON CONCLUANT (ecriture plus courte)" if plus_courts else "ECHEC")))
