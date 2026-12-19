"""Mesurer les interfaces de deux familles faciles indexées par les arêtes de K_m."""

from itertools import combinations
import json
from math import comb
from functools import reduce
from operator import or_

from representations import rang_binaire


def largeur_optimale(interfaces: list[int]) -> int:
    """DP exhaustive sur les bipartitions des feuilles d'un arbre binaire."""
    plein = len(interfaces) - 1
    meilleurs = [0] * (plein + 1)
    for feuilles in range(1, plein + 1):
        ancre = feuilles & -feuilles
        if ancre == feuilles:
            meilleurs[feuilles] = interfaces[feuilles]
            continue
        autres = feuilles ^ ancre
        droite = autres
        cout = len(interfaces)
        while droite:
            gauche = feuilles ^ droite
            cout = min(cout, max(meilleurs[gauche], meilleurs[droite]))
            droite = (droite - 1) & autres
        meilleurs[feuilles] = max(cout, interfaces[feuilles])
    return meilleurs[plein]


def controler(m: int) -> dict:
    formes = [(1 << i) | (1 << j) for i, j in combinations(range(m), 2)]
    nombre = len(formes)
    plein = (1 << nombre) - 1
    rangs = [
        rang_binaire([v for i, v in enumerate(formes) if (s >> i) & 1])
        for s in range(plein + 1)
    ]
    interfaces = [rangs[s] + rangs[plein ^ s] - rangs[plein] for s in range(plein + 1)]
    coupes = [s for s in range(plein + 1) if nombre <= 3 * s.bit_count() <= 2 * nombre]
    supports = [
        reduce(or_, (v for i, v in enumerate(formes) if (s >> i) & 1), 0)
        for s in range(plein + 1)
    ]
    interfaces_ou = [(supports[s] & supports[plein ^ s]).bit_count() for s in range(plein + 1)]
    borne = next(r for r in range(m) if 3 * comb(r + 1, 2) >= nombre)
    resultats = {}
    for nom, profil, minimum in (("egalites", interfaces, borne), ("disjonctions", interfaces_ou, borne + 1)):
        if nom == "egalites":
            solutions = sum(all((x & f).bit_count() % 2 == 0 for f in formes) for x in range(1 << m))
            attendu = 2
        else:
            solutions = sum(all(x & f for f in formes) for x in range(1 << m))
            attendu = m + 1
        observe = min(profil[s] for s in coupes)
        if solutions != attendu or observe < minimum:
            raise ValueError((nom, m, solutions, observe, minimum))
        resultats[nom] = dict(solutions=solutions, borne_demontree=minimum,
                              minimum_sur_les_coupes_equilibrees=observe,
                              largeur_optimale=largeur_optimale(profil) if m <= 5 else None)
    return dict(sommets=m, clauses=nombre, coupes_orientees_equilibrees=len(coupes), familles=resultats)


if __name__ == "__main__":
    print(json.dumps([controler(m) for m in range(3, 7)], ensure_ascii=False, indent=2))
