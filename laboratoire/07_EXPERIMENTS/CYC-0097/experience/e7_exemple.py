# Relance : python3 -I -B e7_exemple.py > sortie_e7_exemple.txt
# E7 : l'adaptativité aide la restitution (Pi3, n = 2).
# z_pair = (Z_{1,0}, Z_{1,1}, Z_{2,0}, Z_{2,1}) = (vide, {0}, {0}, {1}) ; Z = ses 4 translatés
# (échanges de rails) et les 4 points cohérents.  Puis Z = translatés seuls.
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from commun import pi3, u_vals, H_def, D_of
from jeux import *

t0 = time.time()
S = pi3()
e = {nm: i for i, nm in enumerate(S.noms)}
zp = (e["{}"], e["{0}"], e["{0}"], e["{1}"])
us = u_vals(S, zp, 2); h = H_def(S, us)
print("z_pair : u =", [S.noms[x] for x in us], "H =", S.noms[h], "D =", D_of(S, us, h),
      "G_a =", [S.noms[S.A[h][S.M[x][x]]] for x in us])
trans = []
for s1, s2 in product((0, 1), repeat=2):
    z = list(zp)
    if s1: z[0], z[1] = z[1], z[0]
    if s2: z[2], z[3] = z[3], z[2]
    trans.append(tuple(z))
coh = []
for w in product((0, 1), repeat=2):
    z = []
    for i in range(2):
        z += [S.u if w[i] == c else S.z for c in (0, 1)]
    coh.append(tuple(z))
for nom, Z in (("translatés + cohérents", trans + coh), ("translatés seuls", trans)):
    inst = Instance(S, 2, Z)
    for q in (1, 2, 3, 4):
        vr, _ = inst.valeur("res", q)
        vrna, _ = inst.valeur("res", q, adaptatif=False)
        vd, _ = inst.valeur("dec", q)
        M, Mp = inst.M_Mp(q)
        print("%-24s q=%d : restitution adaptative %s, non adaptative %s ; décision %s ; M=%d M'=%d" % (
            nom, q, vr, vrna, vd, M, Mp))
print("durée %.2f s" % (time.time() - t0))
