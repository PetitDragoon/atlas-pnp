"""Cercle de clauses ternaires uniformes avec clauses supplémentaires signées.

L'entrée contient des littéraux entiers DIMACS. L'ordre couvre les variables
présentes dans les clauses. Une sortie HORS_CLASSE laisse la décision ouverte.
"""

import argparse
from collections import Counter
from collections.abc import Iterable, Sequence
from itertools import combinations, groupby, permutations, product
import json
from operator import itemgetter
from pathlib import Path
import sys

Clause = tuple[int, ...]
Etat = tuple[int, int, int, int, int]


def _normaliser(clauses: Iterable[Iterable[int]]) -> tuple[list[int], set[Clause]]:
    variables: set[int] = set()
    formule: set[Clause] = set()
    for clause in clauses:
        lits = set(clause)
        if any(type(lit) is not int or lit == 0 for lit in lits):
            raise ValueError("Un littéral doit être un entier signé non nul.")
        variables.update(abs(lit) for lit in lits)
        if any(-lit in lits for lit in lits):
            continue
        if len(lits) > 3:
            raise ValueError("Une clause normalisée dépasse trois littéraux.")
        formule.add(tuple(sorted(lits)))
    return sorted(variables), formule


def _fenetres(ordre: Sequence[int]) -> set[Clause]:
    n = len(ordre)
    return {
        tuple(sorted({ordre[(i + j) % n] for j in range(3)}))
        for i in range(n)
    }


def _base(ordre: Sequence[int]) -> set[Clause]:
    positives = _fenetres(ordre)
    return positives | {tuple(-v for v in reversed(c)) for c in positives}


def _ordre_regulier(variables: list[int], supports: frozenset[Clause]) -> list[int] | None:
    multiplicites = Counter(p for c in supports for p in combinations(c, 2))
    voisins: dict[int, list[int]] = {v: [] for v in variables}
    for (u, v), multiplicite in multiplicites.items():
        if multiplicite == 2:
            voisins[u].append(v)
            voisins[v].append(u)
    if any(len(liste) != 2 for liste in voisins.values()):
        return None
    ordre = [variables[0], min(voisins[variables[0]])]
    visites = set(ordre)
    while len(ordre) < len(variables):
        a, b = voisins[ordre[-1]]
        suivant = b if a == ordre[-2] else a
        if suivant in visites:
            return None
        ordre.append(suivant)
        visites.add(suivant)
    if ordre[0] not in voisins[ordre[-1]] or _fenetres(ordre) != supports:
        return None
    return ordre


def _reconnaitre(variables: list[int], formule: set[Clause], stats: dict) -> list[int] | None:
    if not variables:
        return None
    if len(variables) < 5:
        for ordre in permutations(variables):
            stats["noeuds_reconnaissance"] += 1
            if _base(ordre) <= formule:
                return list(ordre)
        return None

    supports = frozenset(
        c for c in formule if len(c) == 3 and c[0] > 0
        and tuple(-v for v in reversed(c)) in formule
    )
    pile = [supports]
    while pile:
        candidats = pile.pop()
        stats["noeuds_reconnaissance"] += 1
        if len(candidats) < len(variables):
            continue
        incidents: dict[int, list[Clause]] = {v: [] for v in variables}
        for c in sorted(candidats):
            for v in c:
                incidents[v].append(c)
        if any(len(liste) < 3 for liste in incidents.values()):
            continue
        surplus = next((liste for liste in incidents.values() if len(liste) > 3), None)
        if surplus is None:
            ordre = _ordre_regulier(variables, candidats)
            if ordre is not None:
                return ordre
        else:
            # Une des quatre suppressions au moins préserve tout vrai cœur.
            pile.extend(candidats - {c} for c in reversed(surplus[:4]))
    return None


