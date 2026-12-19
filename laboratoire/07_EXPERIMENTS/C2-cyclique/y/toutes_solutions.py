"""Programme Y : énumère tous les modèles d'une petite CNF de gen_cnf (n = 3, 5, 7)
et écrit chaque symétrie au format témoin (x1 = bit de poids fort).

Usage : python3 -B toutes_solutions.py n formule.cnf fichier.map prefixe
"""
import itertools
import sys

n = int(sys.argv[1])
lignes = [l.split() for l in open(sys.argv[2])]
V = int(lignes[0][2])
clauses = [list(map(int, l[:-1])) for l in lignes[1:]]
lits = [int(l) for l in open(sys.argv[3]).read().split()]
sols = []
for bits in itertools.product((False, True), repeat=V):
    val = (None,) + bits
    if all(any(val[l] if l > 0 else not val[-l] for l in c) for c in clauses):
        sols.append(val)
print(f"n={n} : {len(sols)} modèle(s)")
for k, val in enumerate(sols):
    table = []
    for x in range(1 << n):
        mot = [(x >> (n - 1 - j)) & 1 for j in range(n)]
        g = sum(b << j for j, b in enumerate(mot))
        l = lits[g]
        table.append(str(int(val[l] if l > 0 else not val[-l])))
    t = "".join(table)
    maj = all(int(t[x]) == (bin(x).count("1") > n // 2) for x in range(1 << n))
    with open(f"{sys.argv[4]}_{k + 1}.txt", "w") as s:
        s.write(t + "\n")
    print(f"  modèle {k + 1} : {'majorité' if maj else 'autre'} ; table {t[:64]}{'…' if len(t) > 64 else ''}")
