# Relance : python3 -I -B e5_aleatoire.py > sortie_e5_aleatoire.txt
# E5 (et E7) sur des ensembles Z non symétriques :
#  (1) 300 ensembles Z tirés au hasard (graine 20261215) dans les six témoins, n = 1, 2, q = 1, 2, 3 ;
#  (2) balayage exhaustif, pour n = 1 et chaque témoin, de TOUTES les familles non vides de
#      « types de points » (un type = la partition des entrées par les valeurs rendues), jusqu'à
#      4 types, q = 1, 2, 3.
# Pour chaque cas : valeur exacte du jeu de décision (tous arbres adaptatifs) contre (1-k)/(2-k) ;
# restitution : valeur exacte contre les deux minorations générales (N-C_q)/(N+1) et décision ;
# on compte aussi les cas où l'adaptativité fait mieux que le non adaptatif.
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, combinations
from fractions import Fraction
from commun import temoins, u_vals, H_def
from jeux import *

t0 = time.time()
rng = random.Random(20261215)
T = temoins()
ecarts = 0
cas = 0
adapt_aide_res = []
adapt_aide_dec = 0
egal_borne = 0
stables = 0
formule_C_fausse = 0
ex_C = []

def stable(Z, n):
    Zs = set(Z)
    for z in Z:
        for i in range(n):
            w = list(z); w[2 * i], w[2 * i + 1] = w[2 * i + 1], w[2 * i]
            if tuple(w) not in Zs:
                return False
    return True
for it in range(300):
    S = rng.choice(T)
    n = rng.choice((1, 2))
    N = 2 ** n
    taille = rng.randint(1, 6)
    Z = [tuple(rng.randrange(S.k) for _ in range(2 * n)) for _ in range(taille)]
    inst = Instance(S, n, Z)
    stables += stable(Z, n)
    for q in (1, 2, 3):
        k = inst.kappa(q)
        Cq = inst.C(q)
        vd, _ = inst.valeur("dec", q)
        vdna, _ = inst.valeur("dec", q, adaptatif=False)
        vr, _ = inst.valeur("res", q)
        vrna, _ = inst.valeur("res", q, adaptatif=False)
        cas += 1
        if vd != formule_dec_C(N, Cq):
            formule_C_fausse += 1
            if len(ex_C) < 3:
                ex_C.append((S.nom, n, Z, q, "C_q=%d" % Cq, "kappa=%s" % k, "valeur=%s" % vd, "(N-C)/(2N-C)=%s" % formule_dec_C(N, Cq)))
        ok = vd == formule_dec_kappa(k) and vr >= Fraction(N - Cq, N + 1) and vr >= vd and vdna == vd
        if vr == Fraction(N - Cq, N + 1):
            egal_borne += 1
        if vr < vrna:
            adapt_aide_res.append((S.nom, n, Z, q, vr, vrna))
        if not ok:
            ecarts += 1
            print("ECART", S.nom, n, Z, q, k, vd, vdna, vr)
print("(1) aléatoire : %d cas (300 ensembles x 3 valeurs de q), écarts : %d" % (cas, ecarts))
print("    ensembles stables par les échanges de rails : %d sur 300" % stables)
print("    cas où la valeur diffère de (N-C_q)/(2N-C_q) (la formule en C_q demande la symétrie) : %d ; exemples :" % formule_C_fausse)
for x in ex_C:
    print("     ", x)
print("    restitution égale à (N-C_q)/(N+1) dans %d cas sur %d" % (egal_borne, cas))
print("    cas où l'adaptativité améliore la restitution : %d" % len(adapt_aide_res))
for x in adapt_aide_res[:10]:
    print("     ", x)

# (2) balayage exhaustif des familles de types, n = 1
cas2 = 0
ec2 = 0
aide2 = 0
ex_aide = []
for S in T:
    n = 1
    types = {}
    for z in product(range(S.k), repeat=2):
        inst1 = Instance(S, n, [z])
        types.setdefault(inst1.parts[0], z)
    reps = list(types.values())
    for r in range(1, min(4, len(reps)) + 1):
        for fam in combinations(reps, r):
            inst = Instance(S, n, list(fam))
            for q in (1, 2, 3):
                k = inst.kappa(q)
                vd, _ = inst.valeur("dec", q)
                vr, _ = inst.valeur("res", q)
                vrna, _ = inst.valeur("res", q, adaptatif=False)
                cas2 += 1
                Cq = inst.C(q)
                if not (vd == formule_dec_kappa(k) and vr >= Fraction(2 - Cq, 3) and vr >= vd):
                    ec2 += 1
                    print("ECART2", S.nom, fam, q)
                if vr < vrna:
                    aide2 += 1
                    if len(ex_aide) < 5:
                        ex_aide.append((S.nom, fam, q, vr, vrna))
    print("    %s, n = 1 : %d types de points" % (S.nom, len(reps)))
print("(2) balayage exhaustif n = 1 : %d cas, écarts : %d ; l'adaptativité aide la restitution dans %d cas" % (cas2, ec2, aide2))
for x in ex_aide:
    print("     ", x)
print("durée %.1f s" % (time.time() - t0))
