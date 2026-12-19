"""Repérer des autarcies sur une 3-CNF par propagation de paires signées."""

import argparse
from collections import defaultdict, deque
from dataclasses import dataclass
from itertools import combinations
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0021"))
from incidence import Certificat, certifier, domaines_structurels, lire_dimacs
from reduction import normaliser_formule


@dataclass(frozen=True)
class Analyse:
    paires: frozenset[tuple[int, int]]
    tours: tuple[int, ...]
    rang: int
    dimension: int
    candidats: tuple[tuple[int, ...], ...]
    certificats: tuple[Certificat, ...]
    essais: int


class Propagation:
    """Index d'un passage, inchangé entre les sondes de ce passage."""

    def __init__(self, formule):
        self.occurrences = defaultdict(list)
        self.unites = []
        self.contradiction = False
        for clause in formule:
            if not clause:
                self.contradiction = True
            elif len(clause) == 1:
                self.unites.append(clause[0])
            else:
                for lit in clause:
                    self.occurrences[lit].append(clause)

    def conflit(self, hypotheses):
        if self.contradiction:
            return True
        vrais = set()
        file = deque()
        for lit in (*self.unites, *hypotheses):
            if -lit in vrais:
                return True
            if lit not in vrais:
                vrais.add(lit)
                file.append(lit)
        while file:
            faux = -file.popleft()
            for clause in self.occurrences.get(faux, ()):
                # Seules les clauses qui viennent de perdre un littéral changent.
                if any(lit in vrais for lit in clause):
                    continue
                libres = [lit for lit in clause if -lit not in vrais]
                if not libres:
                    return True
                if len(libres) == 1:
                    vrais.add(libres[0])
                    file.append(libres[0])
        return False


def analyser(clauses, premier_tour=False) -> Analyse:
    """Renvoyer les paires acquises et les domaines certifiés sur l'entrée brute."""
    brutes = tuple(tuple(c) for c in clauses)
    formule = normaliser_formule(brutes)
    noms_actifs = {abs(lit) for c in formule for lit in c}
    explicites = {c for c in formule if len(c) == 2}
    acquises = explicites.copy()
    restantes = {p for c in formule for p in combinations(c, 2)} - acquises
    tours = []
    essais = 0
    while True:
        index = Propagation((*formule, *(acquises - explicites)))
        essais += len(restantes)
        nouvelles = {p for p in restantes if index.conflit((-p[0], -p[1]))}
        tours.append(len(nouvelles))
        acquises.update(nouvelles)
        restantes.difference_update(nouvelles)
        if premier_tour or not nouvelles:
            break

    vue = set()
    for clause in formule:
        paires = [p for p in combinations(clause, 2) if p in acquises]
        if len(clause) == 3 and paires:
            vue.update(paires)
        else:
            vue.add(clause)
    rang, dimension, candidats = domaines_structurels(vue, noms_actifs)
    certificats = []
    for domaine in candidats:
        certificat = certifier(brutes, domaine)
        if certificat is not None:
            certificats.append(certificat)
    return Analyse(frozenset(acquises), tuple(tours), rang, dimension,
                   candidats, tuple(certificats), essais)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, required=True, help="chemin du DIMACS entier")
    parser.add_argument("--premier-tour", action="store_true", help="arrêter après un passage")
    args = parser.parse_args()
    resultat = analyser(lire_dimacs(args.cnf), premier_tour=args.premier_tour)
    print(json.dumps(dict(
        paires=sorted(resultat.paires), tours=resultat.tours, essais=resultat.essais,
        rang=resultat.rang, dimension=resultat.dimension, candidats=resultat.candidats,
        certificats=[dict(domaine=c.domaine, vrais=c.vrais, indices_clauses_base_un=c.indices)
                     for c in resultat.certificats]), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
