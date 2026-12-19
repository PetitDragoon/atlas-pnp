"""Choisir un format et un arbre binaire à partir des seules occurrences."""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from heapq import heapify, heappop, heappush
from time import perf_counter


Noeud = tuple[int, int]


@dataclass(frozen=True, slots=True)
class Plan:
    """Postordre strict : (-1, occurrence) ou (indice gauche, indice droit)."""

    format: str
    noeuds: tuple[Noeud, ...]
    ordre: tuple[int, ...]
    largeur_induite: int | None
    duree_choix_s: float = field(compare=False)

    @property
    def racine(self) -> int | None:
        return len(self.noeuds) - 1 if self.noeuds else None


def graphe_primal(clauses: Iterable[Iterable[int]]) -> dict[int, set[int]]:
    """Relier les variables distinctes qui figurent dans une même clause."""
    voisins: dict[int, set[int]] = {}
    for clause in clauses:
        portee = set(map(abs, clause))
        if 0 in portee:
            raise ValueError("Un littéral signé doit être non nul.")
        for v in portee:
            voisins.setdefault(v, set()).update(portee - {v})
    return voisins


def _eliminer(
    voisins: dict[int, set[int]], v: int, tas: list[tuple[int, int]] | None = None
) -> int:
    sac_restant = voisins.pop(v)
    for u in sac_restant:
        adj = voisins[u]
        ancien_degre = len(adj)
        adj.update(sac_restant)
        adj.remove(u)
        adj.remove(v)
        if tas is not None and len(adj) != ancien_degre:
            heappush(tas, (len(adj), u))
    return len(sac_restant)


def _ordre_min_degre(voisins: dict[int, set[int]]) -> tuple[tuple[int, ...], int]:
    tas = [(len(adj), v) for v, adj in voisins.items()]
    heapify(tas)
    ordre = []
    largeur = 0
    while tas:
        degre, v = heappop(tas)
        if v not in voisins or len(voisins[v]) != degre:
            continue
        ordre.append(v)
        largeur = max(largeur, degre)
        _eliminer(voisins, v, tas)
    return tuple(ordre), largeur


def _peigne(occurrences: Sequence[int]) -> tuple[Noeud, ...]:
    noeuds = []
    for i in occurrences:
        feuille = len(noeuds)
        noeuds.append((-1, i))
        if feuille:
            noeuds.append((feuille - 1, feuille))
    return tuple(noeuds)


def _postordre(noeuds: list[Noeud], racine: int) -> tuple[Noeud, ...]:
    # Itératif même pour un arbre d'élimination de profondeur linéaire.
    parcours = []
    pile = [racine]
    while pile:
        indice = pile.pop()
        parcours.append(indice)
        gauche, droit = noeuds[indice]
        if gauche >= 0:
            pile.extend((gauche, droit))
    parcours.reverse()
    indices = {ancien: nouveau for nouveau, ancien in enumerate(parcours)}
    resultat = []
    for indice in parcours:
        gauche, droit = noeuds[indice]
        resultat.append((-1, droit) if gauche == -1 else (indices[gauche], indices[droit]))
    return tuple(resultat)


def _arbre_buckets(
    portees: Sequence[frozenset[int]], occurrences: Sequence[int], ordre: Sequence[int]
) -> tuple[Noeud, ...]:
    if not occurrences:
        return ()
    noeuds = []
    rang = {v: i for i, v in enumerate(ordre)}
    buckets: list[list[int]] = [[] for _ in ordre]
    portees_buckets: list[set[int]] = [set() for _ in ordre]
    racines = []

    def deposer(noeud: int, portee: set[int]) -> None:
        if portee:
            pivot = min(portee)
            buckets[pivot].append(noeud)
            portees_buckets[pivot].update(portee)
        else:
            racines.append(noeud)

    def unir(groupe: list[int], debut: int, fin: int) -> int:
        if fin - debut == 1:
            return groupe[debut]
        milieu = (debut + fin) // 2
        gauche = unir(groupe, debut, milieu)
        droit = unir(groupe, milieu, fin)
        noeuds.append((gauche, droit))
        return len(noeuds) - 1

    for i in occurrences:
        feuille = len(noeuds)
        noeuds.append((-1, i))
        deposer(feuille, {rang[v] for v in portees[i]})
    for pivot, groupe in enumerate(buckets):
        if groupe:
            racine = unir(groupe, 0, len(groupe))
            # Tous les sous-arbres du bucket sont maintenant réunis. Le pivot
            # n'apparaît plus à l'extérieur et peut être oublié dans la portée.
            residu = portees_buckets[pivot]
            residu.remove(pivot)
            deposer(racine, residu)
    racine = unir(racines, 0, len(racines))
    return _postordre(noeuds, racine)


def choisir(clauses: Iterable[Iterable[int]]) -> Plan:
    """Choisir sur la largeur brute ; trier les littéraux par valeur signée.

    Les indices d'entrée départagent les occurrences à clé identique.
    En format dense, les identifiants numériques départagent les degrés égaux.
    La conjonction vide admet le plan Krom sans nœud.
    """
    return _planifier(clauses, None)


def planifier_ordre(clauses: Iterable[Iterable[int]], ordre: Iterable[int]) -> Plan:
    """Construire le plan dense d'un ordre fourni et mesurer sa largeur induite."""
    return _planifier(clauses, ordre)


def _planifier(clauses: Iterable[Iterable[int]], ordre_fourni: Iterable[int] | None) -> Plan:
    debut = perf_counter()
    canoniques = [tuple(sorted(clause)) for clause in clauses]
    if any(0 in clause for clause in canoniques):
        raise ValueError("Un littéral signé doit être non nul.")
    occurrences = sorted(range(len(canoniques)), key=canoniques.__getitem__)
    if ordre_fourni is None and all(len(clause) <= 2 for clause in canoniques):
        return Plan("krom", _peigne(occurrences), (), None, perf_counter() - debut)
    portees = [frozenset(map(abs, clause)) for clause in canoniques]
    voisins = graphe_primal(portees)
    if ordre_fourni is None:
        ordre, largeur = _ordre_min_degre(voisins)
    else:
        ordre = tuple(ordre_fourni)
        if len(ordre) != len(voisins) or set(ordre) != set(voisins):
            raise ValueError("L'ordre doit énumérer chaque variable exactement une fois.")
        largeur = max((_eliminer(voisins, v) for v in ordre), default=0)
    noeuds = _arbre_buckets(portees, occurrences, ordre)
    return Plan("dense", noeuds, ordre, largeur, perf_counter() - debut)
