"""Lecture et décision communes aux deux préparations de CYC-0047."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "experiences"))
from essai_localisation_parite import lire_dimacs


class HorsDomaine(ValueError):
    """La méthode ne couvre pas les occurrences fournies."""


def noms_publics(ports):
    noms = {abs(p) for p in ports}
    if len(noms) != len(ports) or 0 in noms:
        raise ValueError("Les ports doivent avoir des noms distincts et non nuls.")
    return noms


def evaluer(relation, ports, mot):
    """Lire le mot entier et toutes les conditions, y compris sur une réponse NON."""
    if len(ports) != len(mot) or any(b not in (0, 1) for b in mot):
        raise ValueError("Un bit est requis pour chaque littéral public.")
    vrais = {p if b else -p for p, b in zip(ports, mot)}
    verdict = True
    for clause in relation:
        satisfaite = False
        for lit in clause:
            satisfaite |= lit in vrais
        verdict &= satisfaite
    return verdict
