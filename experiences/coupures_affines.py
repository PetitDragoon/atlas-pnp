"""Compare la table de vérité d'un système affine et la formule de ses rangs."""

import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from representations import rang_binaire


def solutions(colonnes: tuple[int, ...], second_membre: int) -> list[int]:
    """Énumère les vecteurs binaires satisfaisant Hx = b."""
    resultat = []
    for affectation in range(1 << len(colonnes)):
        image = 0
        for position, colonne in enumerate(colonnes):
            if affectation & (1 << position):
                image ^= colonne
        if image == second_membre:
            resultat.append(affectation)
    return resultat


def projection(affectation: int, positions: tuple[int, ...]) -> int:
    valeur = 0
    for destination, source in enumerate(positions):
        valeur |= ((affectation >> source) & 1) << destination
    return valeur


def rang_rationnel(table: list[list[int]]) -> int:
    """Élimination sur Q par opérations entières préservant le rang."""
    rang = 0
    for colonne in range(len(table[0])):
        pivot = next((i for i in range(rang, len(table)) if table[i][colonne]), None)
        if pivot is None:
            continue
        table[rang], table[pivot] = table[pivot], table[rang]
        ligne_pivot = table[rang]
        for i in range(rang + 1, len(table)):
            facteur = table[i][colonne]
            if facteur:
                table[i] = [
                    ligne_pivot[colonne] * a - facteur * b
                    for a, b in zip(table[i], ligne_pivot)
                ]
        rang += 1
    return rang


def verifier_coupure(
    colonnes: tuple[int, ...],
    gauche: tuple[int, ...],
    rang_total: int,
    compatible: bool,
    affectations: list[int],
) -> int:
    droite = tuple(i for i in range(len(colonnes)) if i not in gauche)
    table = [[0] * (1 << len(droite)) for _ in range(1 << len(gauche))]
    for affectation in affectations:
        table[projection(affectation, gauche)][projection(affectation, droite)] = 1
    observe = rang_rationnel(table)
    rang_gauche = rang_binaire([colonnes[i] for i in gauche])
    rang_droit = rang_binaire([colonnes[i] for i in droite])
    prevu = 2 ** (rang_gauche + rang_droit - rang_total) if compatible else 0
    if observe != prevu:
        raise AssertionError((colonnes, gauche, observe, prevu))
    return observe


def verifier_systeme(
    colonnes: tuple[int, ...], second_membre: int, coupures: list[tuple[int, ...]]
) -> tuple[int, list[int]]:
    affectations = solutions(colonnes, second_membre)
    rang_total = rang_binaire(list(colonnes))
    compatible = rang_binaire([*colonnes, second_membre]) == rang_total
    compte = 2 ** (len(colonnes) - rang_total) if compatible else 0
    if len(affectations) != compte:
        raise AssertionError((colonnes, second_membre, compte, len(affectations)))
    rangs = [
        verifier_coupure(colonnes, gauche, rang_total, compatible, affectations)
        for gauche in coupures
    ]
    return compte, rangs


def petit_exemple() -> dict:
    # La colonne u vaut (1, u₂, u₁, u₀), pour u allant de 0 à 7.
    colonnes = tuple(range(8, 16))
    coupures = list(combinations(range(8), 4))
    compte, rangs = verifier_systeme(colonnes, 0, coupures)

    def temoin(rang: int) -> list[int]:
        return [i + 1 for i in coupures[rangs.index(rang)]]

    return {
        "colonnes_en_binaire": [format(c, "04b") for c in colonnes],
        "second_membre": "0000",
        "rang_de_H_sur_F2": rang_binaire(list(colonnes)),
        "solutions": compte,
        "coupures_equilibrees_orientees": len(rangs),
        "histogramme_rang_sur_Q": dict(sorted(Counter(rangs).items())),
        "minimum": min(rangs),
        "maximum": max(rangs),
        "colonnes_gauches_pour_un_minimum_indices_de_1_a_8": temoin(min(rangs)),
        "colonnes_gauches_pour_un_maximum_indices_de_1_a_8": temoin(max(rangs)),
    }


def controle_exhaustif() -> dict:
    # Toutes les matrices binaires à 2 lignes et 4 colonnes, y compris zéro.
    coupures = [c for k in range(5) for c in combinations(range(4), k)]
    incompatibles = 0
    total = 0
    for colonnes in product(range(4), repeat=4):
        for second_membre in range(4):
            compte, _ = verifier_systeme(colonnes, second_membre, coupures)
            incompatibles += compte == 0
            total += 1
    return {
        "dimensions_des_matrices": [2, 4],
        "matrices": 4**4,
        "systemes_affines": total,
        "systemes_incompatibles": incompatibles,
        "coupures_orientees_par_systeme": len(coupures),
        "comparaisons_de_rang": total * len(coupures),
    }


def main() -> None:
    resultat = {"exemple": petit_exemple(), "controle_exhaustif": controle_exhaustif()}
    chemin = Path(__file__).with_name("coupures-affines.json")
    chemin.write_text(json.dumps(resultat, indent=2, ensure_ascii=False) + "\n",
                      encoding="utf-8")
    print(f"Résultats vérifiés dans {chemin.name}.")


if __name__ == "__main__":
    main()
