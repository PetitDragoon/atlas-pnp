#!/usr/bin/env python3
"""Sondage du lead de la route « Accélérer 3-SAT », 7 décembre 2026. Non audité.

Objet (manuscrit d'OpenAI révisé le 25 octobre 2026, section 2.7, étape 2) :
étiquettes u = (a_u, d_u) dans B = ([r] x [r])^Q, D = |B| = r^(2Q) ;
E(u, w) = { t : a_w(t) != d_u(t) } ; on cherche M avec
    M[u, w] != 0  =>  |E(u, w)| <= R - 1,
et le nombre de mesures est c = rang(I - M).

Majorant (construction du manuscrit) : M = V f(W), f de degré R - 1 égal à (-1)^j
sur une fenêtre de R entiers consécutifs ; c = somme des multiplicités des couches
hors fenêtre, la couche j ayant C(Q, j) * m^j * p^(Q - j) vecteurs,
m = r(r-1)/2 (valeur propre -1), p = r(r+1)/2 (valeur propre +1).

Minorant (inférence du lead) : si U est un ensemble d'étiquettes tel que
|E(u, w)| >= R pour tous u, w de U (u = w compris), alors (I - M)[U, U] est
l'identité, donc c >= |U|. On prend U = A x Dd, où A et Dd sont deux ensembles
de mots de [r]^Q à distance de Hamming au moins R : avec L une moitié de [r],
A = { a : #{t : a(t) dans L} <= k } et Dd = { d : #{t : d(t) dans L} >= k + R }.

Le programme calcule les deux bornes exactement (entiers) et les compare
aux formes exp(-R^2/(8Q)) et exp(-R^2/Q). Aucune dépendance externe.
"""
from math import comb, exp, log


def majorant(r, Q, R):
    m, p = r * (r - 1) // 2, r * (r + 1) // 2
    couche = [comb(Q, j) * m**j * p**(Q - j) for j in range(Q + 1)]
    total = sum(couche)
    assert total == r**(2 * Q)
    meilleur = max(sum(couche[i:i + R]) for i in range(0, Q - R + 2))
    return total - meilleur


def minorant(r, Q, R):
    assert r % 2 == 0
    h = r // 2  # |L| = r/2 : chaque position tombe dans L avec probabilité 1/2
    poids = [comb(Q, i) * h**i * h**(Q - i) for i in range(Q + 1)]
    bas = [sum(poids[:k + 1]) for k in range(Q + 1)]
    haut = [sum(poids[k:]) for k in range(Q + 2)]
    return max(bas[k] * haut[k + R] for k in range(0, Q - R + 1))


def verifier_petit_cas():
    """Contrôle brut de la distance sur un petit cas : r = 2, Q = 6, R = 2."""
    from itertools import product
    r, Q, R = 2, 6, 2
    mots = list(product(range(r), repeat=Q))
    best = 0
    for k in range(0, Q - R + 1):
        A = [a for a in mots if sum(1 for x in a if x == 0) <= k]
        Dd = [d for d in mots if sum(1 for x in d if x == 0) >= k + R]
        assert all(sum(1 for x, y in zip(a, d) if x != y) >= R for a in A for d in Dd)
        best = max(best, len(A) * len(Dd))
    assert best == minorant(r, Q, R), (best, minorant(r, Q, R))
    return best


if __name__ == "__main__":
    print("controle brut r=2 Q=6 R=2 : |U| =", verifier_petit_cas(), "(distance verifiee paire par paire)")
    print()
    print(" r    Q    R   log2(min/D)  log2(maj/D)   -R^2/Q/ln2  -R^2/(8Q)/ln2+1   min<=maj")
    for r in (2, 4, 8):
        for Q in (16, 64, 256, 1024):
            for R in sorted({max(1, int(Q**0.5)), 2 * int(Q**0.5), 4 * int(Q**0.5), 8 * int(Q**0.5)}):
                if R > Q // 2:
                    continue
                lo, up, D = minorant(r, Q, R), majorant(r, Q, R), r**(2 * Q)
                f = lambda x: (log(x) - log(D)) / log(2) if x > 0 else float("-inf")
                print(f"{r:2d} {Q:5d} {R:4d}   {f(lo):10.2f}   {f(up):10.2f}   {-R*R/Q/log(2):10.2f}   {-R*R/(8*Q)/log(2)+1:10.2f}      {lo <= up}")
