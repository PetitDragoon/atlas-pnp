"""Regrouper des clauses normalisées en quotas signés, à solutions identiques."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations
from typing import Iterable


@dataclass(frozen=True)
class Quota:
    """Le nombre de littéraux vrais dans lits doit appartenir à [bas, haut]."""

    lits: tuple[int, ...]
    bas: int
    haut: int


def _oppose(lits: tuple[int, ...]) -> tuple[int, ...]:
    """Opposer tous les signes d'un tuple trié en ordre croissant."""
    return tuple(-lit for lit in reversed(lits))


def _deux_sur_quatre(restantes: set[tuple[int, ...]]) -> list[Quota]:
    # Pour obtenir exactement deux vrais, chaque triplet doit contenir
    # au moins un littéral vrai et au moins un littéral faux.
    triplets = sorted(c for c in restantes if len(c) == 3 and _oppose(c) in restantes)
    prolongements = defaultdict(set)
    for a, b, c in triplets:
        prolongements[a, b].add(c)
        prolongements[a, c].add(b)
        prolongements[b, c].add(a)

    quotas = []
    for a, b, c in triplets:
        if (a, b, c) not in restantes:
            continue
        candidats = prolongements[a, b] & prolongements[a, c] & prolongements[b, c]
        for d in sorted(candidats):
            if d <= c:
                continue
            lits = (a, b, c, d)
            faces = set(combinations(lits, 3))
            clauses = faces | {_oppose(face) for face in faces}
            if clauses <= restantes:
                restantes.difference_update(clauses)
                quotas.append(Quota(lits, 2, 2))
                break  # Ce triplet vient d'être utilisé.
    return quotas


def _cliques_de_paires(restantes: set[tuple[int, ...]]) -> list[Quota]:
    # (a OU b) interdit que -a et -b soient vrais ensemble. Une clique
    # entière de ces incompatibilités impose au plus un littéral vrai.
    aretes = [_oppose(c) for c in restantes if len(c) == 2]
    voisins = defaultdict(set)
    for a, b in aretes:
        voisins[a].add(b)
        voisins[b].add(a)

    def priorite(arete):
        a, b = arete
        return -min(len(voisins[a]), len(voisins[b])), a, b

    quotas = []
    for a, b in sorted(aretes, key=priorite):
        if b not in voisins[a]:
            continue
        candidats = voisins[a] & voisins[b]
        if not candidats:
            continue
        clique = [a, b]
        while candidats:
            suivant = min(candidats, key=lambda v: (-len(voisins[v]), v))
            clique.append(suivant)
            candidats.intersection_update(voisins[suivant])
        lits = tuple(sorted(clique))
        for x, y in combinations(lits, 2):
            restantes.remove(_oppose((x, y)))
            voisins[x].remove(y)
            voisins[y].remove(x)
        quotas.append(Quota(lits, 0, 1))
    return quotas


def extraire(clauses: Iterable[tuple[int, ...]]) -> tuple[list[Quota], dict[str, int]]:
    """Prendre des clauses sans tautologies ni littéraux répétés.

    Les compteurs indiquent les nombres de quotas émis pour chaque famille.
    Les choix gloutons portent sur des groupes de clauses disjoints. Les
    groupes peuvent partager des variables ; leurs quotas restent conjoints.
    """
    restantes = {tuple(sorted(c)) for c in clauses}
    glace = _deux_sur_quatre(restantes)
    cliques = _cliques_de_paires(restantes)
    ordinaires = [Quota(c, 1, len(c)) for c in sorted(restantes)]
    compteurs = {
        "cliques": len(cliques),
        "deux_sur_quatre": len(glace),
        "clauses_restantes": len(ordinaires),
    }
    return glace + cliques + ordinaires, compteurs
