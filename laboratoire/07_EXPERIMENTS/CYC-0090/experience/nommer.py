# -*- coding: utf-8 -*-
"""Nommer un terme de F_2^4 comme produit g (x) h de deux fonctions nommées sur F_2^2
(bloc 1 = bits 0,1 ; bloc 2 = bits 2,3), en ajustant le coefficient. Exact (Fraction)."""
from fractions import Fraction

from termes import UNITE

NOMS = {"d": [1, 0, 0, 0], "1": [1, 1, 1, 1], "v": [-1, 1, 1, 1]}   # d = delta_0, v = 1 - 2d


def nommer(terme, coeff):
    """terme : tuple d'exposants normalisé ; coeff : rationnel de Gauss (couple de Fraction).
    Renvoie (texte, coefficient ajusté) si terme = t * (g (x) h) avec g, h nommés, sinon None."""
    w = [UNITE[e] for e in terme]
    for a, g in NOMS.items():
        for b, h in NOMS.items():
            T = [g[x & 3] * h[x >> 2] for x in range(16)]
            if [t != 0 for t in T] != [z != (0, 0) for z in w]:
                continue
            k = next(x for x in range(16) if T[x] != 0)
            t = Fraction(T[k])  # w[k] = 1 par normalisation, donc T = t * w si proportionnels
            if all((Fraction(T[x]), Fraction(0)) == (t * w[x][0], t * w[x][1]) for x in range(16)):
                c = (coeff[0] / t, coeff[1] / t)
                return "%s(x)%s" % (a, b), c
    return None
