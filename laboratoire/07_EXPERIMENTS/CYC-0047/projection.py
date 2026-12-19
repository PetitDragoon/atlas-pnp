"""Projeter une forêt par résolutions des feuilles, avec les pivots dans la forêt."""
from collections import defaultdict
from dataclasses import dataclass

from commun import HorsDomaine, noms_publics


@dataclass
class Foret:
    parents: list[int | None]
    ordre: list[int]
    bords: list[set[int]]


def decouvrir(clauses, ports):
    noms = noms_publics(ports)
    occurrences = defaultdict(list)
    bords = []
    for i, clause in enumerate(clauses):
        bord = set()
        for lit in clause:
            if abs(lit) in noms:
                bord.add(lit)
            else:
                occurrences[abs(lit)].append((i, lit))
        bords.append(bord)
    voisins = [[] for _ in clauses]
    for pivot, lignes in occurrences.items():
        if len(lignes) != 2:
            raise HorsDomaine("Le pivot de résolution doit figurer exactement deux fois.")
        (u, a), (v, b) = lignes
        if a != -b or u == v:
            raise HorsDomaine("Deux clauses distinctes et des signes opposés sont requis.")
        voisins[u].append((v, pivot))
        voisins[v].append((u, pivot))

    ordre = []
    parents = [None] * len(clauses)
    entrants = {}
    for racine in range(len(clauses)):
        if racine in entrants:
            continue
        entrants[racine] = None
        pile = [racine]
        while pile:
            u = pile.pop()
            ordre.append(u)
            for v, pivot in voisins[u]:
                if pivot == entrants[u]:
                    continue
                if v in entrants:
                    raise HorsDomaine("La projection par les feuilles exige une forêt.")
                parents[v] = u
                entrants[v] = pivot
                pile.append(v)
    return Foret(parents, ordre, bords)


def projeter(foret):
    """Éliminer chaque pivot par son unique résolvant et conserver les clauses de racine."""
    bords = [set(c) for c in foret.bords]
    relation = []
    for v in reversed(foret.ordre):
        parent = foret.parents[v]
        bord = bords[v]
        if parent is None:
            if not any(-lit in bord for lit in bord):
                relation.append(frozenset(bord))
        else:
            bords[parent].update(bord)
            bord.clear()
    return tuple(relation)
