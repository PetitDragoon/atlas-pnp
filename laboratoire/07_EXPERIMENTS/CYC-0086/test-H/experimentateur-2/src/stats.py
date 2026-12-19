"""Observables du protocole à partir d'un histogramme de c = |F ∩ S3(0)|.

D = |c/t - 1/2| ; p_0,1 = P(D >= 0,1) ; p_0,25 = P(D >= 0,25) ;
p_z = P(2 sqrt(t) D >= 3) ; E[D]. Tests en entiers (aucun arrondi) :
  D >= 0,1  <=>  5|2c - t| >= t
  D >= 0,25 <=>  2|2c - t| >= t
  z >= 3    <=>  (2c - t)^2 >= 9t
"""
from fractions import Fraction
from math import comb


def observables(hist, t):
    tot = sum(hist)
    a = b = z = 0
    ed = Fraction(0)
    for c, m in enumerate(hist):
        if not m:
            continue
        d2 = abs(2 * c - t)
        if 5 * d2 >= t:
            a += m
        if 2 * d2 >= t:
            b += m
        if d2 * d2 >= 9 * t:
            z += m
        ed += Fraction(m * d2, 2 * t)
    return {"N": tot, "p01": a / tot, "p025": b / tot, "pz": z / tot, "ED": float(ed / tot)}


def uniforme(t):
    return observables([comb(t, c) for c in range(t + 1)], t)


def obs_d2(d2, t):
    """indicatrices (p01, p025, pz) et D pour |2c - t| = d2"""
    return (5 * d2 >= t, 2 * d2 >= t, d2 * d2 >= 9 * t, d2 / (2 * t))
