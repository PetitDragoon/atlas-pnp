"""Oracles finis du cycle CYC-0003, exécutables avec la bibliothèque standard."""

from itertools import combinations
import json
from math import comb


def clauses_clique(n: int) -> list[int]:
    """Un bit par variable, y propres aux clauses à partir de la position n."""
    return [
        (1 << i) | (1 << j) | (1 << (n + index))
        for index, (i, j) in enumerate(combinations(range(n), 2))
    ]


def supports(clauses: list[int]) -> list[int]:
    variables = [0] * (1 << len(clauses))
    for partie in range(1, len(variables)):
        feuille = partie & -partie
        variables[partie] = variables[partie ^ feuille] | clauses[feuille.bit_length() - 1]
    return variables


def largeur_minimale(variables: list[int]) -> int:
    """Minimax sur tous les arbres enracinés, avec le bord pris dans la formule entière."""
    tout = len(variables) - 1
    optimale = [0] * len(variables)
    for partie in range(1, tout + 1):
        bord = (variables[partie] & variables[tout ^ partie]).bit_count()
        feuille = partie & -partie
        if partie == feuille:
            optimale[partie] = bord
            continue
        # Un fils évite la première feuille, ce qui énumère chaque partage une fois.
        reste = partie ^ feuille
        fils = reste
        meilleur = tout
        while fils:
            meilleur = min(meilleur, max(optimale[fils], optimale[partie ^ fils]))
            fils = (fils - 1) & reste
        optimale[partie] = max(bord, meilleur)
    return optimale[tout]


def compte_direct(clauses: list[int], variables: int, bord: int) -> dict[int, int]:
    """Énumère les affectations du support local et évalue réellement les clauses."""
    comptes: dict[int, int] = {}
    affectation = variables
    while True:
        if all(affectation & clause for clause in clauses):
            cle = affectation & bord
            comptes[cle] = comptes.get(cle, 0) + 1
        if affectation == 0:
            return comptes
        affectation = (affectation - 1) & variables


def comptes_par_symetrie(n: int) -> int:
    m = comb(n, 2)
    return sum(comb(n, k) << (m - comb(k, 2)) for k in range(n + 1))


def controler(n: int) -> dict:
    clauses = clauses_clique(n)
    variables = supports(clauses)
    tout = len(variables) - 1
    largeur = largeur_minimale(variables)
    if largeur != (2 * n + 2) // 3:
        raise ValueError(f"Largeur contraire au lemme pour n={n} : {largeur}")
    resultat = {"n": n, "clauses": len(clauses), "largeur_minimale": largeur,
                "compte_par_symetrie": comptes_par_symetrie(n)}
    direct = compte_direct(clauses, variables[tout], 0)[0]
    if direct != resultat["compte_par_symetrie"]:
        raise ValueError(f"Compte incorrect pour n={n}")
    resultat["compte_direct"] = direct
    # Les contrôles de largeur et de compte global s'étendent à n=6.
    if n <= 5:
        nombre_cles = 0
        for partie in range(1, tout):
            locales = [clause for i, clause in enumerate(clauses) if partie & (1 << i)]
            bord = variables[partie] & variables[tout ^ partie]
            cases = compte_direct(locales, variables[partie], bord)
            if len(cases) != 1 << bord.bit_count():
                raise ValueError(f"Clé sans prolongement pour n={n}, côté={partie}")
            nombre_cles += len(cases)
        resultat.update(cotes_controles=tout - 1, cles_positives_verifiees=nombre_cles)
    if n == 3:
        bord = variables[1] & variables[tout ^ 1]
        gauche = compte_direct(clauses[:1], variables[1], bord)
        droite = compte_direct(clauses[1:], variables[tout ^ 1], bord)
        if sum(gauche[cle] * droite[cle] for cle in gauche) != direct:
            raise ValueError("Multiplicité incorrecte au recollement sur le triangle.")
        resultat["triangle_une_clause"] = [gauche[cle] for cle in range(4)]
        resultat["triangle_deux_clauses"] = [droite[cle] for cle in range(4)]
        # Contrôle négatif : supprimer le littéral privé de la première clause.
        sans_prive = compte_direct([bord], bord, bord)
        if 0 in sans_prive:
            raise ValueError("La clé (0,0) doit disparaître sans le littéral privé.")
        resultat["triangle_cles_sans_prive"] = sorted(sans_prive)
    return resultat


if __name__ == "__main__":
    print(json.dumps([controler(n) for n in range(3, 7)], indent=2, ensure_ascii=False))
