"""Mesurer r+d pour la CNF « au plus une lampe éteinte », sur les clauses brutes."""

from collections import defaultdict
from itertools import combinations, product
import json

from lampes import reduire, satisfait


def propager(clauses, fixes):
    """Clôture par unités seules. None indique une contradiction, [] le succès."""
    valeurs = dict(fixes)
    while True:
        residu = []
        unites = set()
        for clause in clauses:
            if any(valeurs.get(abs(lit)) == (lit > 0) for lit in clause):
                continue
            libres = tuple(lit for lit in clause if abs(lit) not in valeurs)
            if not libres:
                return None
            residu.append(libres)
            if len(libres) == 1:
                unites.add(libres[0])
        if not unites:
            return residu
        if any(-lit in unites for lit in unites):
            return None
        valeurs.update((abs(lit), lit > 0) for lit in unites)
        clauses = residu


def deficience_maximale(residu):
    """Maximum, par composante, du nombre de clauses sans représentant distinct."""
    voisins = [tuple(abs(lit) for lit in clause) for clause in residu]
    occurrences = defaultdict(list)
    for indice, variables in enumerate(voisins):
        for variable in variables:
            occurrences[variable].append(indice)

    restantes = set(range(len(residu)))
    maximum = 0
    while restantes:
        composante = [restantes.pop()]
        explorees = set()
        for indice in composante:
            for variable in voisins[indice]:
                if variable in explorees:
                    continue
                explorees.add(variable)
                for autre in occurrences[variable]:
                    if autre in restantes:
                        restantes.remove(autre)
                        composante.append(autre)

        representants = {}

        def augmenter(indice, vues):
            for variable in voisins[indice]:
                if variable in vues:
                    continue
                vues.add(variable)
                if variable not in representants or augmenter(representants[variable], vues):
                    representants[variable] = indice
                    return True
            return False

        for indice in composante:
            augmenter(indice, set())
        maximum = max(maximum, len(composante) - len(representants))
    return maximum


def mesurer(p):
    noms = range(1, p + 1)
    source = list(combinations(noms, 2))
    _, brutes, u, v = reduire(p, source)
    residu = propager(brutes, {u: True, v: True})
    assert residu == source, (p, residu)

    nombre_modeles = 0
    for mot in product((False, True), repeat=p):
        accepte = satisfait(source, mot)
        assert accepte == (mot.count(False) <= 1), (p, mot)
        nombre_modeles += accepte

    pire_par_support = {}
    contradictions = succes = non_terminaux = 0
    for ternaire in product((None, False, True), repeat=p):
        fixes = {x: bit for x, bit in zip(noms, ternaire) if bit is not None}
        branche = propager(residu, fixes)
        d = 0
        if branche is None:
            contradictions += 1
        elif not branche:
            succes += 1
        else:
            non_terminaux += 1
            d = deficience_maximale(branche)
        support = tuple(fixes)
        pire_par_support[support] = max(pire_par_support.get(support, 0), d)

    couts = [len(support) + pire for support, pire in pire_par_support.items()]
    optimum = min(couts)
    assert len(couts) == 2**p and optimum == p - 3, (p, optimum)
    return dict(p=p, clauses=len(source), mots=2**p, modeles=nombre_modeles,
                supports=len(couts), restrictions=3**p, contradictions=contradictions,
                succes=succes, non_terminaux=non_terminaux,
                deficience_initiale=pire_par_support[()], minimum_r_plus_d=optimum)


if __name__ == "__main__":
    print(json.dumps([mesurer(p) for p in range(3, 10)], indent=2))
