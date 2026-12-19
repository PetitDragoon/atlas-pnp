"""Repérage de blocs dans une CNF à littéraux entiers signés et indices base 0."""

from collections import defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import combinations, product


Clause = tuple[int, ...]
Bloc = frozenset[int]


@dataclass(frozen=True)
class _Porte:
    # La sortie signée vaut le OU des deux entrées signées, y compris pour
    # une porte ET d'origine normalisée par les lois de De Morgan.
    entrees: frozenset[int]
    sortie: int
    clauses: Bloc


@dataclass(frozen=True)
class _Etage:
    entrees: frozenset[int]  # noms des variables, sans signe
    sortie: int             # nom de la variable, sans signe
    variables: frozenset[int]
    clauses: Bloc


def _portes(formule: list[Clause]) -> Iterator[_Porte]:
    binaires = defaultdict(list)
    for indice, clause in enumerate(formule):
        if len(clause) == 2 and abs(clause[0]) != abs(clause[1]):
            binaires[frozenset(clause)].append(indice)

    for indice, clause in enumerate(formule):
        if len(clause) != 3 or len(set(map(abs, clause))) != 3:
            continue
        for position, oppose_sortie in enumerate(clause):
            sortie = -oppose_sortie
            gauche, droite = clause[:position] + clause[position + 1:]
            premier = binaires.get(frozenset((sortie, -gauche)), ())
            second = binaires.get(frozenset((sortie, -droite)), ())
            for i, j in product(premier, second):
                yield _Porte(frozenset((gauche, droite)), sortie,
                             frozenset((indice, i, j)))


def _etages(formule: list[Clause]) -> Iterator[_Etage]:
    par_entrees = defaultdict(list)
    for porte in _portes(formule):
        par_entrees[porte.entrees].append(porte)

    for entrees, portes in par_entrees.items():
        opposees = frozenset(-v for v in entrees)
        noms_entrees = frozenset(map(abs, entrees))
        for premiere, seconde in product(portes, par_entrees.get(opposees, ())):
            # Les deux ordres décrivent la même paire.
            if abs(premiere.sortie) >= abs(seconde.sortie):
                continue
            liaison = frozenset((-premiere.sortie, -seconde.sortie))
            for derniere in par_entrees.get(liaison, ()):
                sortie = abs(derniere.sortie)
                variables = noms_entrees | set(map(abs, liaison)) | {sortie}
                indices = premiere.clauses | seconde.clauses | derniere.clauses
                if len(variables) == 5 and len(indices) == 9:
                    yield _Etage(noms_entrees, sortie, variables, indices)


def candidats_portes(clauses: Iterable[Iterable[int]]) -> set[Bloc]:
    """Rend les motifs à deux étages XOR privés et une garde sur leur sortie.

    Un candidat a six variables privées et quatre variables de bord (les
    trois entrées et la garde). Une variable est de bord si une autre clause
    de la formule la cite. Tous les indices se rapportent à la liste reçue.
    """
    formule = [tuple(clause) for clause in clauses]
    occurrences = defaultdict(set)
    for indice, clause in enumerate(formule):
        for litteral in clause:
            occurrences[abs(litteral)].add(indice)

    par_sortie = defaultdict(set)
    for etage in _etages(formule):
        par_sortie[etage.sortie].add(etage)

    candidats = set()
    for etages in par_sortie.values():
        for second in etages:
            for liaison in second.entrees:
                for premier in par_sortie.get(liaison, ()):
                    if premier.variables & second.variables != {liaison}:
                        continue
                    variables = premier.variables | second.variables
                    donnees = premier.entrees | (second.entrees - {liaison})
                    circuit = premier.clauses | second.clauses
                    for indice in occurrences[second.sortie] - circuit:
                        garde = formule[indice]
                        if len(garde) != 2:
                            continue
                        externe = set(map(abs, garde)) - variables
                        if len(externe) != 1:
                            continue
                        candidat = circuit | {indice}
                        bord = {
                            v for v in variables | externe
                            if not occurrences[v].issubset(candidat)
                        }
                        if bord == donnees | externe:
                            candidats.add(candidat)
    return candidats


def candidats_degres(clauses: Iterable[Iterable[int]]) -> set[Bloc]:
    """Teste la clique au-dessus de la première rupture maximale de degré."""
    formule = [tuple(clause) for clause in clauses]
    voisins = defaultdict(set)
    binaires = {}
    for indice, clause in enumerate(formule):
        if len(clause) != 2:
            continue
        gauche, droite = map(abs, clause)
        if gauche != droite:
            voisins[gauche].add(droite)
            voisins[droite].add(gauche)
            binaires[indice] = (gauche, droite)

    niveaux = sorted({len(ensemble) for ensemble in voisins.values()})
    if len(niveaux) < 2:
        return set()
    _, seuil = max(zip(niveaux, niveaux[1:]), key=lambda paire: paire[1] - paire[0])
    clique = {v for v, adjacents in voisins.items() if len(adjacents) >= seuil}
    if any(v not in voisins[u] for u, v in combinations(clique, 2)):
        return set()
    internes = {i for i, (u, v) in binaires.items() if u in clique and v in clique}
    return {frozenset(range(len(formule))) - internes}
