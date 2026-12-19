#!/usr/bin/env python3
"""Sondage du lead de la route « Accélérer 3-SAT », 8 décembre 2026. Non audité.

Objet : la borne « par moyenne sur les potentiels », trouvée pendant le cadrage de C-510.

Modèle (manuscrit d'OpenAI révisé le 25 octobre 2026, section 2.7, étape 4) : chaque
variable v a un horaire a_v dans [r]^Q, chaque clause e un horaire d_e dans [r]^Q, et
l'occurrence (e, v) porte l'étiquette (a_v, d_e). X est l'ensemble des étiquettes
portées. Pour u, w dans X, il y a un arc u -> w si dist(d_u, a_w) <= R - 1.
Le nombre de mesures est au moins la taille de toute partie de X sans cycle orienté
(lemme 2 de CYC-0089, version 2).

Potentiel tiré au hasard : pour chaque position t, une partie xi_t de [r] (chaque lettre
gardée avec probabilité 1/2), et phi(x) = nombre de positions t où x_t est dans xi_t.
phi est entière et change d'au plus 1 quand on change une lettre. L'ensemble
    S(xi) = { (a, d) dans X : phi(d) - phi(a) >= R }
est donc sans cycle (théorème 3 et théorème 16 (iii) de la version 2).

Affirmation contrôlée ici, par énumération de TOUS les xi et en fractions exactes :
    moyenne sur xi de |S(xi)|  =  somme sur (a, d) dans X de rho2(dist(a, d), R),
où rho2(m, R) = P[Bin(2m, 1/2) >= m + R] : pour une paire fixée, les positions où a et d
diffèrent donnent des écarts indépendants valant +1, 0, -1 avec probabilités 1/4, 1/2, 1/4.
Conséquence : il existe xi avec |S(xi)| >= cette somme, donc
    nombre de mesures  >=  somme sur les étiquettes portées de rho2(dist(a, d), R).

Le programme contrôle aussi que chaque S(xi) est sans cycle, sur des X quelconques
(pas seulement des produits K x K). Bibliothèque standard seulement.
"""
from fractions import Fraction
from itertools import product
from math import comb, exp
import random


def dist(x, y):
    return sum(1 for s, t in zip(x, y) if s != t)


def rho2(m, R):
    """P[X - X' >= R], X et X' indépendantes de loi Bin(m, 1/2)."""
    if R > m:
        return Fraction(0)
    return Fraction(sum(comb(2 * m, j) for j in range(m + R, 2 * m + 1)), 4**m)


def sans_cycle(S, R):
    """Vrai si le graphe d'arcs u -> w (dist(d_u, a_w) <= R - 1) induit sur S n'a pas de cycle orienté."""
    S = list(S)
    succ = {u: [w for w in S if dist(u[1], w[0]) <= R - 1] for u in S}
    etat = {u: 0 for u in S}

    def visite(u):
        etat[u] = 1
        for w in succ[u]:
            if etat[w] == 1 or (etat[w] == 0 and not visite(w)):
                return False
        etat[u] = 2
        return True

    return all(etat[u] != 0 or visite(u) for u in S)


def controle(r, Q, R, X):
    lettres = range(r)
    parties = [frozenset(l for l in lettres if (m >> l) & 1) for m in range(2**r)]
    total, nb, pire = 0, 0, None
    for xi in product(parties, repeat=Q):
        phi = lambda x: sum(1 for t in range(Q) if x[t] in xi[t])
        S = [(a, d) for (a, d) in X if phi(d) - phi(a) >= R]
        assert sans_cycle(S, R), "S(xi) contient un cycle"
        total += len(S)
        nb += 1
        pire = len(S) if pire is None else max(pire, len(S))
    moyenne = Fraction(total, nb)
    attendu = sum(rho2(dist(a, d), R) for (a, d) in X)
    assert moyenne == attendu, (moyenne, attendu)
    return moyenne, pire, nb


def main():
    random.seed(20261208)
    print("1. Identité de la moyenne et absence de cycle, tous les xi énumérés")
    print("   r Q R |X|  nb de xi  moyenne exacte = somme des rho2   meilleur xi")
    for (r, Q, R, nA, nD, nX) in [(3, 3, 1, 5, 5, 14), (3, 3, 2, 6, 5, 18), (3, 4, 2, 5, 6, 16),
                                  (4, 3, 2, 6, 6, 20), (2, 5, 2, 6, 6, 20), (3, 4, 3, 7, 7, 25)]:
        mots = list(product(range(r), repeat=Q))
        A, Dd = random.sample(mots, nA), random.sample(mots, nD)
        X = random.sample([(a, d) for a in A for d in Dd], nX)
        moyenne, pire, nb = controle(r, Q, R, X)
        print(f"   {r} {Q} {R} {len(X):3d} {nb:9d}  {str(moyenne):>12s} = {float(moyenne):7.4f}              {pire}")

    print()
    print("2. Témoins de la version 2 de CYC-0089 (proposition 18)")
    K = [x for x in product(range(2), repeat=4) if sum(x) == 2]
    X = [(a, d) for a in K for d in K]
    moyenne, pire, _ = controle(4, 4, 3, X)
    print(f"   r = 4, Q = 4, R = 3, K = mots de poids 2 : somme des rho2 = {moyenne} = {float(moyenne):.4f}, "
          f"meilleur xi = {pire}, valeur exacte connue c_X = 1")
    K = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    X = [(a, d) for a in K for d in K]
    moyenne, pire, _ = controle(4, 3, 3, X)
    print(f"   r = 4, Q = 3, R = 3, code pair : somme des rho2 = {moyenne}, meilleur xi = {pire}, c_X = 0 connu")

    print()
    print("3. La queue rho2(m, R) pour m = Q/2 (paires à distance Q/2), comparée à exp(-2 R^2/Q)")
    print("        Q      R   R/Q      rho2(Q/2, R)   exp(-2R^2/Q)   -ln(rho2)·Q/R^2")
    from math import log
    for Q in (64, 256, 1024, 4096):
        for mult in (1, 2, 4):
            R = int(mult * Q**0.5)
            if R > Q // 2:
                continue
            p = rho2(Q // 2, R)
            print(f"   {Q:6d} {R:6d} {R / Q:6.3f}   {float(p):14.6e} {exp(-2 * R * R / Q):14.6e}   {-log(p) * Q / (R * R):8.3f}")

    print()
    print("Lecture : la borne par moyenne ne dépend que des distances des étiquettes portées.")
    print("Elle décroît comme exp(-2R²/Q) : elle ne dit rien quand Q est grand devant le logarithme")
    print("du nombre d'horaires. C'est ce cas que la question de cadrage laisse ouvert.")


if __name__ == "__main__":
    main()
