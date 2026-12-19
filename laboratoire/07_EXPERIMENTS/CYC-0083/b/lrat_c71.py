"""Appelle sans modification verifier_lrat() du cycle 71 sur une CNF et une preuve LRAT."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "CYC-0071"))  # copie CYC-0083 : chemin relatif (était absolu)
from verifier_lrat import verifier_lrat
clauses, cur = [], []
for l in open(sys.argv[1]):
    if l.startswith(('c', 'p')): continue
    for t in l.split():
        v = int(t)
        if v == 0: clauses.append(tuple(cur)); cur = []
        else: cur.append(v)
print(f"VERIFIE (cycle 71, Python) : {len(clauses)} clauses, {verifier_lrat(clauses, pathlib.Path(sys.argv[2]))} ajouts")
