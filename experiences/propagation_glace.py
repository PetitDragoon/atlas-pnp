"""Fermeture des observations sous la règle de deux entrées et deux sorties."""

from collections import deque
from collections.abc import Mapping, Sequence


def incidences_sites(
    n_sites: int, aretes: Sequence[tuple[int, int]]
) -> list[list[tuple[int, int]]]:
    """Associe à chaque site ses couples (indice de liaison, bit entrant)."""
    if n_sites < 0:
        raise ValueError("Le nombre de sites doit être positif ou nul.")
    incidences = [[] for _ in range(n_sites)]
    for indice, extremites in enumerate(aretes):
        for bit, site in enumerate(extremites):
            if not 0 <= site < n_sites:
                raise ValueError("Extrémité de liaison hors du graphe.")
            incidences[site].append((indice, bit))
    if any(len(liaisons) != 4 for liaisons in incidences):
        raise ValueError("Chaque site doit porter quatre liaisons.")
    return incidences


def fermeture(
    aretes: Sequence[tuple[int, int]],
    incidences: Sequence[Sequence[tuple[int, int]]],
    observations: Mapping[int, int],
) -> dict[int, int] | None:
    """Épuise les déductions locales ou renvoie None dès une contradiction."""
    for indice, bit in observations.items():
        if not 0 <= indice < len(aretes) or bit not in (0, 1):
            raise ValueError("Indice de liaison ou bit d'orientation invalide.")
    file = deque(observations.items())
    orientations = {}
    entrees = [0] * len(incidences)
    sorties = [0] * len(incidences)
    while file:
        indice, bit = file.popleft()
        if indice in orientations:
            if orientations[indice] != bit:
                return None
            continue
        orientations[indice] = bit
        tete = aretes[indice][bit]
        queue = aretes[indice][1 - bit]
        entrees[tete] += 1
        sorties[queue] += 1
        if entrees[tete] > 2 or sorties[queue] > 2:
            return None
        if entrees[tete] == 2:
            for liaison, bit_entrant in incidences[tete]:
                if liaison not in orientations:
                    file.append((liaison, 1 - bit_entrant))
        if sorties[queue] == 2:
            for liaison, bit_entrant in incidences[queue]:
                if liaison not in orientations:
                    file.append((liaison, bit_entrant))
    return orientations
