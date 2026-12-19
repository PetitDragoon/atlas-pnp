"""Contrôle positif du recollement (explorateur C, CYC-0090).

On plante une écriture à 3 termes : on part d'une classe de C_2 (x) C_2,
on prolonge chaque terme deux fois au hasard (prolongements élémentaires),
on calcule f' = somme des c_j g_j sur 6 bits, puis on relance le recollement
avec f' pour cible. L'écriture plantée doit être retrouvée à chaque essai.
"""
import json
import random
from recollement import extensions, exact_coeffs, step, is_stab

data = json.load(open("classes_2_2.json"))
F2 = [1 if (p & 3) and (p >> 2) & 3 else 0 for p in range(16)]
IP = [1, 1j, -1, -1j]
cval = lambda v: 0j if v < 0 else IP[v]
random.seed(2026)
found = 0
trials = 0
for cl in data["classes"]:
    terms = [tuple(t) for t in cl]
    D, n = exact_coeffs(F2, terms)
    for trial in range(10):
        planted = []
        for t in terms:
            h = t
            for _ in range(2):
                ext = extensions(h)
                nz = [e for e in ext if any(v >= 0 for v in e)]
                h = h + random.choice(nz if random.random() < 0.8 else ext)
            assert is_stab(h)
            planted.append(h)
        tot = [sum(n[j] * cval(planted[j][p]) for j in range(3)) for p in range(64)]
        targets = [tot[16:32], tot[32:64]]
        sols = [(1, n, terms)]
        for tg in targets:
            sols = step(sols, tg, False)
        ok = any([tuple(x) for x in s[2]] == planted for s in sols)
        trials += 1
        found += ok
        print("classe", data["classes"].index(cl), "essai", trial, "solutions", len(sols), "plantée retrouvée", ok)
print("retrouvées", found, "sur", trials)
