"""Le permanent sur le réseau Ih avec trois états autorisés par site (binôme C)."""

import json
from collections import Counter
from itertools import permutations

from glace_projection_permanent import ETATS, polynome
from reseau_glace import reseau


CELLULE, EN_X, EN_Y, VERTICALE = 1, 2, 4, 8
A, B = 0, 1


def projection(m):
    """Renvoie les six poids de chaque site du tore et toutes ses liaisons."""
    if m < 1:
        raise ValueError("Une matrice d’ordre positif est requise.")
    n = 2 * m + 4
    coords, aretes = reseau(n)
    tables = {}

    def placer(type_site, x, y, k, renversements, variable=None):
        site = (type_site, x, y, k)
        assert site not in tables
        reference = EN_X | EN_Y if type_site == A else CELLULE | VERTICALE
        poids = {reference ^ renverse: 1 for renverse in renversements}
        if variable is not None:
            poids[reference ^ (EN_X | VERTICALE)] = variable
        assert poids.keys() <= set(ETATS) and 1 <= len(poids) <= 3
        tables[site] = tuple(poids.get(etat, 0) for etat in ETATS)

    for j in range(1, m + 1):
        placer(B, 0, j, 0, [VERTICALE | EN_X])
        for i in range(1, m + 1):
            ligne, colonne = [0], [0, VERTICALE | EN_Y]
            if i < m:
                ligne.append(EN_X | CELLULE)
                placer(B, i, j, 0, [0, CELLULE | EN_X])
            if j < m:
                colonne.append(CELLULE | EN_Y)
                placer(A, i, j, n - 1, [0, EN_Y | CELLULE])
            placer(A, i, j, 0, ligne, variable=(j - 1, i - 1))
            placer(B, i, j, n - 1, colonne)

    # Chaque retour emprunte sa propre colonne, puis sa propre ligne.
    for i in range(1, m + 1):
        placer(A, i, 0, n - 1, [EN_Y | VERTICALE])
        placer(B, i, 0, n - 2, [VERTICALE | EN_Y])
        for t in range(1, i):
            placer(A, i, t, n - 2, [EN_Y | CELLULE])
            placer(B, i, t, n - 2, [CELLULE | EN_Y])
        placer(A, i, i, n - 2, [EN_Y | VERTICALE])
        placer(B, i, i, n - 3, [VERTICALE | EN_X])
        for t in range(1, i):
            placer(A, t, i, n - 3, [EN_X | CELLULE])
            placer(B, t, i, n - 3, [CELLULE | EN_X])
        placer(A, 0, i, n - 3, [EN_X | VERTICALE])
        for k in range(n - 4, 0, -1):
            placer(B, k % 2, i, k, [VERTICALE | EN_X])
            placer(A, 1 - k % 2, i, k, [EN_X | VERTICALE])

    fonds = [tuple(int(etat == ref) for etat in ETATS)
             for ref in (EN_X | EN_Y, CELLULE | VERTICALE)]
    entieres = [tables.get((v % 2, x, y, k), fonds[v % 2])
                for v, (x, y, k) in enumerate(coords)]
    return entieres, aretes


def experience(m):
    tables, aretes = projection(m)
    histogramme = Counter(sum(p != 0 for p in t) for t in tables)
    assert histogramme[3] == 2 * m * (m - 1)
    obtenu = polynome(tables, aretes)
    assert obtenu == Counter(tuple(enumerate(p)) for p in permutations(range(m)))
    return dict(ordre=m, periode=2 * m + 4, sites=len(tables), liaisons=len(aretes),
                tailles_des_supports=dict(sorted(histogramme.items())),
                monomes=len(obtenu), coefficients=sorted(set(obtenu.values())))


if __name__ == "__main__":
    print(json.dumps([experience(m) for m in range(1, 6)], indent=2))
