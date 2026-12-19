"""Reconnaître une parité gardée dont un fil intérieur sert aussi au décor."""

import argparse
import json
from pathlib import Path

from essai_localisation_parite import lire_dimacs, localiser
from localiser_parite import MAX_PRIVES
from projections_sat import projeter
from tomographie_parite import analyser


def _groupes_ancres(voisins, fil, exterieur):
    """Énumérer les intérieurs connexes contenant fil après retrait du lien."""
    def explorer(interieur, bord, attente):
        # Chaque voisin en attente devra rejoindre soit l'intérieur, soit le bord.
        if len(interieur) + len(bord) + len(attente) > MAX_PRIVES + 4:
            return
        if not attente:
            if len(bord) == 4:
                yield interieur, bord
            return
        v = min(attente)
        reste = attente - {v}
        if len(bord) < 4:
            yield from explorer(interieur, bord | {v}, reste)
        if len(interieur) < MAX_PRIVES and exterieur not in voisins[v]:
            nouveaux = voisins[v] - interieur - bord
            yield from explorer(interieur | {v}, bord, reste | nouveaux)

    yield from explorer({fil}, set(), voisins[fil] - {exterieur})


def localiser_avec_derivation(clauses):
    """Renvoyer chaque explication à une liaison binaire, indices en base zéro.

    Les quatre ports sont ceux du compteur après retrait hypothétique de la
    clause de dérivation. Le support décrit le bloc sur son vrai bord de cinq
    variables dans la formule complète, dans l'ordre du champ « bord ».
    """
    voisins = {}
    incidences = {}
    for i, clause in enumerate(clauses):
        noms = {abs(lit) for lit in clause}
        for nom in noms:
            incidences.setdefault(nom, set()).add(i)
            voisins.setdefault(nom, set()).update(noms - {nom})

    trouves = []
    for numero, clause in enumerate(clauses):
        if len(clause) != 2:
            continue
        a, b = map(abs, clause)
        # Une autre occurrence commune maintiendrait le contact après le retrait.
        if a == b or len(incidences[a] & incidences[b]) != 1:
            continue
        for fil, exterieur in ((a, b), (b, a)):
            if len(incidences[exterieur]) == 1:
                continue
            for interieur, ports in _groupes_ancres(voisins, fil, exterieur):
                indices = set().union(*(incidences[v] for v in interieur)) - {numero}
                # Chacun des quatre voisins doit aussi apparaître dans le décor.
                if any(incidences[v] <= indices for v in ports):
                    continue
                bloc = [clauses[i] for i in sorted(indices)]
                quatre = tuple(sorted(ports))
                verdict = analyser(bloc, quatre)
                if verdict["statut"] != "exact":
                    continue
                role = verdict["candidats"][0]
                cinq = tuple(sorted(ports | {fil}))
                trouves.append(dict(
                    indices=frozenset(indices), derivation=numero, fil=fil,
                    exterieur=exterieur, ports=quatre, garde=role["garde"],
                    active=role["active"], parite=role["parite"], bord=cinq,
                    support=frozenset(projeter(bloc, cinq)),
                ))
    return trouves


def diagnostic_fichier(chemin):
    """Chercher les deux types de blocs sur la même formule, clauses en base un."""
    clauses = lire_dimacs(chemin)
    isoles, _, _, _ = localiser(clauses)
    blocs_isoles = [
        dict(clauses=sorted(i + 1 for i in indices), ports=ports, **role)
        for indices, (ports, role) in isoles.items()
    ]
    derives = []
    for bloc in localiser_avec_derivation(clauses):
        derives.append(dict(
            clauses=sorted(i + 1 for i in bloc["indices"]),
            clause_derivation=bloc["derivation"] + 1,
            fil=bloc["fil"], exterieur=bloc["exterieur"], ports=bloc["ports"],
            garde=bloc["garde"], active=bloc["active"], parite=bloc["parite"],
            bord=bloc["bord"], support=sorted(bloc["support"]),
        ))
    return dict(
        blocs_isoles=sorted(blocs_isoles, key=lambda bloc: bloc["clauses"]),
        blocs_avec_derivation=derives,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", required=True, type=Path, help="fichier DIMACS à examiner")
    print(json.dumps(diagnostic_fichier(parser.parse_args().cnf), ensure_ascii=False, indent=2))
