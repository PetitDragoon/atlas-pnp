"""Écrit les colonnes (m, i, j) du système gradué pour elim.c.
Usage : python3 -I colonnes.py n p D sortie.txt [N]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns
n, p, D = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
if len(sys.argv) > 5:
    ns.NEXT = int(sys.argv[5])
N = ns.NEXT or n + 1
cols = ns.construire(n, D)
with open(sys.argv[4], "w") as fh:
    fh.write(f"{n} {N} {p} {D} {len(cols)}\n")
    for (m, i, j) in cols:
        fh.write(f"{i} {j} {len(m)} " + " ".join(map(str, m)) + "\n")
print(f"{len(cols)} colonnes -> {sys.argv[4]}")
