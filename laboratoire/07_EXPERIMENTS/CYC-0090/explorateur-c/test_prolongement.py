"""Contrôle du lemme de prolongement et du test is_stab (explorateur C, CYC-0090).

Pour n = 2, 3, 4 : on compare, pour chaque terme élémentaire h sur n bits,
l'ensemble des moitiés h' telles que (h, h') soit élémentaire sur n+1 bits
(obtenu par énumération directe des termes sur n+1 bits) avec la liste
produite par recollement.extensions(h). Version réelle comprise.
On vérifie aussi que is_stab reconnaît exactement les termes énumérés sur 4 bits
(parmi les vecteurs à valeurs dans {0, ±1, ±i} de petit support : échantillon).
"""
import random
from stab import stabilizer_states
from recollement import extensions, is_stab
import sys
NS = [int(a) for a in sys.argv[1:]] or [2, 3]

for real in (False, True):
    for n in NS:
        S = stabilizer_states(n + 1, real=real)
        N = 2 ** n
        ext = {}
        for s in S:
            lo, hi = s[:N], s[N:]
            if all(v < 0 for v in lo):
                continue
            ext.setdefault(lo, set()).add(hi)
        bad = 0
        for h, his in ext.items():
            if set(extensions(h, real)) != his:
                bad += 1
        print("réel" if real else "complexe", "n =", n, "termes h :", len(ext),
              "désaccords :", bad)

S4 = set(stabilizer_states(4))
print("is_stab sur les 36720 termes :", all(is_stab(s) for s in S4))
random.seed(1)
cnt = 0
fp = 0
for _ in range(200000):
    v = tuple(random.choice([-1, -1, 0, 1, 2, 3]) for _ in range(16))
    if all(x < 0 for x in v):
        continue
    first = next(x for x in v if x >= 0)
    v = tuple((x - first) % 4 if x >= 0 else -1 for x in v)
    a = is_stab(v)
    b = v in S4
    cnt += 1
    fp += (a != b)
print("échantillon aléatoire :", cnt, "vecteurs, désaccords is_stab :", fp)
