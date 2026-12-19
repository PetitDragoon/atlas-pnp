"""Schémas « par perte » : chaque espace 𝓡_{t,h} est engendré par des vecteurs de base e_x.
Alors (3) se découple coordonnée par coordonnée : l'occurrence (e, v) est faisable si et seulement si
le nombre de points où elle est étrangère et où v n'est pas mesurée est au plus R (preuve dans le rapport).
On calcule exactement le plus petit max_t ρ_t et le plus petit Σ_t ρ_t parmi ces schémas,
et on les compare aux encadrements de ρ* (lignes quelconques).
Contrôle croisé : la règle de faisabilité est comparée au critère linéaire L17 sur des tirages.
Sortie : sortie_analyse_perte.txt
"""
import random
from itertools import product, combinations
from fractions import Fraction as Fr
import petits_cas as pc

out = []


def log(s):
    print(s, flush=True)
    out.append(s)


def etrangere(inst, e, v, t):
    return v not in inst['groupes'][t][inst['alpha'][t][e]]


def optimum_perte(inst):
    X = inst['X']
    R = inst['R']
    n = inst['n']
    occ_de = {v: [e for (e, w) in inst['occ'] if w == v] for v in range(n)}
    # pour chaque variable : ensembles U_v de points mesurés admissibles (minimaux)
    choix = {}
    for v in range(n):
        adm = []
        for k in range(len(X) + 1):
            for U in combinations(range(len(X)), k):
                Us = set(U)
                if all(sum(1 for i, t in enumerate(X) if etrangere(inst, e, v, t) and i not in Us) <= R for e in occ_de[v]):
                    if not any(set(A) <= Us for A in adm):
                        adm.append(U)
        choix[v] = adm
    best_max = None
    best_sum = None
    # recherche exhaustive (petites instances)
    for sel in product(*[choix[v] for v in range(n)]):
        charge = [0] * len(X)
        for U in sel:
            for i in U:
                charge[i] += 1
        m, s = max(charge), sum(charge)
        if best_max is None or m < best_max:
            best_max = m
        if best_sum is None or s < best_sum:
            best_sum = s
    return best_max, best_sum


def controle_regle(inst, rng, nb=30):
    """Compare la règle de découplage à L17 pour des espaces de coordonnées tirés au hasard."""
    ech = 0
    for _ in range(nb):
        esp = {}
        mes = {}
        for t in inst['X']:
            esp[t] = []
            for S in inst['groupes'][t]:
                T = [x for x in S if rng.random() < 0.5]
                mes.update({(t, x): True for x in T})
                esp[t].append([[Fr(int(y == x)) for y in S] for x in T])
        for o, (e, v) in enumerate(inst['occ']):
            regle = sum(1 for t in inst['X'] if etrangere(inst, e, v, t) and not mes.get((t, v))) <= inst['R']
            if regle != (pc.faisable(inst, esp, o) is not None):
                ech += 1
    return ech


rng = random.Random(77)
ENC = {}  # encadrements de ρ*_max et ρ*_Σ, repris de sortie_petits_cas.txt et des recherches guidées
for spec in pc.INSTANCES:
    (nm, cl, n, r, Q, R, gr, mode) = spec
    inst = pc.instance_depuis_horaires(nm, cl, n, r, Q, R, gr, mode)
    bm, bs = optimum_perte(inst)
    ech = controle_regle(inst, rng)
    log(f"{nm} : schémas par perte, min max_t ρ_t = {bm}, min Σ_t ρ_t = {bs} ; règle de découplage contre L17 : échecs {ech}")
open('sortie_analyse_perte.txt', 'w').write('\n'.join(out) + '\n')
