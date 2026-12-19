"""Vérifier les retraits sur les DIMACS archivés avec le DPLL générique de CYC-0045."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0045"))
from solveur import chercher_modele
from verifier import lire_dimacs, verifier_modele


def controler():
    temoins = Path(__file__).resolve().parent / "temoins"
    controles = {}
    for fichier in sorted(temoins.glob("*.cnf")):
        n, clauses = lire_dimacs(fichier)
        maximum = total = 0
        for i, clause in enumerate(clauses):
            restantes = clauses[:i] + clauses[i + 1:]
            modele, cout = chercher_modele(n, restantes)
            verifier_modele(n, restantes, modele)
            if set(modele["model"]) & clause:
                raise ValueError("Le modèle doit falsifier la clause supprimée.")
            noeuds = cout["noeuds_recherche_modele"]
            maximum = max(maximum, noeuds)
            total += noeuds
            if i == 0:
                premier = modele
        controles[fichier.name] = dict(retraits_valides=len(clauses), variables=n,
                                        noeuds_DPLL_total=total, noeuds_DPLL_max=maximum,
                                        modele_sans_premiere_clause=premier)
    return controles


if __name__ == "__main__":
    print(json.dumps(controler(), indent=2))
