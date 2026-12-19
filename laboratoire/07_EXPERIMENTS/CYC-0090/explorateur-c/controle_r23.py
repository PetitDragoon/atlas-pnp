"""Contrôle positif de r23_quatre_termes.search (explorateur C, CYC-0090).

On plante une écriture à 4 termes : trois termes prolongent (deux fois, au
hasard) une classe de C_2 (x) C_2 ; le quatrième est un terme élémentaire
aléatoire nul sur E0 (copie z = (1,0)), de coefficient entier de Gauss
aléatoire. On fournit à search les cibles (multipliées par D) de f' et on
vérifie que l'écriture plantée est retrouvée.
"""
import json
import random
from recollement import extensions, exact_coeffs, is_stab
from r23_quatre_termes import search
from stab import stabilizer_states

IP = [1, 1j, -1, -1j]
cval = lambda v: 0j if v < 0 else IP[v]
data = json.load(open("classes_2_2.json"))
F2 = [1 if (p & 3) and (p >> 2) & 3 else 0 for p in range(16)]
S4 = stabilizer_states(4)
S5 = stabilizer_states(5) if False else None
random.seed(11)
ok = 0
T = 6
for trial in range(T):
    cl = data["classes"][trial % 2]
    terms = [tuple(t) for t in cl]
    D, n = exact_coeffs(F2, terms)
    planted = []
    for t in terms:
        h = t
        for _ in range(2):
            ext = extensions(h)
            nz = [e for e in ext if any(v >= 0 for v in e)]
            h = h + random.choice(nz)
        planted.append(h)
    # quatrième terme : nul sur E0 ; sur bits 4,5 != (0,0)
    mode = trial % 3
    if mode == 0:      # non nul sur la moitié bit 4 = 1 (16 points), prolongé
        h4 = tuple([-1] * 16) + random.choice(S4)
        ext = extensions(h4)
        h4 = h4 + random.choice([e for e in ext if any(v >= 0 for v in e)])
    else:              # nul sur E1, non nul seulement sur bit 5 = 1
        a, b = random.choice(S4), random.choice(S4)
        lo = tuple([-1] * 16) + a
        ext = extensions(lo)
        hi = random.choice([e for e in ext if any(v >= 0 for v in e)])
        h4 = tuple([-1] * 32) + hi
    assert all(is_stab(t) for t in planted + [h4])
    n4 = complex(random.choice([1, -2, 3]), random.choice([0, 1]))
    tot = [sum(n[j] * cval(planted[j][p]) for j in range(3)) + n4 * cval(h4[p]) for p in range(64)]
    assert all(tot[p] == D * F2[p] for p in range(16))
    sols = search(tot[16:32], tot[32:64], False, prescaled=True, verbose=False)
    def nrm(t):
        f0 = next(v for v in t if v >= 0)
        return tuple((v - f0) % 4 if v >= 0 else -1 for v in t)
    want = [nrm(t) for t in planted + [h4]]
    found = any([nrm(x) for x in s[2]] == want for s in sols if s[0] != "rang3")
    ok += found
    print("essai", trial, "mode", mode, "solutions", len(sols), "plantée retrouvée", found, flush=True)
print("retrouvées", ok, "sur", T)
