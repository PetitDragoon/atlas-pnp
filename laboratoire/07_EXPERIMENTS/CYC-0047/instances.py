"""Générateur externe aux deux préparateurs ; le banc seul connaît la numérotation."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "CYC-0033"))
from cycle_xor import dimacs, presenter  # Utilitaires DIMACS et permutations signées.


def arbres(r, h):
    if r < 1 or h < 1:
        raise ValueError("r et h doivent être positifs.")
    feuilles = 2**h
    taille = 2 * feuilles - 1
    prochain = r + 2
    clauses = []
    for j in range(1, r + 1):
        arbre = [[] for _ in range(taille)]
        for enfant in range(1, taille):
            parent = (enfant - 1) // 2
            arbre[parent].append(prochain)
            arbre[enfant].append(-prochain)
            prochain += 1
        for i in range(feuilles):
            arbre[feuilles - 1 + i].append(j + i % 2)
        clauses.extend(tuple(c) for c in arbre)
    return tuple(clauses), tuple(range(1, r + 2))
