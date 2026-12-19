"""Évaluation de la glace sur un support connu d'au plus deux états par site."""

from itertools import combinations, product
from math import prod
from random import Random

from reseau_glace import reseau


def evaluer(tables, aretes):
    """Chaque table associe à un masque des deux ports entrants son poids."""
    if any(len(t) > 2 for t in tables):
        raise ValueError("Chaque site doit avoir au plus deux états.")
    if any(not t for t in tables):
        return 0
    # Un singleton est représenté deux fois pour lire ses ports comme constants.
    # Son index est fixé à zéro pour compter son poids une seule fois.
    etats = [tuple(t) if len(t) == 2 else tuple(t) * 2 for t in tables]
    fixes = [[] if len(t) == 2 else [0] for t in tables]
    voisins = [[] for _ in tables]
    for e, (u, v) in enumerate(aretes):
        port = 1 << (e % 4)
        a, b = (bool(masque & port) for masque in etats[u])
        c, d = (bool(masque & port) for masque in etats[v])
        parite = 1 ^ a ^ c  # Une liaison entre dans exactement une de ses extrémités.
        if a != b and c != d:
            voisins[u].append((v, parite))
            voisins[v].append((u, parite))
        elif a != b:
            fixes[u].append(parite)
        elif c != d:
            fixes[v].append(parite)
        elif parite:
            return 0

    valeurs = [None] * len(tables)
    resultat = 1
    for racine in range(len(tables)):
        if valeurs[racine] is not None:
            continue
        valeurs[racine] = 0
        pile = [racine]
        orientation_imposee = None
        poids = [1, 1]
        while pile:
            u = pile.pop()
            for bit in (0, 1):
                poids[bit] *= tables[u][etats[u][valeurs[u] ^ bit]]
            for force in fixes[u]:
                exigence = valeurs[u] ^ force
                if orientation_imposee is not None and exigence != orientation_imposee:
                    return 0
                orientation_imposee = exigence
            for v, parite in voisins[u]:
                exigence = valeurs[u] ^ parite
                if valeurs[v] is None:
                    valeurs[v] = exigence
                    pile.append(v)
                elif valeurs[v] != exigence:
                    return 0
        resultat *= sum(poids) if orientation_imposee is None else poids[orientation_imposee]
    return resultat


def enumeration(tables, aretes):
    """Oracle de petite taille qui teste les flèches aux deux extrémités."""
    total = 0
    for choix in product(*tables):
        if all(((choix[u] ^ choix[v]) >> (e % 4)) & 1 for e, (u, v) in enumerate(aretes)):
            total += prod(t[masque] for t, masque in zip(tables, choix))
    return total


def controles():
    alea = Random(42)
    coords, aretes = reseau(2)
    etats = [1 << a | 1 << b for a, b in combinations(range(4), 2)]
    essais = 0
    for inclus_reference in (False, True):
        for _ in range(24):
            tables = []
            for u in range(len(coords)):
                base = (5 if u % 2 else 10) if inclus_reference else alea.choice(etats)
                autres = [a for a in etats if a != base]
                support = [base, alea.choice(autres)] if alea.random() < 0.55 else [base]
                tables.append({etat: alea.choice((-3, -1, 1, 2)) for etat in support})
            assert evaluer(tables, aretes) == enumeration(tables, aretes)
            essais += 1
    # Les quatre sites du cycle horizontal de période 2 produisent ad + bc.
    for a, b, c, d in ((2, -3, 5, 7), (4, 0, 3, 2), (1, 1, 1, 1)):
        couples = ((a, 1), (d, 1), (1, b), (1, c))
        tables = []
        for u, (x, y, k) in enumerate(coords):
            base = 5 if u % 2 else 10
            if (y, k) == (0, 0):
                p, q = couples[2 * x + u % 2]
                tables.append({base: p, base ^ 3: q})
            else:
                tables.append({base: 1})
        assert evaluer(tables, aretes) == enumeration(tables, aretes) == a * d + b * c
    print(f"{essais} comparaisons exhaustives en période 2 et trois permanents d’ordre 2 vérifiés.")


if __name__ == "__main__":
    controles()
