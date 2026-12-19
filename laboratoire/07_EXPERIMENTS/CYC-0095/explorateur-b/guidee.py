"""Recherche guidée d'un majorant (complète petits_cas.py).

Pour réduire la dimension de 𝓡_{t0,h0}, on calcule, pour chaque occurrence o étrangère à h0 en t0,
l'ensemble affine V_o des restrictions P_o(t0)|_{S_{t0,h0}} compatibles avec toutes les autres contraintes
(système L17 sans les lignes de (t0, h0)). Un nouvel espace de dimension d est engendré par d points
tirés dans des V_o. On garde la réduction si toutes les occurrences restent faisables (L17).
Tout résultat est reconstruit et vérifié en fractions (petits_cas.schema_explicite).
Usage : python3 -B guidee.py I8 [objectif max|sum] [départs]
"""
import sys
import random
import time
from fractions import Fraction as Fr
import petits_cas as pc
from algebre import rank, row_space_basis, solve, nullspace
from modele import dims


def systeme_sans(inst, esp, o, t0, h0):
    n, R = inst['n'], inst['R']
    e, v = inst['occ'][o]
    A, b = [], []
    for t in inst['X']:
        for h, S in enumerate(inst['groupes'][t]):
            if h == inst['alpha'][t][e] or not S or (t == t0 and h == h0):
                continue
            for nu in pc.orth(esp[t][h], len(S)):
                row = [Fr(0)] * (n * R)
                for j in range(1, R + 1):
                    for ix, x in enumerate(S):
                        if nu[ix]:
                            row[(j - 1) * n + x] += nu[ix] * t ** j
                A.append(row)
                b.append(-nu[S.index(v)] if v in S else Fr(0))
    return A, b


def ensemble_affine(inst, esp, o, t0, h0):
    """V_o : (point, directions) dans Q^{S_{t0,h0}}."""
    n, R = inst['n'], inst['R']
    e, v = inst['occ'][o]
    S = inst['groupes'][t0][h0]
    A, b = systeme_sans(inst, esp, o, t0, h0)
    x0 = solve(A, b, n * R)
    if x0 is None:
        return None
    N = nullspace(A, n * R) if A else [[Fr(int(i == j)) for i in range(n * R)] for j in range(n * R)]

    def restr(x, cst):
        return [(Fr(int(s == v)) if cst else Fr(0)) + sum(t0 ** j * x[(j - 1) * n + s] for j in range(1, R + 1)) for s in S]
    p = restr(x0, True)
    dirs = [restr(z, False) for z in N]
    dirs = [d for d in dirs if any(d)]
    return p, dirs


def recherche(inst, objectif='max', departs=10, essais=40, rng=None, budget=600.0):
    rng = rng or random.Random(1)
    t0clock = time.time()
    best = None
    for dep in range(departs):
        esp = {t: [[[Fr(int(i == j)) for i in range(len(S))] for j in range(len(S))] for S in inst['groupes'][t]]
               for t in inst['X']}
        progres = True
        while progres and time.time() - t0clock < budget:
            progres = False
            cands = []
            for t in inst['X']:
                rt = sum(len(b) for b in esp[t])
                for h, S in enumerate(inst['groupes'][t]):
                    if esp[t][h]:
                        cands.append((rt, rng.random(), t, h))
            if objectif == 'max':
                cands.sort(reverse=True)
            else:
                rng.shuffle(cands)
            for (_, _, t, h) in cands:
                S = inst['groupes'][t][h]
                cur = esp[t][h]
                dnew = len(cur) - 1
                conc = [o for o, (e, v) in enumerate(inst['occ']) if inst['alpha'][t][e] != h]
                Vs = []
                for o in conc:
                    V = ensemble_affine(inst, esp, o, t, h)
                    if V is not None:
                        Vs.append(V)
                if not Vs:
                    esp[t][h] = []
                    progres = True
                    break
                for _ in range(essais):
                    if dnew == 0:
                        sub = []
                    else:
                        vecs = []
                        for _k in range(dnew):
                            p, dirs = rng.choice(Vs)
                            y = list(p)
                            for dvec in dirs:
                                c = Fr(rng.randint(-2, 2))
                                if c:
                                    y = [a + c * b for a, b in zip(y, dvec)]
                            vecs.append(y)
                        if rank(vecs) < dnew:
                            continue
                        sub = row_space_basis(vecs, len(S))
                    esp[t][h] = sub
                    if pc.toutes_faisables(inst, esp, conc):
                        progres = True
                        break
                    esp[t][h] = cur
                if progres:
                    break
        rm = [sum(len(b) for b in esp[t]) for t in inst['X']]
        key = (max(rm), sum(rm)) if objectif == 'max' else (sum(rm), max(rm))
        if best is None or key < best[0]:
            best = (key, {t: [list(b) for b in esp[t]] for t in inst['X']})
        if time.time() - t0clock > budget:
            break
    return best[1]


if __name__ == '__main__':
    nom = sys.argv[1]
    obj = sys.argv[2] if len(sys.argv) > 2 else 'max'
    dep = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    spec = next(x for x in pc.INSTANCES if x[0].startswith(nom + ' '))
    (nm, cl, n, r, Q, R, gr, mode) = spec
    inst = pc.instance_depuis_horaires(nm, cl, n, r, Q, R, gr, mode)
    t0 = time.time()
    esp = recherche(inst, obj, dep, rng=random.Random(gr * 7 + 1))
    sch, nv, p0 = pc.schema_explicite(inst, esp)
    rho = [sum(dims(sch, t)) for t in inst['X']]
    nf, e1, e3, e4, tendus = pc.controle_familles(sch, R)
    lignes = [f"{nm} (recherche guidée, objectif {obj}, {dep} départs, {time.time() - t0:.1f} s) : ρ_t = {rho}, max {max(rho)}, Σ {sum(rho)} ; "
              f"violations de (3) = {nv}, P(0)=e_v et degré ≤ R : {p0} ; familles contrôlées {nf}, échecs L1/L3'/L4 = {e1}/{e3}/{e4}"]
    for t in inst['X']:
        lignes.append(f"  t = {t} : " + " ; ".join(f"g{h} (dim {len(b)}) = Vect{[[str(x) for x in v] for v in b]}" for h, b in enumerate(esp[t])))
    print('\n'.join(lignes))
    open(f'sortie_guidee_{nom}_{obj}.txt', 'w').write('\n'.join(lignes) + '\n')
