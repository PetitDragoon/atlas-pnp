"""Décider des quotas signés par coupure de deux variables et élimination locale."""

from collections import defaultdict, deque
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import combinations, product
from typing import TypedDict

from contraintes_quotas import Quota


Graphe = dict[int, set[int]]
Etape = tuple[int, tuple[int, ...]]
Bits = tuple[bool, ...]


class Bilan(TypedDict):
    coupures_testees: int
    ancres: list[int] | None
    affectations_ancres: int
    max_voisins: int | None


def _coupures(graphe: Graphe) -> Iterator[tuple[int, ...]]:
    """Omettre les coupes dont aucun premier sommet ne peut avoir degré ≤ 2."""
    minimum = min((len(voisins) for voisins in graphe.values()), default=0)
    if minimum <= 2:
        yield ()
        for sommet in graphe:
            yield (sommet,)
    elif minimum == 3:
        ancres = {v for voisins in graphe.values() if len(voisins) == 3 for v in voisins}
        for sommet in sorted(ancres):
            yield (sommet,)

    if minimum > 4:
        return
    if minimum == 4:
        # Un premier sommet doit perdre deux de ses quatre voisins. Il n'y a
        # qu'au plus six telles paires par sommet du cercle, même après renommage.
        paires = dict.fromkeys(
            paire for voisins in graphe.values() if len(voisins) == 4
            for paire in combinations(sorted(voisins), 2)
        )
        for adjacentes in (True, False):
            for a, b in paires:
                if (b in graphe[a]) == adjacentes:
                    yield a, b
        return

    for a, voisins in graphe.items():
        for b in voisins:
            if a < b:
                yield a, b
    for a, b in combinations(graphe, 2):
        if b not in graphe[a]:
            yield a, b


def _ordre(graphe: Graphe, ancres: tuple[int, ...]) -> list[Etape] | None:
    restants = {v: voisins.difference(ancres) for v, voisins in graphe.items()
                if v not in ancres}
    file = deque(v for v, voisins in restants.items() if len(voisins) <= 2)
    ordre = []
    while file:
        v = file.popleft()
        if v not in restants:
            continue
        voisins = tuple(sorted(restants.pop(v)))
        ordre.append((v, voisins))
        if len(voisins) == 2:
            a, b = voisins
            restants[a].add(b)
            restants[b].add(a)
        for voisin in voisins:
            restants[voisin].remove(v)
            if len(restants[voisin]) <= 2:
                file.append(voisin)
    return None if restants else ordre


@dataclass
class _Facteur:
    variables: tuple[int, ...]
    permis: set[Bits]

    def accepte(self, valeurs: dict[int, bool]) -> bool:
        return tuple(valeurs[v] for v in self.variables) in self.permis


def _restreindre(quota: Quota, ancres: dict[int, bool]) -> _Facteur:
    libres = tuple(lit for lit in quota.lits if abs(lit) not in ancres)
    fixes = sum(ancres[abs(lit)] == (lit > 0) for lit in quota.lits if abs(lit) in ancres)
    permis = set()
    for bits in product((False, True), repeat=len(libres)):
        vrais = fixes + sum(bit == (lit > 0) for lit, bit in zip(libres, bits))
        if quota.bas <= vrais <= quota.haut:
            permis.add(bits)
    return _Facteur(tuple(map(abs, libres)), permis)


def _resoudre_branche(quotas: list[Quota], ordre: list[Etape],
                      ancres: dict[int, bool]) -> dict[int, bool] | None:
    rang = {v: i for i, (v, _) in enumerate(ordre)}
    paquets: dict[int, list[_Facteur]] = defaultdict(list)

    def ranger(facteur: _Facteur) -> None:
        # Une relation universelle, y compris la constante vraie, est acquise.
        if len(facteur.permis) != 1 << len(facteur.variables):
            premier = min(facteur.variables, key=rang.__getitem__)
            paquets[premier].append(facteur)

    for quota in quotas:
        facteur = _restreindre(quota, ancres)
        if not facteur.permis:
            return None
        ranger(facteur)

    temoins = []
    for v, voisins in ordre:
        facteurs = paquets.pop(v, [])
        choix: dict[Bits, bool] = {}
        for bits in product((False, True), repeat=len(voisins)):
            valeurs = dict(zip(voisins, bits))
            for valeur in (False, True):
                valeurs[v] = valeur
                if all(facteur.accepte(valeurs) for facteur in facteurs):
                    choix[bits] = valeur
                    break
        if not choix:
            return None
        ranger(_Facteur(voisins, set(choix)))
        temoins.append((v, voisins, choix))

    modele = ancres.copy()
    for v, voisins, choix in reversed(temoins):
        modele[v] = choix[tuple(modele[u] for u in voisins)]
    return modele


def essayer_elimination(quotas: Iterable[Quota]) -> tuple[str, dict[int, bool] | None, Bilan]:
    """Décider une composante de quotas normalisés, ou renvoyer HORS_CLASSE."""
    quotas = list(quotas)
    bilan: Bilan = dict(coupures_testees=0, ancres=None, affectations_ancres=0,
                        max_voisins=None)
    # Un quota crée une clique. Six sommets laissent au moins K4 après la coupure.
    if any(len(quota.lits) > 5 for quota in quotas):
        return "HORS_CLASSE", None, bilan
    graphe: Graphe = {}
    for quota in quotas:
        variables = tuple(map(abs, quota.lits))
        for v in variables:
            graphe.setdefault(v, set())
        for a, b in combinations(variables, 2):
            graphe[a].add(b)
            graphe[b].add(a)

    for ancres in _coupures(graphe):
        bilan["coupures_testees"] += 1
        ordre = _ordre(graphe, ancres)
        if ordre is None:
            continue
        bilan["ancres"] = list(ancres)
        bilan["max_voisins"] = max((len(voisins) for _, voisins in ordre), default=0)
        for bits in product((False, True), repeat=len(ancres)):
            bilan["affectations_ancres"] += 1
            modele = _resoudre_branche(quotas, ordre, dict(zip(ancres, bits)))
            if modele is not None:
                return "SAT", modele, bilan
        return "UNSAT", None, bilan
    return "HORS_CLASSE", None, bilan
