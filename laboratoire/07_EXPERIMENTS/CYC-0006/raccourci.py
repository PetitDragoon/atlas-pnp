"""Tester séparément l'arrêt au premier ordre qui satisfait la borne promise."""

from collections.abc import Iterable
from dataclasses import replace
from time import perf_counter

from choix import choisir
from regle import Selection, selectionner


def selection_certifiee(clauses: Iterable[Iterable[int]]) -> Selection:
    """Accepter un certificat de largeur vérifiée avant la recherche par séparateurs."""
    debut = perf_counter()
    occurrences = tuple(tuple(c) for c in clauses)
    if any(len(c) > 3 for c in occurrences):
        raise ValueError("Une occurrence de largeur au plus trois est requise.")
    k = 3 * (len(occurrences) + 1).bit_length() + 9
    premier = choisir(occurrences)
    if premier.format == "krom" or premier.largeur_induite <= 5 * (k + 1) - 1:
        methode = "krom" if premier.format == "krom" else "largeur_certifiee"
        return Selection(premier.format, premier.noeuds, premier.ordre, premier.largeur_induite,
                         perf_counter() - debut, methode, k, 0)
    plan = selectionner(occurrences)
    return replace(plan, duree_choix_s=perf_counter() - debut)
