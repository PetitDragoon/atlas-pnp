"""Convertit un témoin JSON en entrée de brute.c. Usage : python3 -I brute_entree.py fichier.json [--fausser]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verif_cert import lit_nom
d = json.load(open(sys.argv[1])); n, N = d["n"], d["N"]
def idx(v):
    t, a, b = lit_nom(v)
    return a * n + b if t == "x" else N * n + a * N + b
lignes = []
for k, (mono, c) in enumerate(d["temoin"]):
    if "--fausser" in sys.argv and k == len(d["temoin"]) // 2:
        c += 1
    lignes.append(" ".join([str(len(mono))] + [str(idx(v)) for v in mono] + [str(c)]))
print(n, N, d["p"], d["D"], len(lignes)); print("\n".join(lignes))
