"""Prolongement exact d'orientations partielles avec deux entrées par site."""

from collections import deque
from collections.abc import Mapping, Sequence


def _saturer(
    voisins: list[list[int]],
    destinations: list[int],
    capacites: list[int],
    source: int,
    puits: int,
    objectif: int,
) -> bool:
    """Dinic itératif. Chaque chemin contient un arc de liaison de capacité un."""
    valeur = 0
    while valeur < objectif:
        niveaux = [-1] * len(voisins)
        niveaux[source] = 0
        file = deque([source])
        while file and niveaux[puits] < 0:
            site = file.popleft()
            for arc in voisins[site]:
                suivant = destinations[arc]
                if capacites[arc] and niveaux[suivant] < 0:
                    niveaux[suivant] = niveaux[site] + 1
                    file.append(suivant)
        if niveaux[puits] < 0:
            return False

        curseurs = [0] * len(voisins)
        chemin = []
        site = source
        while valeur < objectif:
            if site == puits:
                for arc in chemin:
                    capacites[arc] -= 1
                    capacites[arc ^ 1] += 1
                valeur += 1
                chemin.clear()
                site = source
                continue
            while curseurs[site] < len(voisins[site]):
                arc = voisins[site][curseurs[site]]
                suivant = destinations[arc]
                if capacites[arc] and niveaux[suivant] == niveaux[site] + 1:
                    chemin.append(arc)
                    site = suivant
                    break
                curseurs[site] += 1
            else:
                if site == source:
                    break
                site = destinations[chemin.pop() ^ 1]
                curseurs[site] += 1
    return True


def prolongement(
    n_sites: int,
    aretes: Sequence[tuple[int, int]],
    observations: Mapping[int, int],
) -> tuple[int, ...] | None:
    """Renvoie un témoin complet ou None si les observations sont incompatibles.

    Pour une liaison (u, v), le bit 0 pointe vers u et le bit 1 vers v.
    Les indices commencent à zéro. Chaque liaison parallèle conserve son indice.
    """
    if n_sites < 0:
        raise ValueError("Le nombre de sites doit être positif ou nul.")
    sens = [-1] * len(aretes)
    entrees = [0] * n_sites
    for u, v in aretes:
        if not (0 <= u < n_sites and 0 <= v < n_sites):
            raise ValueError("Extrémité de liaison hors du graphe.")
    for indice, bit in observations.items():
        if not 0 <= indice < len(aretes) or bit not in (0, 1):
            raise ValueError("Indice de liaison ou bit d'orientation invalide.")
        sens[indice] = bit
        entrees[aretes[indice][bit]] += 1
    if len(aretes) != 2 * n_sites or any(nombre > 2 for nombre in entrees):
        return None

    cachees = []
    for indice, (u, v) in enumerate(aretes):
        if sens[indice] == -1:
            bit = int(entrees[v] < entrees[u])
            sens[indice] = bit
            entrees[aretes[indice][bit]] += 1
            cachees.append(indice)
    objectif = sum(max(0, nombre - 2) for nombre in entrees)
    if objectif == 0:
        return tuple(sens)

    source, puits = n_sites, n_sites + 1
    voisins: list[list[int]] = [[] for _ in range(n_sites + 2)]
    destinations: list[int] = []
    capacites: list[int] = []

    def ajouter_arc(depart: int, arrivee: int, capacite: int) -> int:
        arc = len(destinations)
        voisins[depart].append(arc)
        voisins[arrivee].append(arc + 1)
        destinations.extend((arrivee, depart))
        capacites.extend((capacite, 0))
        return arc

    arcs_liaisons = []
    for indice in cachees:
        liaison = aretes[indice]
        bit = sens[indice]
        # Inverser cette flèche transfère une entrée de sa tête à sa queue.
        arcs_liaisons.append(ajouter_arc(liaison[bit], liaison[1 - bit], 1))
    for site, nombre in enumerate(entrees):
        if nombre > 2:
            ajouter_arc(source, site, nombre - 2)
        elif nombre < 2:
            ajouter_arc(site, puits, 2 - nombre)
    if not _saturer(voisins, destinations, capacites, source, puits, objectif):
        return None
    for indice, arc in zip(cachees, arcs_liaisons):
        if capacites[arc] == 0:
            sens[indice] ^= 1
    return tuple(sens)
