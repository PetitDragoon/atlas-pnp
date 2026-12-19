"""Compter exactement des solutions à des XOR et des clauses ordinaires."""

import json
from itertools import combinations
from pathlib import Path
from random import Random


def solutions_affines(n, equations):
    """Chaque paire (masque, bit) représente une équation binaire."""
    pivots = {}
    for masque, bit in equations:
        while masque:
            pivot = masque.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (masque, bit)
                break
            autre, second = pivots[pivot]
            masque ^= autre
            bit ^= second
        else:
            if bit:
                return 0
    return 1 << (n - len(pivots))


def compter(n, equations, clauses):
    total = 0
    for taille in range(len(clauses) + 1):
        signe = (-1) ** taille
        for groupe in combinations(clauses, taille):
            # Falsifier un littéral positif fixe le bit à zéro, et inversement.
            contraintes = [(1 << (abs(lit) - 1), int(lit < 0))
                           for clause in groupe for lit in clause]
            total += signe * solutions_affines(n, equations + contraintes)
    return total


def enumeration(n, equations, clauses):
    def satisfait(mot):
        return (all((mot & masque).bit_count() % 2 == bit for masque, bit in equations)
                and all(any(bool(mot & (1 << (abs(lit) - 1))) == (lit > 0)
                            for lit in clause) for clause in clauses))
    return sum(satisfait(mot) for mot in range(1 << n))


def main():
    clauses = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
    equations = [(sum(1 << j for j in (i, i + 3, i + 6)), 0) for i in range(3)]
    # Trois blocs U,V,W de trois bits, avec W = U XOR V.
    paires = [compter(9, equations, list(g)) for g in combinations(clauses, 2)]
    assert paires == [49, 49, 49]
    comparaison = []
    for eqs in ([], equations):
        compte = compter(9, eqs, clauses)
        assert compte == enumeration(9, eqs, clauses)
        comparaison.append(compte)
    assert comparaison == [343, 42]
    hasard = Random(20261127)
    temoins = []
    for n in range(3, 11):
        eqs = [(hasard.randrange(1 << n), hasard.randrange(2)) for _ in range(n // 2)]
        cnf = [tuple(v * hasard.choice((-1, 1)) for v in hasard.sample(range(1, n + 1), 3))
               for _ in range(6)]
        compte = compter(n, eqs, cnf)
        assert compte == enumeration(n, eqs, cnf)
        temoins.append({"variables": n, "xor": eqs, "clauses": cnf, "solutions": compte})
    resultat = {"blocs_sans_equations": comparaison[0], "blocs_avec_equations": comparaison[1],
                "solutions_par_paire_avec_equations": paires, "graine": 20261127,
                "comparaisons_exhaustives": temoins}
    Path(__file__).with_name("clauses-mixtes.json").write_text(
        json.dumps(resultat, indent=2) + "\n", encoding="utf-8")
    print("Dix systèmes comparés à l’énumération. Trois paires vérifiées séparément.")


if __name__ == "__main__":
    main()
