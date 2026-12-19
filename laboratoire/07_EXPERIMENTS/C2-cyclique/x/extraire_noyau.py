"""Programme X (C2-cyclique) : extrait d'une trace LRAT vérifiée le noyau de clauses d'entrée (et leurs matrices)
réellement utilisé pour dériver la clause vide ; écrit nN_noyau.cnf et nN_noyau.matrices.
Le noyau se recontrôle comme le CNF complet : verifier_cnf.py N nN_noyau.cnf nN_noyau.matrices, puis CaDiCaL + LRAT.

    python3 -B extraire_noyau.py N
"""
import sys
n = int(sys.argv[1])
lignes = open(f"n{n}.cnf").read().split("\n")
tete, cnf = lignes[0].split(), [l for l in lignes[1:] if l.strip()]
mats = open(f"n{n}.matrices").read().split()
m = len(cnf)
indices, derniere = {}, None
for l in open(f"n{n}.lrat"):
    t = l.split()
    if len(t) > 1 and t[1] == "d": continue
    v = list(map(int, t)); z = v.index(0)
    indices[v[0]] = v[z + 1:-1]; derniere = v[0]
utiles, pile = set(), [derniere]
while pile:
    i = pile.pop()
    if i in utiles: continue
    utiles.add(i)
    if i > m: pile.extend(indices[i])
noyau = sorted(i for i in utiles if i <= m)
with open(f"n{n}_noyau.cnf", "w") as fh:
    fh.write(f"p cnf {tete[2]} {len(noyau)}\n")
    for i in noyau: fh.write(cnf[i - 1] + "\n")
with open(f"n{n}_noyau.matrices", "w") as fh:
    for i in noyau: fh.write(mats[i - 1] + "\n")
print(f"arité {n} : noyau de {len(noyau)} clauses sur {m}")
