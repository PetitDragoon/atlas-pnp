"""Programme Y : réduit un certificat d'absence à son noyau.

À partir d'une CNF (famille de clauses), de son fichier de matrices et d'une
preuve LRAT, écrit la sous-CNF des clauses initiales utilisées par la preuve
(la clause 1, « -1 », est toujours gardée en tête) et les matrices
correspondantes. La sous-CNF est un sous-ensemble de clauses valides : son
insatisfiabilité suffit. On la redonne ensuite au solveur pour une preuve
LRAT propre, contrôlée à part.

Usage : python3 -B extraire_certificat.py f.cnf f.mat f.lrat sortie.cnf sortie.mat
"""
import sys

with open(sys.argv[1]) as f:
    entete = f.readline()
nc = int(entete.split()[3])
V = entete.split()[2]
indic = {}
vide = None
with open(sys.argv[3]) as f:
    for ligne in f:
        m = ligne.split()
        if not m or m[0] == "c" or m[1] == "d":
            continue
        v = list(map(int, m))
        fin = v.index(0, 1)
        indic[v[0]] = v[fin + 1:-1]
        if fin == 1:
            vide = v[0]
assert vide is not None, "pas de clause vide"
utiles, pile, vus = {1}, [vide], set()
while pile:
    k = pile.pop()
    if k in vus:
        continue
    vus.add(k)
    if k <= nc:
        utiles.add(k)
    else:
        pile.extend(indic[k])
# lecture en flux : seules les lignes utiles sont gardées
cl, ma = {}, {}
with open(sys.argv[1]) as f, open(sys.argv[2]) as g:
    f.readline()
    for k, (a, b) in enumerate(zip(f, g), start=1):
        if k in utiles:
            cl[k], ma[k] = a, b
    assert k == nc and not g.readline(), "fichiers de longueurs différentes"
garde = sorted(utiles)
with open(sys.argv[4], "w") as s:
    s.write(f"p cnf {V} {len(garde)}\n")
    for k in garde:
        s.write(cl[k])
with open(sys.argv[5], "w") as s:
    for k in garde:
        s.write(ma[k])
print(f"noyau : {len(garde)} clauses sur {nc}")
