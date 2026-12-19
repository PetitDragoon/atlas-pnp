"""Programme Y : contrôle d'une preuve LRAT par le vérificateur du cycle 71.

Lit la CNF, puis appelle verifier_lrat() de
laboratoire/07_EXPERIMENTS/CYC-0071/verifier_lrat.py (non modifié).
Usage : python3 -B verifier_lrat_c71.py formule.cnf preuve.lrat
"""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1] / "CYC-0071"))
from verifier_lrat import verifier_lrat  # noqa: E402

clauses = []
with open(sys.argv[1]) as f:
    entete = None
    courant = []
    for ligne in f:
        if ligne.startswith("c"):
            continue
        if ligne.startswith("p"):
            entete = ligne.split()
            continue
        for t in ligne.split():
            v = int(t)
            if v == 0:
                clauses.append(tuple(courant))
                courant = []
            else:
                courant.append(v)
assert entete and int(entete[3]) == len(clauses)
ajouts = verifier_lrat(clauses, pathlib.Path(sys.argv[2]))
print(f"VERIFIE (cycle 71) : {len(clauses)} clauses, {ajouts} ajouts")
