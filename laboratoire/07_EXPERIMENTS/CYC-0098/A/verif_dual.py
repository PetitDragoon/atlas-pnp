"""CYC-0098 · explorateur A : vérification exacte d'un témoin dual, sans passer par ns_xy.

Lit un JSON {"n","N","p","D","temoin": [[monôme, valeur], ...]} où D est le degré exclu :
le témoin L doit vérifier L(1) != 0 et L(m f_ij) = 0 pour TOUT monôme m de degré <= D - 2
(en toutes les variables) et tout (i, j). Alors aucun certificat de degré <= D n'existe.

Contrôle complet par le support : si aucun terme de m f_ij n'est dans le support de L,
L(m f_ij) = 0 sans calcul. Les autres couples (m, ij) sont exactement
  { (u / (x_ik y_kj), ij) : u dans le support, x_ik y_kj divise u }  U  { (u, ii) : u dans le support },
et sont tous recalculés ici. (Le programme C brute.c énumère au contraire tous les monômes.)
Usage : python3 -I verif_dual.py fichier.json
"""
import json
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verif_cert import lit_nom


def main(chemin):
    d = json.load(open(chemin))
    n, N, p, D = d["n"], d["N"], d["p"], d["D"]
    L = {}
    for mono, c in d["temoin"]:
        u = tuple(sorted(lit_nom(v) for v in mono))
        L[u] = c % p if p else c
    L = {u: c for u, c in L.items() if c}

    def val(u):
        return L.get(u, 0)

    cand = set()
    for u in L:
        for i in range(N):
            for j in range(N):
                for k in range(n):
                    a, b = ("x", i, k), ("y", k, j)
                    if a in u and b in u:
                        m = list(u)
                        m.remove(a)
                        m.remove(b)
                        cand.add((tuple(m), i, j))
            cand.add((u, i, i))
    bad = 0
    nb = 0
    for (m, i, j) in cand:
        if len(m) > D - 2:
            continue
        nb += 1
        s = sum(val(tuple(sorted(m + (("x", i, k), ("y", k, j))))) for k in range(n))
        if i == j:
            s -= val(m)
        if (s % p) if p else s:
            bad += 1
    ok = (val(()) != 0) and bad == 0
    print(json.dumps({"fichier": chemin, "p": p, "n": n, "N": N, "degre_exclu": D,
                      "support": len(L), "L(1)": val(()), "couples_controles": nb,
                      "echecs": bad, "ok": ok}, ensure_ascii=False))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1]) else 1)
