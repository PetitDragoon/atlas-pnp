"""Comparer deux reconnaisseurs GSH à la définition stricte sur un univers fini.

Usage : python3 -B verifier_gsh.py /chemin/vers/p-np-research
Révision de référence : 01ce9c0273bdb34ccc2757228bd82fdc5c07b861.
"""

import argparse
from functools import cache
from itertools import combinations, product
from pathlib import Path
import sys


def support(formule):
    return {abs(lit) for clause in formule for lit in clause}


def retirer(formule, garde):
    return tuple(tuple(lit for lit in clause if lit != garde) for clause in formule)


@cache
def appartient(formule):
    """Énumérer les constructions possibles en remontant aux bases Krom et hitting."""
    if all(len(clause) <= 2 for clause in formule):
        return True
    if all(any(-lit in b for lit in a) for a, b in combinations(formule, 2)):
        return True

    # Deux blocs non vides. La dernière clause reste à droite, ce qui évite
    # de compter deux fois une même bipartition. Les clauses sont distinctes.
    for taille in range(1, len(formule)):
        for gauche in combinations(formule[:-1], taille):
            droite = tuple(clause for clause in formule if clause not in gauche)
            if support(gauche).isdisjoint(support(droite)):
                if appartient(gauche) and appartient(droite):
                    return True
            # Dans cet univers sans tautologie, une garde commune à gauche
            # doit apparaître avec son signe opposé dans chaque clause à droite.
            for garde in set.intersection(*(set(c) for c in gauche)):
                if all(-garde in c for c in droite):
                    a, b = retirer(gauche, garde), retirer(droite, -garde)
                    if support(a).isdisjoint(support(b)) and appartient(a) and appartient(b):
                        return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("depot", type=Path, help="répertoire contenant scripts/")
    dossier = parser.parse_args().depot.resolve() / "scripts"
    for nom in ("gsh_membership_checker.py", "gsh_membership_checker_v2.py"):
        if not (dossier / nom).is_file():
            parser.error(f"fichier introuvable : {dossier / nom}")
    sys.path.insert(0, str(dossier))
    from gsh_membership_checker import in_gsh as v1
    from gsh_membership_checker_v2 import in_gsh as v2

    clauses = [
        tuple(i * signe for i, signe in enumerate(motif, start=1) if signe)
        for motif in product((-1, 0, 1), repeat=3) if any(motif)
    ]
    total = membres = 0
    erreurs = {v1: [0, 0], v2: [0, 0]}  # faux positifs, faux négatifs
    for taille in range(4):
        for formule in combinations(sorted(clauses), taille):
            reference = appartient(formule)
            total += 1
            membres += reference
            for reconnaissance, compte in erreurs.items():
                obtenu = reconnaissance(formule)
                compte[0] += obtenu and not reference
                compte[1] += reference and not obtenu

    temoin = ((1, 2, 3), (1, 4, 5))
    decisions = (appartient(temoin), v1(temoin), v2(temoin))
    print(f"{len(clauses)} clauses possibles, {total} formules, {membres} membres")
    for nom, fonction in (("v1", v1), ("v2", v2)):
        positif, negatif = erreurs[fonction]
        print(f"{nom} : {positif} faux positifs, {negatif} faux négatifs")
    print(f"Témoin {temoin} (référence, v1, v2) : {decisions}")
    bilan = (len(clauses), total, membres, erreurs[v1], erreurs[v2], decisions)
    attendu = (26, 2952, 1680, [432, 0], [0, 0], (False, True, False))
    if bilan != attendu:
        raise SystemExit(f"Écart avec la révision de référence. Attendu : {attendu}")


if __name__ == "__main__":
    main()
