"""Contrôle des copies connexes des deux DIMACS stricts de CYC-0069."""

from collections import Counter
from pathlib import Path
import sys

from orientations import cube_count, normalize, purge, read_dimacs

DOSSIER = Path(__file__).resolve().parent
sys.path.insert(0, str(DOSSIER.parent / "CYC-0033"))
from decision import decider


def copies(clauses, t):
    resultat = []
    for i in range(t):
        renommage = {1: 1, **{var: var + 4 * i for var in range(2, 6)}}
        for clause in clauses:
            resultat.append(tuple(
                renommage[lit] if lit > 0 else -renommage[-lit] for lit in clause
            ))
    return resultat


def verifier(t, nom, oui):
    n, original = read_dimacs(DOSSIER / f"strict-{nom}.cnf")
    assert n == 5
    clauses = copies(original, t)
    v = 4 * t + 1
    communs = set(map(abs, clauses[0]))
    for clause in clauses:
        communs.intersection_update(map(abs, clause))
    assert len(communs) == 1
    x, = communs

    noyau = purge(normalize(clauses))
    frequences = Counter(lit for clause in noyau for lit in clause)
    lourdes = {abs(lit) for lit, total in frequences.items() if total > 1}
    assert len(clauses) == len(noyau) == 8 * t
    assert lourdes == set(range(1, v + 1))

    zero, un = (decider(clauses, (x,), (bit,)) for bit in (0, 1))
    assert not zero.oui and un.oui == oui
    assert (zero.clauses_residuelles, un.clauses_residuelles) == (
        (5 * t, 3 * t) if oui else (4 * t, 4 * t)
    )
    if t <= 2:
        assert cube_count(clauses, v) == (4 ** t if oui else 0)
    print(f"{nom}  t={t}  v={v}  m={len(clauses)}  b={len(lourdes)}"
          f"  x=0: NON  x=1: {'OUI' if un.oui else 'NON'}")


if __name__ == "__main__":
    for taille in (1, 2, 16, 256, 1024):
        verifier(taille, "non", False)
        verifier(taille, "oui", True)
