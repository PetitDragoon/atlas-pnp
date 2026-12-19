"""Contrôle du support effectif du montage C et des coefficients après élagage."""

import json
from collections import Counter
from itertools import permutations
from math import factorial

from glace_projection_permanent import ETATS, polynome
from glace_trois_etats import CELLULE, EN_X, EN_Y, VERTICALE, projection


def support(table):
    return sum(poids != 0 for poids in table)


def indices_grille(m):
    """Pour chaque case, sites A de ligne et B de colonne dans l'ordre du générateur."""
    n = 2 * m + 4
    for j in range(1, m + 1):
        for i in range(1, m + 1):
            a = 2 * (j * n + i)
            b = 2 * (((n - 1) * n + j) * n + i) + 1
            yield i, j, a, b


def elaguer(m, tables):
    nouvelles = tables.copy()
    for i, j, a, b in indices_grille(m):
        for bord_impose, site, ref in ((i == 1, a, EN_X | EN_Y),
                                      (j == 1, b, CELLULE | VERTICALE)):
            if bord_impose:
                table = list(nouvelles[site])
                assert table[ETATS.index(ref)] == 1
                table[ETATS.index(ref)] = 0
                nouvelles[site] = tuple(table)
    return nouvelles


def sonder_etats(m, tables, aretes):
    """Fixe un état physique à la fois et recompte toutes ses extensions."""
    nombre = 0
    for i, j, a, b in indices_grille(m):
        descriptions = (
            (a, i, EN_X | EN_Y, EN_X | VERTICALE, EN_X | CELLULE),
            (b, j, CELLULE | VERTICALE, VERTICALE | EN_Y, CELLULE | EN_Y),
        )
        for site, position, reference, transfert, suite in descriptions:
            cas = ((0, position - 1), (transfert, 1), (suite, m - position))
            for renversement, choix in cas:
                etat = ETATS.index(reference ^ renversement)
                poids = tables[site][etat]
                if poids == 0:
                    assert choix == 0
                    continue
                copie = tables.copy()
                copie[site] = tuple(poids if t == etat else 0 for t in range(6))
                termes = polynome(copie, aretes)
                assert sum(termes.values()) == choix * factorial(m - 1)
                assert all(c == 1 for c in termes.values())
                nombre += 1
    return nombre


def verifier_montage(m):
    tables, aretes = projection(m)
    reduites = elaguer(m, tables)
    attendu = Counter(tuple(enumerate(p)) for p in permutations(range(m)))
    avant = polynome(tables, aretes)
    apres = polynome(reduites, aretes)
    assert avant == attendu == apres
    declares = sum(support(table) == 3 for table in tables)
    atteints = sum(support(table) == 3 for table in reduites)
    assert (declares, atteints) == (2 * m * (m - 1), 2 * m * max(0, m - 2))
    sondes = sonder_etats(m, tables, aretes) if m <= 4 else 0
    return dict(ordre=m, periode=2 * m + 4, ternaires_declares=declares,
                ternaires_apres_elagage=atteints, monomes=len(apres),
                coefficients=sorted(set(apres.values())), etats_sondes=sondes)


def controle_signe():
    # Une boucle inutilisée peut porter un facteur 2 − 1 ou 1 − 1.
    m = 3
    n = 2 * m + 4
    tables, aretes = projection(m)
    tables = elaguer(m, tables)
    balises = ((m, 0), (m, 1))
    for x in range(n):
        for s, ref in ((0, EN_X | EN_Y), (1, CELLULE | VERTICALE)):
            site = 2 * ((2 * n + n - 1) * n + x) + s
            assert support(tables[site]) == 1 and tables[site][ETATS.index(ref)] == 1
            ligne = [0] * 6
            ligne[ETATS.index(ref)] = balises[0] if (x, s) == (0, 0) else 1
            ligne[ETATS.index(ref ^ (CELLULE | EN_X))] = balises[1] if (x, s) == (0, 0) else 1
            tables[site] = tuple(ligne)

    marques = polynome(tables, aretes)
    attendu = Counter(tuple(enumerate(p)) for p in permutations(range(m)))
    assert marques == Counter(tuple(sorted(terme + (b,))) for terme in attendu for b in balises)
    controles = []
    for c0, c1 in ((2, -1), (1, -1)):
        resultat = Counter()
        for terme, coeff in marques.items():
            balise = terme[-1]
            assert balise in balises
            resultat[terme[:-1]] += coeff * (c0, c1)[balise[1]]
        assert set(resultat) == set(attendu)
        assert all(resultat[terme] == (c0 + c1) * attendu[terme] for terme in attendu)
        controles.append(dict(poids=[c0, c1], monomes_avant_collecte=len(marques),
                              coefficients_apres_collecte=sorted(set(resultat.values()))))
    return controles


if __name__ == "__main__":
    print(json.dumps(dict(montage=[verifier_montage(m) for m in range(1, 7)],
                          controles_signes=controle_signe()), indent=2))
