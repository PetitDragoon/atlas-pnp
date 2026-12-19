"""Résoudre par flot entier les quotas après fixation des variables de branchement."""

from collections import defaultdict, deque
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from contraintes_quotas import Quota
from flot_glace import _saturer


@dataclass(frozen=True)
class Plan:
    quotas: tuple[Quota, ...]
    branchements: tuple[int, ...]
    # Une variable libre donne une unité à sa ligne fausse ou vraie.
    # Une extrémité absente représente l'option de ne contribuer à aucune ligne.
    choix: tuple[tuple[int, int | None, int | None], ...]


def preparer(quotas: Sequence[Quota]) -> Plan:
    occurrences = defaultdict(list)
    for ligne, quota in enumerate(quotas):
        for lit in quota.lits:
            if lit == 0:
                raise ValueError("Un littéral de quota doit être non nul.")
            occurrences[abs(lit)].append((ligne, lit > 0))

    # Complémenter une ligne change le signe de tous ses littéraux en même temps.
    # Deux occurrences d'une variable doivent avoir des signes finaux opposés.
    voisins = [[] for _ in quotas]
    for variable in sorted(occurrences):
        sites = occurrences[variable]
        if len(sites) == 2:
            (i, signe_i), (j, signe_j) = sites
            if i != j:
                inverser = signe_i == signe_j
                voisins[i].append((j, inverser))
                voisins[j].append((i, inverser))

    flips: dict[int, bool] = {}
    for racine in range(len(quotas)):
        if racine in flips:
            continue
        flips[racine] = False
        file = deque([racine])
        while file:
            i = file.popleft()
            for j, inverser in voisins[i]:
                if j not in flips:
                    flips[j] = flips[i] ^ inverser
                    file.append(j)

    orientes = []
    for i, quota in enumerate(quotas):
        if flips[i]:
            taille = len(quota.lits)
            quota = Quota(lits=tuple(-lit for lit in quota.lits),
                          bas=taille - quota.haut, haut=taille - quota.bas)
        orientes.append(quota)

    branchements = []
    choix = []
    for variable in sorted(occurrences):
        sites = occurrences[variable]
        # Un fil de flot distribue une seule unité. Les variables de degré
        # supérieur ou dont les signes sont incompatibles sont fixées avant le flot.
        if len(sites) > 2:
            branchements.append(variable)
            continue
        extremites = {signe ^ flips[i]: i for i, signe in sites}
        if len(extremites) != len(sites):
            branchements.append(variable)
            continue
        choix.append((variable, extremites.get(False), extremites.get(True)))
    return Plan(tuple(orientes), tuple(branchements), tuple(choix))


def resoudre_flot(plan: Plan, fixes: Mapping[int, bool], *, compteurs=None) -> dict[int, bool] | None:
    """Prolonger les valeurs fixées en une solution, ou constater l'infaisabilité."""
    if any(v <= 0 or bit not in (0, 1) for v, bit in fixes.items()):
        raise ValueError("Une fixation doit associer un nom positif à un bit.")
    if any(v not in fixes for v in plan.branchements):
        raise ValueError("Toutes les variables de branchement doivent être fixées.")

    bornes = []
    for quota in plan.quotas:
        acquis = libres = 0
        for lit in quota.lits:
            if abs(lit) in fixes:
                acquis += fixes[abs(lit)] == (lit > 0)
            else:
                libres += 1
        bas = max(0, quota.bas - acquis)
        haut = min(libres, quota.haut - acquis)
        if bas > haut:
            return None
        bornes.append((bas, haut))

    fils = [(v, f, t) for v, f, t in plan.choix if v not in fixes]
    minimum_total = sum(bas for bas, _ in bornes)
    if minimum_total > len(fils):
        return None
    solution = {v: bool(bit) for v, bit in fixes.items()}
    if not fils:
        return solution

    # Les lignes, puis les fils, puis un collecteur et les deux bornes du flot.
    collecteur = len(bornes) + len(fils)
    source, puits = collecteur + 1, collecteur + 2
    voisins: list[list[int]] = [[] for _ in range(puits + 1)]
    destinations: list[int] = []
    capacites: list[int] = []

    def arc(depart: int, arrivee: int, capacite: int) -> int:
        indice = len(destinations)
        voisins[depart].append(indice)
        voisins[arrivee].append(indice + 1)
        destinations.extend((arrivee, depart))
        capacites.extend((capacite, 0))
        return indice

    vrais = []
    for noeud, (v, faux, vrai) in enumerate(fils, start=len(bornes)):
        arc(source, noeud, 1)
        arc(noeud, collecteur if faux is None else faux, 1)
        vers_vrai = arc(noeud, collecteur if vrai is None else vrai, 1)
        vrais.append((v, vers_vrai))
    for i, (bas, haut) in enumerate(bornes):
        arc(i, puits, bas)
        arc(i, collecteur, haut - bas)
    # Les arcs directs lignes → puits et celui du collecteur ont exactement
    # autant de capacité que l'objectif. Chaque minimum doit donc être rempli.
    arc(collecteur, puits, len(fils) - minimum_total)
    if compteurs is not None:
        compteurs["calculs_flot"] += 1
    if not _saturer(voisins, destinations, capacites, source, puits, len(fils)):
        return None
    solution.update((v, capacites[indice] == 0) for v, indice in vrais)
    return solution
