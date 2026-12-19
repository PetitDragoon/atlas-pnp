"""Largeur exacte d'un peigne sur les occurrences produites par encodage_hwb."""

import argparse
from itertools import accumulate
from typing import Iterator

from encodage_hwb import instance


def ordre_peigne(n: int, debut_mux: int, debut_dehors: int) -> Iterator[int]:
    """Indices dans la concaténation originale des clauses r, s, dehors."""
    q = n.bit_length()
    feuilles = 1 << q
    increment = 4 * q + 3 * (q - 1)
    yield 0
    yield debut_mux

    # Dans s, les portes ont été émises niveau par niveau, après le zéro.
    niveaux = []
    prochaine = debut_mux + 1
    for hauteur in range(1, q + 1):
        niveaux.append(prochaine)
        prochaine += 4 * (feuilles >> hauteur)

    for indice in range(feuilles):
        if 1 <= indice <= n:
            yield debut_dehors + indice - 1
            debut = 1 + (indice - 1) * increment
            yield from range(debut, debut + increment)
        # Chaque bloc dyadique qui vient de se fermer possède ses deux fils.
        fin = indice + 1
        for hauteur, niveau in enumerate(niveaux, 1):
            if fin % (1 << hauteur):
                break
            porte = niveau + 4 * ((fin >> hauteur) - 1)
            yield from range(porte, porte + 4)

    yield prochaine  # clause unitaire de sortie du multiplexeur
    yield from range(1 + n * increment, debut_mux)  # comparaisons somme = k


def largeurs(clauses, ordre: list[int]) -> tuple[int, int]:
    """Calculer séparément les maxima des préfixes et des feuilles."""
    if sorted(ordre) != list(range(len(clauses))):
        raise ValueError("L'ordre ne permute pas exactement les occurrences.")
    premiere = {}
    derniere = {}
    for position, occurrence in enumerate(ordre):
        for litteral in clauses[occurrence]:
            variable = abs(litteral)
            premiere.setdefault(variable, position)
            derniere[variable] = position

    # Une variable traverse les préfixes terminés aux positions [p, d[.
    variation = [0] * len(clauses)
    for variable, debut in premiere.items():
        variation[debut] += 1
        variation[derniere[variable]] -= 1
    prefixes = max(accumulate(variation))
    feuilles = max(
        sum(premiere[v] != derniere[v] for v in {abs(litteral) for litteral in clause})
        for clause in clauses
    )
    return prefixes, feuilles


def mesurer(n: int) -> tuple[int, ...]:
    if n < 1:
        raise ValueError("Le nombre de bits doit être positif.")
    _, _, r, s, dehors = instance(n)
    clauses = r + s + dehors
    ordre = list(ordre_peigne(n, len(r), len(r) + len(s)))
    prefixes, feuilles = largeurs(clauses, ordre)
    q = n.bit_length()
    largeur = max(prefixes, feuilles)
    borne = 3 * q + 7
    if largeur > borne:
        raise AssertionError(f"Largeur {largeur} supérieure à {borne} pour n={n}")
    return n, q, len(clauses), prefixes, feuilles, largeur, borne


if __name__ == "__main__":
    analyseur = argparse.ArgumentParser(description=__doc__)
    analyseur.add_argument("n", nargs="*", type=int, default=[6, 16, 32, 40, 64, 128, 256])
    print("n\tq\tclauses\tpréfixes\tfeuilles\tlargeur\t3q+7")
    for taille in analyseur.parse_args().n:
        print(*mesurer(taille), sep="\t")
