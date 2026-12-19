"""Programme Y : extrait d'une preuve LRAT les clauses initiales réellement utilisées.

On remonte depuis la clause vide le long des indications.
Usage : python3 -B noyau.py formule.cnf preuve.lrat noyau.txt
Sortie : une clause initiale utilisée par ligne (littéraux, terminés par 0).
"""
import sys

clauses = []
with open(sys.argv[1]) as f:
    courant = []
    for ligne in f:
        if ligne[0] in "cp":
            continue
        for t in ligne.split():
            v = int(t)
            if v == 0:
                clauses.append(courant)
                courant = []
            else:
                courant.append(v)
nc = len(clauses)
indic = {}
vide = None
with open(sys.argv[2]) as f:
    for ligne in f:
        m = ligne.split()
        if not m or m[0] == "c" or m[1] == "d":
            continue
        v = list(map(int, m))
        fin = v.index(0, 1)
        indic[v[0]] = v[fin + 1:-1]
        if fin == 1:
            vide = v[0]
utiles = set()
pile = [vide]
vus = set()
while pile:
    k = pile.pop()
    if k in vus:
        continue
    vus.add(k)
    if k <= nc:
        utiles.add(k)
    else:
        pile.extend(indic[k])
with open(sys.argv[3], "w") as s:
    for k in sorted(utiles):
        s.write(" ".join(map(str, clauses[k - 1])) + " 0\n")
print(f"{len(utiles)} clauses initiales utilisées sur {nc}")
