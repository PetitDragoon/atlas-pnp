"""Générateur du banc ; aucun nom attendu n'est transmis à l'assembleur."""
from itertools import product
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0040"))
from instances40 import chemin, dimacs, egalite, presenter


def transition(a, p, b):
    return tuple(tuple(-v if bit else v for v, bit in zip((a, p, b), bits))
                 for bits in product((0, 1), repeat=3) if sum(bits) % 2)


def cercle(r, d):
    if r < 2 or d < 1 or d % 2 == 0:
        raise ValueError("r ≥ 2 et d positif impair sont requis pour cette campagne.")
    k = r * d
    ports = tuple(range(1, 2*r + 1))
    clauses = []
    for i in range(k):
        j = i % r
        gauche = 2*r + 1 + 3*i
        milieu, droite = gauche + 1, gauche + 2
        suivante = 2*r + 1 + 3*((i + 1) % k)
        clauses.extend(transition(gauche, ports[2*j], milieu))
        clauses.extend(transition(milieu, ports[2*j + 1], droite))
        clauses.extend(egalite(droite, suivante))
    return tuple(clauses), ports
