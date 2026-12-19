"""Préparer le DIMACS une fois, puis décider chaque mot dans l’ordre donné."""
import argparse
from pathlib import Path

import direct
import projection
from commun import HorsDomaine, evaluer, lire_dimacs


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dimacs", type=Path)
    p.add_argument("--voie", choices=("projection", "direct"), required=True)
    p.add_argument("--ports", type=int, nargs="*", required=True)
    p.add_argument("--mot", action="append", required=True)
    args = p.parse_args()
    try:
        clauses = lire_dimacs(args.dimacs)
        if args.voie == "projection":
            relation = projection.projeter(projection.decouvrir(clauses, args.ports))
        else:
            relation = direct.compiler(direct.decouvrir(clauses, args.ports))
        for mot in args.mot:
            print("OUI" if evaluer(relation, args.ports, tuple(map(int, mot))) else "NON")
    except HorsDomaine as erreur:
        p.exit(2, f"Hors domaine. {erreur}\n")
    except ValueError as erreur:
        p.error(str(erreur))


if __name__ == "__main__":
    main()
