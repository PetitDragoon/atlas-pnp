"""Réduction de 3-UNSAT à l'égalité du support sur deux noms visibles."""

import sys
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0008"))
from adversaire import bord_recompte, feuilles, localiser, sat
from regle import selectionner


def reduire(f):
    x, y, activation = 1, 2, 3
    noms_f = sorted({abs(lit) for clause in f for lit in clause})
    traduction = dict(zip(noms_f, range(4, 4 + len(noms_f))))
    bloc = [(activation, -x, y), (activation, x, -y)]
    for i, clause in enumerate(f):
        if len(clause) != 3:
            raise ValueError("Trois occurrences par clause source attendues.")
        u, v, w = (traduction[abs(lit)] * (1 if lit > 0 else -1) for lit in clause)
        s = 4 + len(noms_f) + i
        bloc.extend(((-activation, u, s), (-s, v, w)))
    total_noms = 3 + len(noms_f) + len(f)
    exterieurs = range(total_noms + 1, 2 * total_noms + 1)
    clique = combinations((x, y, *exterieurs), 2)
    return (*bloc, *clique), frozenset(range(len(bloc)))


def verifier():
    possibles = [tuple(-v if bit else v for v, bit in zip((1, 2, 3), bits))
                 for bits in product((0, 1), repeat=3)]
    cas_egalite = cas_universel = 0
    for masque in range(256):
        f = tuple(c for i, c in enumerate(possibles) if masque >> i & 1)
        verite = sat(f, {})
        clauses, bloc = reduire(f)
        plan = selectionner(clauses)
        i = localiser(plan, bloc)
        assert feuilles(plan, i) == bloc and bord_recompte(clauses, bloc) == {1, 2}
        locales = [clauses[k] for k in sorted(bloc)]
        for a, b in product((False, True), repeat=2):
            assert sat(locales, {1: a, 2: b}) == (a == b or verite)
        assert sat(clauses, {1: True, 2: True, 3: False})
        if verite:
            cas_universel += 1
        else:
            cas_egalite += 1
    print(f"{cas_egalite} support égalité, {cas_universel} supports universels, "
          "256 nœuds réels, 1 024 clés, 256 formules complètes satisfaisables.")


if __name__ == "__main__":
    verifier()
