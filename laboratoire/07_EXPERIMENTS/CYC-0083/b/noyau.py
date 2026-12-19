"""Extrait le noyau (clauses initiales utilisées) d'une preuve LRAT texte de CaDiCaL.
Usage : noyau.py formule.cnf preuve.lrat matrices.mat sortie_prefixe"""
import sys
cnf, lrat, mat, out = sys.argv[1:5]
L = open(cnf).read().split('\n')
hdr = L[0].split(); nv = int(hdr[2]); nc = int(hdr[3])
clauses = [l for l in L[1:] if l.strip()]
assert len(clauses) == nc
mats = [l for l in open(mat).read().split('\n') if l]
assert len(mats) == nc
deps = {}
fin = None
for l in open(lrat):
    w = l.split()
    if not w or w[1] == 'd': continue
    v = list(map(int, w)); i = v[0]; z = v.index(0)
    deps[i] = v[z+1:-1]
    if z == 1: fin = i
utiles = set(); pile = [fin]
while pile:
    i = pile.pop()
    if i in utiles: continue
    utiles.add(i)
    if i in deps: pile.extend(deps[i])
orig = sorted(i for i in utiles if i <= nc)
with open(out + '.cnf', 'w') as f:
    f.write(f"p cnf {nv} {len(orig)}\n")
    for i in orig: f.write(clauses[i-1] + '\n')
with open(out + '.mat', 'w') as f:
    for i in orig: f.write(mats[i-1] + '\n')
print(len(orig), 'clauses dans le noyau')
