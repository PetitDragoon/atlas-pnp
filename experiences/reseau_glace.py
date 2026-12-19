"""Graphe périodique de la glace Ih idéale et projections de flèches révélées."""

from collections import Counter
from collections.abc import Mapping, Sequence


def reseau(n: int) -> tuple[list[tuple[int, int, int]], list[tuple[int, int]]]:
    """Construit n³ cellules A–B, avec alternance des couches de période deux."""
    if n < 2 or n % 2:
        raise ValueError("La taille doit être paire et au moins égale à 2.")

    def site_b(x: int, y: int, k: int) -> int:
        return (((k % n) * n + y % n) * n + x % n) * 2 + 1

    coords = []
    aretes = []
    for k in range(n):
        d = -1 if k % 2 == 0 else 1
        for y in range(n):
            for x in range(n):
                a = len(coords)
                coords.extend([(x, y, k), (x, y, k)])
                for b in (site_b(x, y, k), site_b(x + d, y, k),
                          site_b(x, y + d, k), site_b(x, y, k - 1)):
                    aretes.append((a, b))
    return coords, aretes


def projections(
    coords: list[tuple[int, int, int]],
    aretes: list[tuple[int, int]],
    observations: dict[int, int],
) -> tuple[bool, bool]:
    """Teste les sites, puis chaque tranche x, y ou k en plus des sites."""
    entrees = [0] * len(coords)
    sorties = [0] * len(coords)
    for e, bit in observations.items():
        a, b = aretes[e]
        queue, tete = (a, b) if bit else (b, a)
        sorties[queue] += 1
        entrees[tete] += 1
    if max(entrees) > 2 or max(sorties) > 2:
        return False, False

    # À travers chaque tranche, le flux révélé doit pouvoir être compensé
    # par les liaisons encore libres sur son bord.
    flux = Counter()
    libres = Counter()
    for e, (a, b) in enumerate(aretes):
        bit = observations.get(e)
        for axe, (u, v) in enumerate(zip(coords[a], coords[b])):
            if u == v:
                continue
            if bit is None:
                libres[axe, u] += 1
                libres[axe, v] += 1
            else:
                signe = 1 if bit else -1
                flux[axe, u] -= signe
                flux[axe, v] += signe
    return True, all(abs(valeur) <= libres[tranche] for tranche, valeur in flux.items())


def composante_en_defaut(
    n_sites: int, aretes: list[tuple[int, int]], observations: dict[int, int]
) -> tuple[int, int] | None:
    """Renvoie la taille et le flux entrant net de la plus petite composante en défaut."""
    voisins = [[] for _ in range(n_sites)]
    flux = [0] * n_sites
    for e, (a, b) in enumerate(aretes):
        bit = observations.get(e)
        if bit is None:
            voisins[a].append(b)
            voisins[b].append(a)
        else:
            queue, tete = (a, b) if bit else (b, a)
            flux[queue] -= 1
            flux[tete] += 1

    defaut = None
    visites = [False] * n_sites
    for depart in range(n_sites):
        if visites[depart]:
            continue
        visites[depart] = True
        pile = [depart]
        taille = 0
        flux_net = 0
        while pile:
            site = pile.pop()
            taille += 1
            flux_net += flux[site]
            for voisin in voisins[site]:
                if not visites[voisin]:
                    visites[voisin] = True
                    pile.append(voisin)
        if flux_net and (defaut is None or taille < defaut[0]):
            defaut = (taille, flux_net)
    return defaut


def sens_force(
    n_sites: int,
    aretes: list[tuple[int, int]],
    observations: dict[int, int],
    temoin: Sequence[int] | Mapping[int, int],
    e: int,
) -> tuple[int | None, set[int]]:
    """Pour un prolongement valide, teste si la liaison cachée e est réversible."""
    if e in observations:
        raise ValueError("La liaison testée doit être cachée.")
    bit = temoin[e]
    tete, queue = aretes[e][bit], aretes[e][1 - bit]
    sorties = [[] for _ in range(n_sites)]
    for indice, bouts in enumerate(aretes):
        if indice != e and indice not in observations:
            sens = temoin[indice]
            sorties[bouts[1 - sens]].append(bouts[sens])

    atteints = {tete}
    pile = [tete]
    while pile:
        site = pile.pop()
        if site == queue:
            return None, set()
        for voisin in sorties[site]:
            if voisin not in atteints:
                atteints.add(voisin)
                pile.append(voisin)
    return bit, atteints


def temoins(
    coords: list[tuple[int, int, int]], aretes: list[tuple[int, int]]
) -> dict[str, tuple[set[int], list[tuple[int, int]]]]:
    """Construit deux bords entièrement révélés, avec un dernier bit inversé."""
    regions = {
        "couche": {i for i, (_, _, k) in enumerate(coords) if k == 0},
        "anneau": {i for i, (_, y, k) in enumerate(coords) if y == k == 0},
    }
    resultat = {}
    for nom, region in regions.items():
        bord = {
            e: int(e % 4 in (0, 2))
            for e, (a, b) in enumerate(aretes) if (a in region) != (b in region)
        }
        derniere = next(reversed(bord))
        if nom == "anneau":
            for e in reversed(bord):
                candidat = bord.copy()
                candidat[e] ^= 1
                if projections(coords, aretes, candidat)[1]:
                    derniere = e
                    break
        bit_final = 1 - bord.pop(derniere)
        resultat[nom] = region, [*bord.items(), (derniere, bit_final)]
    return resultat