def _petit_cercle(ordre: list[int], formule: set[Clause], preuve: bool) -> dict:
    clauses = sorted(formule)
    temoins = []
    for bits in product((0, 1), repeat=len(ordre)):
        modele = {v if b else -v for v, b in zip(ordre, bits)}
        faute = next((i for i, c in enumerate(clauses) if modele.isdisjoint(c)), None)
        if faute is None:
            return {"statut": "SAT", "modele": sorted(modele, key=abs)}
        temoins.append(faute)
    refus = {"statut": "UNSAT"}
    if preuve:
        refus["preuve"] = {"methode": "enumeration", "clauses_falsifiees": temoins}
    return refus


def _decider(ordre: list[int], transversales: list[Clause], stats: dict, preuve: bool) -> dict:
    # Le bit j du masque indique que la transversale j a un littéral vrai lu.
    satisfaites = {v: [0, 0] for v in ordre}
    for j, clause in enumerate(transversales):
        for lit in clause:
            satisfaites[abs(lit)][int(lit > 0)] |= 1 << j

    initiale = [
        ((a, b, a, b, satisfaites[ordre[0]][a] | satisfaites[ordre[1]][b]), -1)
        for a, b in product((0, 1), repeat=2)
    ]
    couches: list[list[tuple[Etat, int]]] = [initiale]
    stats["etats_dp"] = len(initiale)
    for v in ordre[2:]:
        suivants = []
        for indice, ((a, b, x, y, masque), _) in enumerate(couches[-1]):
            for z in (0, 1):
                if x == y == z:
                    continue
                etat = (a, b, y, z, masque | satisfaites[v][z])
                suivants.append((etat, indice))
        # Le tri borne le coût de dédoublonnage même pour de grands masques.
        suivants.sort()
        couche = [next(groupe) for _, groupe in groupby(suivants, key=itemgetter(0))]
        couches.append(couche)
        stats["etats_dp"] += len(couche)

    plein = (1 << len(transversales)) - 1
    for indice, ((a, b, x, y, masque), _) in enumerate(couches[-1]):
        if masque != plein or x == y == a or y == a == b:
            continue
        modele = []
        for position in range(len(ordre) - 1, 0, -1):
            etat, indice = couches[position - 1][indice]
            modele.append(ordre[position] if etat[3] else -ordre[position])
        modele.append(ordre[0] if a else -ordre[0])
        return {"statut": "SAT", "modele": sorted(modele, key=abs)}

    refus = {"statut": "UNSAT"}
    if preuve:
        refus["preuve"] = {
            "methode": "tables",
            "transversales": transversales,
            "couches": [
                [[a, b, x, y, hex(m)] for (a, b, x, y, m), _ in couche]
                for couche in couches
            ],
        }
    return refus


def resoudre(clauses: Iterable[Iterable[int]], preuve: bool = False) -> dict:
    """Trouver un cercle couvrant puis décider la formule et, sur demande, tracer le refus."""
    variables, formule = _normaliser(clauses)
    stats = {"noeuds_reconnaissance": 0, "etats_dp": 0}
    ordre = _reconnaitre(variables, formule, stats)
    if ordre is None:
        return {"statut": "HORS_CLASSE", "stats": stats}
    transversales = sorted(formule - _base(ordre))
    if len(ordre) < 5:
        resultat = _petit_cercle(ordre, formule, preuve)
    else:
        resultat = _decider(ordre, transversales, stats, preuve)
    return {**resultat, "ordre": ordre, "t": len(transversales), "stats": stats}


def main() -> None:
    analyseur = argparse.ArgumentParser(description=__doc__)
    analyseur.add_argument("cnf", type=Path, help="fichier d'entrée au format DIMACS")
    analyseur.add_argument("--preuve", action="store_true", help="joindre les tables de refus au JSON")
    arguments = analyseur.parse_args()
    # Partager la lecture DIMACS déjà utilisée par les expériences du laboratoire.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "experiences"))
    from essai_localisation_parite import lire_dimacs

    try:
        resultat = resoudre(lire_dimacs(arguments.cnf), preuve=arguments.preuve)
    except (OSError, ValueError) as erreur:
        analyseur.error(str(erreur))
    print(json.dumps(resultat, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
