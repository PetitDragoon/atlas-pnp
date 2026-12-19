"""Apprendre les sous-clauses par propagation puis décision exacte du résidu binaire."""

import argparse
from collections import defaultdict, deque
from dataclasses import asdict
from itertools import combinations
import json
from pathlib import Path
import sys


ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0025"))
from minimales import AnalyseMinimale, sous_clauses
from propagation import certifier, domaines_structurels, lire_dimacs, normaliser_formule
from reduction import _deux_sat


class Sonde:
    """Index partagé par les tests d'un tour de saturation."""

    def __init__(self, clauses):
        formule = normaliser_formule(clauses)
        self.vide = () in formule
        self.unites = tuple(c[0] for c in formule if len(c) == 1)
        self.binaires = tuple(c for c in formule if len(c) == 2)
        self.voisins = defaultdict(list)
        self.ternaires = defaultdict(list)
        for a, b in self.binaires:
            self.voisins[a].append(b)
            self.voisins[b].append(a)
        for clause in formule:
            if len(clause) == 3:
                a, b, c = clause
                self.ternaires[a].append((b, c))
                self.ternaires[b].append((a, c))
                self.ternaires[c].append((a, b))

    def conflit(self, hypotheses):
        """Décider le conflit de la relaxation binaire après propagation complète."""
        vrais = set(self.unites)
        vrais.update(hypotheses)
        if 0 in vrais:
            raise ValueError("Une hypothèse ne peut pas être le séparateur DIMACS.")
        if self.vide or any(-lit in vrais for lit in vrais):
            return True
        attente = deque(vrais)
        while attente:
            faux = -attente.popleft()
            for autre in self.voisins.get(faux, ()):
                if -autre in vrais:
                    return True
                if autre not in vrais:
                    vrais.add(autre)
                    attente.append(autre)
            for a, b in self.ternaires.get(faux, ()):
                if a in vrais or b in vrais:
                    continue
                if -a in vrais and -b in vrais:
                    return True
                if -a in vrais:
                    unit = b
                elif -b in vrais:
                    unit = a
                else:
                    continue
                vrais.add(unit)
                attente.append(unit)

        # Une paire résiduelle issue d'une ternaire a exactement un littéral faux.
        binaires = [(a, b) for a, b in self.binaires if a not in vrais and b not in vrais]
        for lit in vrais:
            for a, b in self.ternaires.get(-lit, ()):
                if a not in vrais and b not in vrais:
                    binaires.append((a, b))
        if not binaires:
            return False
        noms = {abs(lit) for paire in binaires for lit in paire}
        return _deux_sat(noms, binaires) is None


def analyser(clauses) -> AnalyseMinimale:
    """Saturer les sondes gelées par tour et certifier sur les occurrences brutes."""
    brutes = tuple(tuple(c) for c in clauses)
    formule = normaliser_formule(brutes)
    noms = {abs(lit) for c in formule for lit in c}
    unites = {c[0] for c in formule if len(c) == 1}
    paires = {c for c in formule if len(c) == 2}
    seules = {lit for nom in noms for lit in (nom, -nom)} - unites
    doubles = {p for c in formule for p in combinations(c, 2)} - paires
    tours, apprises = [], []
    essais = 0
    while True:
        sonde = Sonde((*formule, *apprises))
        essais += len(seules) + len(doubles)
        nouvelles_unites = {lit for lit in seules if sonde.conflit((-lit,))}
        nouvelles_paires = {p for p in doubles if sonde.conflit((-p[0], -p[1]))}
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, required=True, help="chemin du DIMACS entier")
    args = parser.parse_args()
    mesure = analyser(lire_dimacs(args.cnf))
    sortie = asdict(mesure)
    sortie.update(unites=sorted(mesure.unites), paires=sorted(mesure.paires))
    print(json.dumps(sortie, ensure_ascii=False, indent=2))
