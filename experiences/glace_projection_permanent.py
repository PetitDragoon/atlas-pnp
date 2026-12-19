"""Projection du permanent sur le tore Ih à six poids par site (CYC-0042)."""

from collections import Counter, deque
from itertools import combinations, permutations
from math import prod

from reseau_glace import reseau


# Un état identifie, parmi les quatre types du générateur, les deux entrants.
ETATS = tuple((1 << a) | (1 << b) for a, b in combinations(range(4), 2))
ENTRANTS = tuple(sum(1 << i for i, e in enumerate(ETATS) if e & (1 << t))
                 for t in range(4))
UN = 1


def table_site(m, x, y, k, site_b, liberer_ligne=False):
    """Les six poids sont 0, 1 ou le couple (ligne, colonne) désignant X_ij."""
    n = 2 * m
    ligne = y == (-(k % 2)) % n
    colonne = y == ((k % 2 - 1) if site_b else -(k % 2)) % n
    if liberer_ligne and k == 0 and y == 1:
        assert n >= 4 and not colonne
        ligne = True
    poids = []
    # Référence A -> B sur les types 0/2 et B -> A sur les types 1/3.
    h_avant, v_avant, h_apres, v_apres = (0, 2, 1, 3) if site_b else (1, 3, 0, 2)
    for etat in ETATS:
        h, v = (bool(etat & (1 << t)) for t in (h_avant, v_avant))
        hh, vv = (not (etat & (1 << t)) for t in (h_apres, v_apres))
        assert h + v == hh + vv
        transmission = (h, v) == (hh, vv)
        choix = (h, v, hh, vv) == (0, 1, 1, 0)
        retour = (h, v, hh, vv) == (1, 0, 0, 1)
        if ligne and colonne:
            assert not site_b
            if k < m and x < m and choix:
                poids.append((k, x))
            elif (k < m and x == k + m) or (x < m and k == x + m):
                poids.append(int(retour))
            elif k == x and k >= m:
                poids.append(int(choix))
            else:
                poids.append(int(transmission))
        else:
            poids.append(int(transmission and (ligne or not h) and (colonne or not v)))
    return tuple(poids)


def projection(m, liberer_ligne=False):
    if m < 1:
        raise ValueError("Une matrice d’ordre positif est requise.")
    coords, aretes = reseau(2 * m)
    tables = [table_site(m, x, y, k, s % 2, liberer_ligne)
              for s, (x, y, k) in enumerate(coords)]
    return tables, aretes


def polynome(tables, aretes):
    """Compte les monômes des tables à poids 0, 1 ou X_ij représenté par (i, j)."""
    voisins = [[None] * 4 for _ in tables]
    for e, (a, b) in enumerate(aretes):
        t = e % 4
        assert voisins[a][t] is None and voisins[b][t] is None
        voisins[a][t], voisins[b][t] = b, a
    domaines = [sum(1 << i for i, p in enumerate(table) if p != 0) for table in tables]
    if not all(domaines):
        return Counter()
    variables = [v for v, table in enumerate(tables) if any(isinstance(p, tuple) for p in table)]
    termes = Counter()

    def chercher(domaines, a_visiter):
        file = deque(a_visiter)
        while file:
            u = file.popleft()
            for t, v in enumerate(voisins[u]):
                entrants = ENTRANTS[t]
                avant = domaines[v]
                if not domaines[u] & entrants:
                    domaines[v] &= entrants
                elif not domaines[u] & ~entrants:
                    domaines[v] &= ~entrants
                if not domaines[v]:
                    return
                if domaines[v] != avant:
                    file.append(v)
        candidat = min((i for i, d in enumerate(domaines) if d.bit_count() > 1),
                       key=lambda i: domaines[i].bit_count(), default=None)
        if candidat is None:
            choix = (tables[v][domaines[v].bit_length() - 1] for v in variables)
            termes[tuple(sorted(p for p in choix if isinstance(p, tuple)))] += 1
            return
        restant = domaines[candidat]
        while restant:
            etat = restant & -restant
            restant ^= etat
            suite = domaines.copy()
            suite[candidat] = etat
            chercher(suite, (candidat,))

    chercher(domaines, range(len(tables)))
    return termes


def experience(m):
    tables, aretes = projection(m)
    obtenu = polynome(tables, aretes)
    attendu = Counter(tuple(enumerate(p)) for p in permutations(range(m)))
    assert obtenu == attendu
    matrice = [[(2 * i - j + 1) * (i + j + 2) for j in range(m)] for i in range(m)]
    valeur = sum(c * prod(matrice[i][j] for i, j in terme) for terme, c in obtenu.items())
    return dict(ordre=m, periode=2 * m, sites=len(tables), liaisons=len(aretes),
                monomes=len(obtenu), coefficient_max=max(obtenu.values()), valeur_signee=valeur)


if __name__ == "__main__":
    import json

    mesures = [experience(m) for m in range(1, 6)]
    libre = polynome(*projection(2, liberer_ligne=True))
    normal = polynome(*projection(2))
    assert libre == Counter({terme: 2 * c for terme, c in normal.items()})
    print(json.dumps(dict(projections=mesures, controle_ligne_liberee=dict(
        ordre=2, nombre_de_monomes=len(libre), coefficients=list(libre.values()))),
        ensure_ascii=False, indent=2))
