"""Recompter en dehors du chronométrage les examens de clauses du projecteur historique."""
import argparse
import inspect
from pathlib import Path
import sys

from blocs import ICI, decouvrir, lire_dimacs, projeter, reference_28


def examens(bloc):
    # Le point de mesure suit le classement des clauses du pivot et précède leur remplacement.
    source, premiere = inspect.getsourcelines(projeter)
    positions = [premiere+i for i, ligne in enumerate(source) if ligne.strip() == "mesures.pivots += 1"]
    if len(positions) != 1:
        raise RuntimeError("Le point de mesure de la référence doit être revu.")
    pivot = positions[0]
    totaux = []

    def suivre(frame, evenement, argument):
        if evenement == "line" and frame.f_lineno == pivot:
            totaux[-1] += len(frame.f_locals["formule"])
        return suivre

    def appels(frame, evenement, argument):
        if evenement == "call" and frame.f_code is projeter.__code__:
            totaux.append(0)
            return suivre

    precedent = sys.gettrace()
    try:
        sys.settrace(appels)
        reference_28(bloc)
    finally:
        sys.settrace(precedent)
    if len(totaux) != 2:
        raise RuntimeError("Le calcul attendu comporte deux tranches.")
    return tuple(totaux)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dimacs", type=Path, nargs="?", default=ICI/"cycle-12-copie-etat.cnf")
    p.add_argument("--ports", type=int, nargs="+", default=list(range(1, 13)))
    args = p.parse_args()
    entree = tuple(lire_dimacs(args.dimacs))
    for bloc in decouvrir(entree, args.ports).candidats:
        print("Examens de clauses aux pivots, ordre des bits 0 puis 1 de la garde fournie",
              *examens(bloc))
