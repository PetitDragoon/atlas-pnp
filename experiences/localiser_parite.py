"""Localisation structurelle de blocs de CNF ayant exactement quatre ports."""

from collections.abc import Iterator, Sequence


MAX_PRIVES = 6


def _interieurs_quatre_ports(voisins: dict[int, set[int]]) -> Iterator[set[int]]:
    """Énumérer les petits intérieurs connexes depuis leur plus petit nom."""
    for racine in voisins:
        pile = [({racine}, set(), voisins[racine])]
        while pile:
            interieur, ports, a_classer = pile.pop()
            # Chaque voisin rencontré doit finir parmi les privés ou les ports.
            if len(interieur) + len(ports) + len(a_classer) > MAX_PRIVES + 4:
                continue
            if not a_classer:
                if len(ports) == 4:
                    yield interieur
                continue

            v = min(a_classer)
            reste = a_classer - {v}
            if len(ports) < 4:
                pile.append((interieur, ports | {v}, reste))
            if v > racine and len(interieur) < MAX_PRIVES:
                etendu = interieur | {v}
                nouveaux = voisins[v] - etendu - ports
                pile.append((etendu, ports, reste | nouveaux))


def candidats_quatre_ports(clauses: Sequence[tuple[int, ...]]) -> set[frozenset[int]]:
    """Renvoie les indices (base zéro) des clauses touchant chaque bloc candidat."""
    voisins: dict[int, set[int]] = {}
    incidences: dict[int, list[int]] = {}
    for indice, clause in enumerate(clauses):
        noms = set(map(abs, clause))
        for v in noms:
            voisins.setdefault(v, set()).update(noms - {v})
            incidences.setdefault(v, []).append(indice)

    return {
        frozenset(i for v in interieur for i in incidences[v])
        for interieur in _interieurs_quatre_ports(voisins)
    }
