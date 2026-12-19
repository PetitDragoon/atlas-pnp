"""Compare brute_n{n}_k{k}_{mode}.json à resultats_n{n}_k{k}.json (r et r_ord)."""
import json, sys
from moteur import Moteur, BASE
SX = '' if BASE == 'B2' else '_ET'
n, k, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
M = Moteur(n)
eng = {o['rep']: o for o in json.load(open(f"resultats{SX}_n{n}_k{k}.json"))}
br = {int(f): v for f, v in json.load(open(f"brute{SX}_n{n}_k{k}_{mode}.json")).items()}
ok = bad = 0
nb_fonctions_moteur = 2 * sum(o['taille'] for o in eng.values())
for f, (r, ro) in br.items():
    g = M.norm(f)
    o = eng[M.orbite_min(g)]
    r_m = (1 << (k - 1)) * o['rprime']
    ro_m = (1 << k) * (1 << (k - 1)) * o['sum_elin']
    if (r, ro) == (r_m, ro_m):
        ok += 1
    else:
        bad += 1
        if bad < 5: print("desaccord", hex(f), r, r_m, ro, ro_m)
print(f"n={n} k={k} {mode}: fonctions brute {len(br)} / moteur {nb_fonctions_moteur} ; accords {ok}, desaccords {bad}")
