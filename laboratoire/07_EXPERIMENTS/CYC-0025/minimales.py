"""Repérer des autarcies par les sous-clauses prouvées minimales pour l'inclusion."""

from argparse import ArgumentParser
from dataclasses import asdict, dataclass
from itertools import combinations
import json
from pathlib import Path

from propagation import Certificat, Propagation, certifier, domaines_structurels
from propagation import lire_dimacs, normaliser_formule


@dataclass(frozen=True)
class AnalyseMinimale:
    unites: frozenset[int]
    paires: frozenset[tuple[int, int]]
    tours: tuple[tuple[int, int], ...]
    rang: int
    dimension: int
    candidats: tuple[tuple[int, ...], ...]
    certificats: tuple[Certificat, ...]
    essais: int


def sous_clauses(clause, unites, paires):
    """Sous-clauses minimales pour une clause normalisée, triée et de largeur ≤ 3."""
    if len(clause) <= 1:
        return (clause,)
    seules = [(lit,) for lit in clause if lit in unites]
    doubles = [p for p in combinations(clause, 2)
               if p in paires and p[0] not in unites and p[1] not in unites]
    return tuple(seules + doubles) or (clause,)


def analyser_minimales(clauses) -> AnalyseMinimale:
    brutes = tuple(tuple(c) for c in clauses)
    formule = normaliser_formule(brutes)
    noms = {abs(lit) for clause in formule for lit in clause}
    explicites = {c for c in formule if 1 <= len(c) <= 2}
    unites = {c[0] for c in explicites if len(c) == 1}
    paires = {c for c in explicites if len(c) == 2}
    seules = {lit for v in noms for lit in (v, -v)} - unites
    doubles = {p for c in formule for p in combinations(c, 2)} - paires
    tours = []
    essais = 0
    apprises = []
    while True:
        index = Propagation((*formule, *apprises))
        essais += len(seules) + len(doubles)
        nouvelles_unites = {lit for lit in seules if index.conflit((-lit,))}
        nouvelles_paires = {p for p in doubles if index.conflit((-p[0], -p[1]))}
        tours.append((len(nouvelles_unites), len(nouvelles_paires)))
        if not nouvelles_unites and not nouvelles_paires:
            break
        apprises.extend((lit,) for lit in nouvelles_unites)
        apprises.extend(nouvelles_paires)
        unites.update(nouvelles_unites)
        paires.update(nouvelles_paires)
        seules.difference_update(nouvelles_unites)
        doubles.difference_update(nouvelles_paires)
    vue = {ligne for c in formule for ligne in sous_clauses(c, unites, paires)}
    rang, dimension, candidats = domaines_structurels(vue, noms)
    certificats = []
    for domaine in candidats:
        certificat = certifier(brutes, domaine)
        if certificat is not None:
            certificats.append(certificat)
    return AnalyseMinimale(frozenset(unites), frozenset(paires), tuple(tours), rang,
                           dimension, candidats, tuple(certificats), essais)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, required=True)
    args = parser.parse_args()
    mesure = analyser_minimales(lire_dimacs(args.cnf))
    sortie = asdict(mesure)
    sortie.update(unites=sorted(mesure.unites), paires=sorted(mesure.paires))
    print(json.dumps(sortie, ensure_ascii=False, indent=2))
