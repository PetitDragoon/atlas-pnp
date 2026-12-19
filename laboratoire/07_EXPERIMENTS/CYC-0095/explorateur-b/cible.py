"""Recherche ciblée d'un majorant : pour chaque configuration de dimensions qui satisfait L4 (forme L3')
avec max_t ρ_t <= cible, on tire des espaces de ces dimensions (vecteurs à coefficients dans {-1, 0, 1})
et l'on teste le critère linéaire L17 pour toutes les occurrences. Tout succès est vérifié en fractions.
Usage : python3 -B cible.py I8 2 [essais]
"""
import sys
import random
import time
from itertools import product
from fractions import Fraction as Fr
import petits_cas as pc
from algebre import rank, row_space_basis
from modele import dims

nom = sys.argv[1]
cible = int(sys.argv[2])
essais = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
spec = next(x for x in pc.INSTANCES if x[0].startswith(nom + ' '))
(nm, cl, n, r, Q, R, gr, mode) = spec
inst = pc.instance_depuis_horaires(nm, cl, n, r, Q, R, gr, mode)
sigs, exh = pc.signatures(inst)
caps = [[len(S) for S in inst['groupes'][t]] for t in inst['X']]
confs = []
for dconf in product(*[[d for tot in range(0, cible + 1) for d in pc.compositions(tot, c)] for c in caps]):
    if pc.config_ok(sigs, inst, dconf):
        # on ne garde que les configurations minimales (aucune dimension ne peut baisser)
        mini = True
        for ti in range(len(dconf)):
            for h in range(len(dconf[ti])):
                if dconf[ti][h] > 0:
                    d2 = [list(x) for x in dconf]
                    d2[ti][h] -= 1
                    if pc.config_ok(sigs, inst, [tuple(x) for x in d2]):
                        mini = False
        if mini:
            confs.append(dconf)
print(f"{nm} : {len(confs)} configurations minimales admises par L4 avec max ρ_t ≤ {cible}")
rng = random.Random(4242)
pools = {}
t0 = time.time()
trouve = None
for dconf in confs:
    for it in range(essais):
        esp = {}
        for ti, t in enumerate(inst['X']):
            esp[t] = []
            for h, S in enumerate(inst['groupes'][t]):
                s = len(S)
                d = dconf[ti][h]
                if d == 0:
                    esp[t].append([])
                elif d == s:
                    esp[t].append([[Fr(int(i == j)) for i in range(s)] for j in range(s)])
                else:
                    if s not in pools:
                        pools[s] = pc.pool(s, rng)
                    while True:
                        vecs = [list(rng.choice(pools[s])) for _ in range(d)]
                        if rank(vecs) == d:
                            break
                    esp[t].append(row_space_basis(vecs, s))
        if pc.toutes_faisables(inst, esp):
            trouve = (dconf, esp)
            break
    if trouve:
        break
print(f"durée {time.time() - t0:.1f} s")
if trouve:
    dconf, esp = trouve
    sch, nv, p0 = pc.schema_explicite(inst, esp)
    print(f"TROUVÉ : configuration {dconf}, ρ_t = {[sum(dims(sch, t)) for t in inst['X']]}, violations de (3) = {nv}, P(0)/degré : {p0}")
    for t in inst['X']:
        print(f"  t = {t} : " + " ; ".join(f"g{h} = Vect{[[str(x) for x in v] for v in b]}" for h, b in enumerate(esp[t])))
else:
    print("aucun espace trouvé : l'encadrement reste ouvert")
