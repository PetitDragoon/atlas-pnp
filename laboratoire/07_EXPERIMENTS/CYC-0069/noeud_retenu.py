"""Exactitude du test numérique au centre -1, égalités de subdivision côté lignes."""
from itertools import product
from math import prod


def evaluer(non: bool, origine: bool) -> int:
    somme = 0
    for x in product((0, 1), repeat=4):
        # Slots anciens 0,2 pour la première clause et son connecteur.
        # Slots anciens 1,3 pour la deuxième clause et son connecteur.
        # Les deux clauses fixent 1 puis 0. Pour NON, leurs connecteurs
        # sont les deux ports du même ancien tenseur d'égalité.
        if x[0] != 1 or x[1] != 0 or (non and x[2] != x[3]):
            continue
        z = x if origine else (0, -x[0], -x[1], -x[2])
        somme += prod((1-z[i]) * (1-z[j]) + z[i] * z[j] for i, j in [(0, 2), (1, 3)])
    return somme


def main() -> None:
    for non, attendu in ((True, 0), (False, 1)):
        resultat = evaluer(non, True)
        centre = evaluer(non, False)
        assert resultat == attendu and 0 < centre < 2**12
        print("NON" if non else "OUI", "origine", resultat, "centre −1", centre)


if __name__ == "__main__":
    main()
