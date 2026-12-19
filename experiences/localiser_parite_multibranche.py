"""Localiser un compteur à quatre ports dont des fils servent aussi au décor."""

import argparse
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path

from essai_localisation_parite import lire_dimacs
from localiser_parite import MAX_PRIVES
from projections_sat import projeter
from resumer_liaisons_parite import liaisons_signees, resumer_liaisons
from tomographie_parite import analyser


def _propositions(clauses):
    voisins = defaultdict(set)
    forts = defaultdict(set)
    incidences = defaultdict(set)
    variables = []
    for i, clause in enumerate(clauses):
        noms = {abs(lit) for lit in clause}
        variables.append(noms)
        for v in noms:
            autres = noms - {v}
            voisins[v].update(autres)
            incidences[v].add(i)
            # Seule une binaire à deux noms peut être un branchement extérieur.
            if len(clause) != 2 or len(noms) != 2:
                forts[v].update(autres)

    def examiner(interieur, voisins_reunis, forts_reunis, incidentes):
        limites = voisins_reunis - interieur
        imposes = forts_reunis - interieur
        if len(imposes) > 4 or len(limites) < 4:
            return
        # Tout voisin, port ou borne de branchement, est aussi cité au décor.
        if any(incidences[v] <= incidentes for v in limites):
            return
        # Les trois données d'une parité gardée varient dans les deux sens :
        # un port de polarité unique dans le bloc ne peut servir que de garde.
        signes = {lit for i in incidentes for lit in clauses[i] if abs(lit) in limites}
        un_seul_signe = {v for v in limites if v not in signes or -v not in signes}
        if len(limites - un_seul_signe) < 3 or len(imposes & un_seul_signe) > 1:
            return
        for complement in combinations(sorted(limites - imposes), 4 - len(imposes)):
            ports = imposes.union(complement)
            if len(ports & un_seul_signe) > 1:
                continue
            bornes = limites - ports
            liaisons = []
            indices = set()
            for i in incidentes:
                rencontre = variables[i] & bornes
                if rencontre:
                    # Tous les voisins via des clauses non binaires sont imposés.
                    borne, = rencontre
                    prise, = variables[i] - rencontre
                    liaisons.append((i, prise, borne))
                else:
                    indices.add(i)
            yield frozenset(indices), tuple(sorted(ports)), tuple(sorted(liaisons))

    def etendre(interieur, voisins_reunis, forts_reunis, incidentes, exclus):
        # Cet ensemble ne peut que croître ; il doit tenir dans 6 privés + 4 ports.
        if len(interieur | forts_reunis) > MAX_PRIVES + 4:
            return
        yield from examiner(interieur, voisins_reunis, forts_reunis, incidentes)
        if len(interieur) == MAX_PRIVES:
            return
        # Chaque ensemble connexe a une seule branche : dans les branches
        # suivantes, les voisins déjà essayés ici sont définitivement exclus.
        exclus = set(exclus)
        for v in sorted(voisins_reunis - interieur - exclus):
            yield from etendre(interieur | {v}, voisins_reunis | voisins[v],
                               forts_reunis | forts[v], incidentes | incidences[v], exclus)
            exclus.add(v)

    precedents = set()
    for racine in sorted(voisins):
        yield from etendre({racine}, voisins[racine], forts[racine], incidences[racine],
                           precedents)
        precedents.add(racine)


def localiser_multibranche(clauses):
    """Chercher un intérieur connexe d'au plus six variables et quatre ports.

    Chaque clause du bloc touche l'intérieur. Les autres occurrences des fils
    intérieurs sont des binaires vers des variables du décor, hors du bloc.
    La table rendue conserve ensemble les valeurs des ports et des fils
    branchés. Les indices des clauses commencent à zéro.
    """
    trouves = []
    for indices, ports, liaisons in _propositions(clauses):
        bloc = [clauses[i] for i in sorted(indices)]
        verdict = analyser(bloc, ports)
        if verdict["statut"] != "exact":
            continue
        role, = verdict["candidats"]
        prises = {prise for _, prise, _ in liaisons}
        bord = tuple(sorted(prises.union(ports)))
        trouves.append(dict(indices=indices, ports=ports, garde=role["garde"],
                            active=role["active"], parite=role["parite"], liaisons=liaisons,
                            bord=bord, support=frozenset(projeter(bloc, bord))))
    return trouves


def diagnostic_fichier(chemin):
    clauses = lire_dimacs(chemin)
    sortie = []
    for bloc in localiser_multibranche(clauses):
        resume = resumer_liaisons(bloc["ports"], bloc["bord"], bloc["support"],
                                 liaisons_signees(clauses, bloc["liaisons"]))
        sortie.append(dict(
            clauses=sorted(i + 1 for i in bloc["indices"]), ports=bloc["ports"],
            garde=bloc["garde"], active=bloc["active"], parite=bloc["parite"],
            liaisons=[dict(clause=i + 1, prise=t, borne=z) for i, t, z in bloc["liaisons"]],
            bord=bloc["bord"], support=sorted(bloc["support"]),
            conditions_exterieures={"".join(map(str, mot)): termes for mot, termes in resume.items()},
        ))
    return sortie


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", required=True, type=Path, help="fichier DIMACS à examiner")
    print(json.dumps(diagnostic_fichier(parser.parse_args().cnf), ensure_ascii=False, indent=2))
