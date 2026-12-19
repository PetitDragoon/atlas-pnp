"""Sélectionner un arbre et un format exact en ne lisant que les clauses."""

from collections import deque
from collections.abc import Iterable
from dataclasses import dataclass
from time import perf_counter

from choix import Plan, choisir, graphe_primal, planifier_ordre
from separateurs import ordre_secours


@dataclass(frozen=True, slots=True)
class Selection(Plan):
    methode: str
    seuil: int
    taille_coeur: int


def coeur(graphe: dict[int, set[int]], k: int) -> set[int]:
    """Le sous-graphe restant a degré minimum au moins k+1."""
    degres = {v: len(voisins) for v, voisins in graphe.items()}
    file = deque(v for v, d in degres.items() if d <= k)
    while file:
        v = file.popleft()
        del degres[v]
        for u in graphe[v]:
            if u in degres:
                degres[u] -= 1
                if degres[u] == k:
                    file.append(u)
    return set(degres)


def selectionner(clauses: Iterable[Iterable[int]]) -> Selection:
    debut = perf_counter()
    occurrences = tuple(tuple(c) for c in clauses)
    if any(len(c) > 3 for c in occurrences):
        raise ValueError("La règle attend des clauses de largeur au plus trois.")
    # bit_length(m+1) = ceil(log2(m+2)).
    k = 3 * (len(occurrences) + 1).bit_length() + 9
    plan = choisir(occurrences)
    taille_coeur = 0
    if plan.format == "krom":
        methode = "krom"
    elif plan.largeur_induite <= k:
        methode = "degre"
    else:
        graphe = graphe_primal(occurrences)
        taille_coeur = len(coeur(graphe, k))
        if taille_coeur:
            methode = "hors_promesse_coeur"
        else:
            ordre = ordre_secours(graphe, k)
            if ordre is None:
                methode = "hors_promesse_separateur"
            else:
                candidat = planifier_ordre(occurrences, ordre)
                if candidat.largeur_induite > 5 * (k + 1) - 1:
                    raise AssertionError("L’ordre du séparateur dépasse sa borne.")
                if candidat.largeur_induite < plan.largeur_induite:
                    plan = candidat
                    methode = "separateur"
                else:
                    methode = "degre_apres_separateur"
    return Selection(plan.format, plan.noeuds, plan.ordre, plan.largeur_induite,
                     perf_counter() - debut, methode, k, taille_coeur)
