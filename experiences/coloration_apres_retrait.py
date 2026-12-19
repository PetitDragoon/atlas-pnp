"""Coloriabilité globale contre examen des sous-graphes induits. Python seul."""

from itertools import combinations, product


def compter(n):
    aretes = list(combinations(range(n), 2))
    plein = (1 << len(aretes)) - 1
    # Une couleur par sommet. Le premier peut toujours recevoir la couleur zéro.
    maximaux = set()
    for suite in product(range(3), repeat=n - 1):
        couleurs = (0,) + suite
        if len(set(couleurs)) == 3:
            maximaux.add(sum(1 << e for e, (i, j) in enumerate(aretes)
                             if couleurs[i] != couleurs[j]))
    # Tout coloriage qui emploie moins de trois couleurs peut être raffiné.
    oui = bytearray(plein + 1)
    for masque in maximaux:
        oui[masque] = 1
    for masque in range(plein, 0, -1):
        if oui[masque]:
            reste = masque
            while reste:
                bit = reste & -reste
                oui[masque ^ bit] = 1
                reste ^= bit
    retraits = [sum(1 << e for e, ij in enumerate(aretes) if v not in ij)
                for v in range(n)]
    faux = []
    for g, bon in enumerate(oui):
        if not bon and all(oui[g & m] for m in retraits):
            faux.append(g)
    if n == 6:
        # Un sommet universel et cinq sommets de degré trois : roue sur un C5.
        for g in faux:
            assert sorted((g & ~m).bit_count() for m in retraits) == [3]*5 + [5]
    print(n, len(maximaux), len(oui), sum(oui), len(faux))


if __name__ == "__main__":
    print("Sommets | maximaux OUI | graphes | OUI | NON dont chaque retrait est OUI")
    for taille in (5, 6, 7):
        compter(taille)
