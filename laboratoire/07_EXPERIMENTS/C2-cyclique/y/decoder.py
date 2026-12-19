"""Programme Y : traduit un modèle du solveur en table de vérité témoin.

Entrées : n, le fichier .map de gen_cnf (littéral de f(x) pour chaque entier x,
bit j de x = coordonnée j+1) et la sortie « v … » du solveur.
Sortie : table au format de verifier_temoin.py (x1 = bit de poids fort).

Usage : python3 -B decoder.py n fichier.map fichier.sol temoin.txt
"""
import sys

n = int(sys.argv[1])
lits = [int(l) for l in open(sys.argv[2]).read().split()]
valeurs = {}
for ligne in open(sys.argv[3]):
    if ligne.startswith("v"):
        for t in ligne.split()[1:]:
            v = int(t)
            if v:
                valeurs[abs(v)] = v > 0
assert len(lits) == 1 << n
table = []
for k in range(1 << n):
    # k = x1 … xn, x1 de poids fort ; indice du générateur : coordonnée j au bit j-1
    x = [(k >> (n - 1 - j)) & 1 for j in range(n)]
    g = sum(b << j for j, b in enumerate(x))
    l = lits[g]
    val = valeurs.get(abs(l), False)
    table.append(str(int(val if l > 0 else not val)))
with open(sys.argv[4], "w") as s:
    t = "".join(table)
    for i in range(0, len(t), 128):
        s.write(t[i:i + 128] + "\n")
