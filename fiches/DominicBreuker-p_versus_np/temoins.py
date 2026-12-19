"""Rejouer deux exemples finis de la fiche, avec la bibliothèque standard."""

from itertools import product


def verifier_majorant() -> None:
    entrees = list(product((False, True), repeat=7))
    projections = {tuple(x[i] for x in entrees) for i in range(7)}
    constantes = {tuple(b for _ in entrees) for b in (False, True)}
    nombre = len(projections | constantes)
    taille = 1
    borne = (taille + 1) ** (taille + 1) * 2**taille
    assert nombre == 9 and borne == 8
    print(f"{len(entrees)} entrées, {nombre} fonctions à un nœud, ancien majorant {borne}.")


def verifier_tableau() -> None:
    # MachineParams : alphabet de taille 1, un état, donc deux symboles codés.
    duree = 3
    symboles = 2
    tableau = ((0, 0, 0), (0, 0, 0), (0, 1, 0))

    def variable(t: int, i: int, symbole: int) -> int:
        return 1 + symbole + i * symboles + t * duree * symboles

    # Entrée [0]. Le symbole 1 doit apparaître dans la dernière ligne.
    clauses = [[variable(0, 0, 0)], [variable(duree - 1, i, 1) for i in range(duree)]]
    vrais = set()
    for t, ligne in enumerate(tableau):
        for i, symbole in enumerate(ligne):
            vrais.add(variable(t, i, symbole))
            zero, un = variable(t, i, 0), variable(t, i, 1)
            clauses.extend(([zero, un], [-zero, -un]))

    def satisfaite(clause: list[int]) -> bool:
        return any((abs(litteral) in vrais) == (litteral > 0) for litteral in clause)

    # Cette clause interdirait le passage 000 → 1 au centre entre t = 1 et t = 2.
    fenetre = [-variable(1, i, 0) for i in range(duree)] + [-variable(2, 1, 1)]
    assert len(clauses) == 20 and all(map(satisfaite, clauses))
    assert fenetre == [-7, -9, -11, -16] and fenetre not in clauses and not satisfaite(fenetre)
    print(f"Tableau 3 × 3, 20 clauses satisfaites, fenêtre {fenetre} absente et fausse.")


if __name__ == "__main__":
    verifier_majorant()
    verifier_tableau()
