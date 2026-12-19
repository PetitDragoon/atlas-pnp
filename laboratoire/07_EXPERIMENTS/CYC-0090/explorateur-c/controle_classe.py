"""Contrôle positif de la recherche par collisions (explorateur C, CYC-0090).

On plante F' = c1 g1 + c2 g2 + c3 g3 avec trois termes élémentaires tirés au
hasard sur 4 bits et des coefficients entiers de Gauss non nuls ; on lance la
recherche de classe_decomp._work avec g1 imposé ; le triplet planté doit être
retrouvé. On vérifie aussi que les termes de chaque classe de C_2 (x) C_2 sont
invariants par GL(2,2) x GL(2,2) (fait utilisé dans la preuve à la main).
"""
import random
import json
import classe_decomp as cd
from stab import stabilizer_states, to_complex, product_symmetries, apply_perm

states = stabilizer_states(4)
random.seed(7)
ok = 0
T = 12
for trial in range(T):
    idx = random.sample(range(len(states)), 3)
    coefs = [complex(random.choice([1, -1, 2, 3]), random.choice([0, 1, -2])) for _ in range(3)]
    gs = [to_complex(states[i]) for i in idx]
    Fp = [sum(coefs[j] * gs[j][p] for j in range(3)) for p in range(16)]
    cd._G['F'] = Fp
    cd._G['cs'] = [to_complex(s) for s in states]
    r2, tr = cd._work(idx[0])
    found = tuple(sorted(idx)) in set(tr)
    ok += found
    print("essai", trial, "triplet retrouvé", found, "écritures trouvées", len(tr), "rang2", len(r2))
print("retrouvés", ok, "sur", T)

data = json.load(open("classes_2_2.json"))
perms = product_symmetries(2, 2, swap=False)
inv = all(apply_perm(tuple(t), pm) == tuple(t) for cl in data["classes"] for t in cl for pm in perms)
print("termes des classes invariants par GL(2,2)^2 :", inv)
