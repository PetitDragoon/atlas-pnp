"""Proposer les composantes de même minimum d'occurrences, puis vérifier leurs signes."""

import argparse
from collections import Counter
from dataclasses import asdict, dataclass
from itertools import combinations
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0030"))
from directions import comparer_detecteurs
from incidence import Certificat, certifier, lire_dimacs


@dataclass(frozen=True)
class Comptage:
    scores: dict[int, int]
    composantes: tuple[tuple[int, ...], ...]
    certificats: tuple[Certificat, ...]


def compter(clauses) -> Comptage:
    brutes = tuple(tuple(c) for c in clauses)
    occurrences = Counter(lit for c in brutes for lit in c)
    if 0 in occurrences:
        raise ValueError("Le zéro est un séparateur du DIMACS.")
    scores = {v: min(occurrences[v], occurrences[-v]) for v in map(abs, occurrences)}
    voisins = {v: set() for v in scores}
    for clause in brutes:
        for v, w in combinations(set(map(abs, clause)), 2):
            if scores[v] == scores[w]:
                voisins[v].add(w)
                voisins[w].add(v)
    composantes = []
    vus = set()
    for racine in sorted(voisins):
        if racine in vus:
            continue
        vus.add(racine)
        pile, groupe = [racine], []
        while pile:
            v = pile.pop()
            groupe.append(v)
            for w in voisins[v]:
                if w not in vus:
                    vus.add(w)
                    pile.append(w)
        composantes.append(tuple(sorted(groupe)))
    certificats = tuple(c for d in composantes if (c := certifier(brutes, d)) is not None)
    return Comptage(scores, tuple(composantes), certificats)


def certificats_structurels(brutes):
    _, (_, _, candidats, certificats) = comparer_detecteurs(brutes)
    return candidats, certificats


def retirer(brutes, certificats, bord):
    """Une seule passe. Les deux détecteurs produisent des classes deux à deux disjointes."""
    reserves = set(map(abs, bord))
    domaines = set()
    indices = set()
    admis = []
    for cert in certificats:
        if reserves.intersection(cert.domaine):
            continue
        if domaines.intersection(cert.domaine):
            raise ValueError("Les certificats de cette passe doivent avoir des domaines disjoints.")
        domaines.update(cert.domaine)
        indices.update(cert.indices)
        admis.append(cert)
    return tuple(c for i, c in enumerate(brutes, 1) if i not in indices), tuple(admis)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dimacs", type=Path)
    args = parser.parse_args()
    print(json.dumps(asdict(compter(lire_dimacs(args.dimacs))), ensure_ascii=False, indent=2))
