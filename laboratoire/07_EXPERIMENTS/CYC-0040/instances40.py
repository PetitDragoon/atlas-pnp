"""Instances et étiquettes d’évaluation, absentes des entrées du localiseur."""
from itertools import product
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0036"))
from mesures import instance
from cycle_xor import dimacs, presenter


def egalite(a, b):
    return ((-a, b), (a, -b))


def chemin(m, sites=(), redondant=None):
    """Les indices des sites vont de 1 à m+1. Témoins retournés pour l’oracle uniquement."""
    sites = tuple(sites)
    if m < 2 or len(set(sites)) != len(sites) or any(not 1 <= i <= m+1 for i in sites):
        raise ValueError("Sites non valides.")
    u = 1
    xs = tuple(range(2, m+2))
    ys = tuple(range(m+2, 2*m+3))
    t = 2*m+3
    f = []
    for i, x in enumerate(xs):
        for bits in product((0, 1), repeat=3):
            if sum(bits) % 2:
                f.append(tuple(-v if b else v for v, b in zip((ys[i], x, ys[i+1]), bits)))
    f.append((xs[-2], xs[-1]))
    premier = len(f)
    f.extend(egalite(u, t))
    for j in sites:
        f.extend(egalite(t, ys[j-1]))
    if redondant is not None:
        if not 1 <= redondant <= len(ys):
            raise ValueError("Site redondant inconnu.")
        f.append((-t, u, ys[redondant-1]))
    return tuple(f), (u, *xs), ys, tuple(range(premier, len(f)))


def anneau(n, k, sites=()):
    f, ports = instance(n, k)
    brutes = list(f)
    for j in sites:
        if not 1 <= j <= min(n, k):
            raise ValueError("Site inconnu.")
        brutes.extend(egalite(n+j, 2*n+2*j-1))
    return tuple(brutes), ports, tuple(range(n+1, 2*n+1)), tuple(range(4*n, len(brutes)))
