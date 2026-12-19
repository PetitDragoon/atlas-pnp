"""Contrôles exacts pour L17 (critère linéaire, deux sens), L22 (une ligne « somme » par groupe),
L16 (ii) / L21 (ρ^C >= rang W >= c_F >= famille sans cycle) et les exemples limites.
Sortie : sortie_verif_q345.txt
"""
import random
from fractions import Fraction as Fr
from itertools import product
import petits_cas as pc
import horaires
from algebre import rank, row_space_basis, solve, pnorm, peval
from modele import dims, espaces_minimaux, verifie_condition3, occurrences

rng = random.Random(345)
out = []


def log(s):
    print(s, flush=True)
    out.append(s)


def instance_libre(clauses, n, X, ngroupes, R, rng):
    groupes = {}
    alpha = {}
    for t in X:
        lab = [rng.randrange(ngroupes) for _ in range(n)]
        G = [[v for v in range(n) if lab[v] == g] for g in range(ngroupes)]
        groupes[t] = G
        alpha[t] = [rng.randrange(ngroupes) for _ in clauses]
    return dict(nom='libre', clauses=clauses, n=n, X=X, groupes=groupes, alpha=alpha, R=R, occ=occurrences(clauses))


def espaces_aleatoires(inst, rng):
    esp = {}
    for t in inst['X']:
        esp[t] = []
        for S in inst['groupes'][t]:
            s = len(S)
            d = rng.randint(0, s) if s else 0
            if d == 0:
                esp[t].append([])
            else:
                while True:
                    vecs = [[Fr(rng.randint(-1, 1)) for _ in range(s)] for _ in range(d)]
                    if rank(vecs) == d:
                        break
                esp[t].append(row_space_basis(vecs, s))
    return esp


# ---------------- L17 : deux sens ----------------
form = [(pc.K4, 4), (pc.FANO, 7), (pc.CHAINE, 5)]
nb = 0
incoh = 0
nfais = 0
for it in range(60):
    cl, n = rng.choice(form)
    nX = rng.randint(2, 4)
    X = [Fr(x) for x in rng.sample([1, 2, 3, -1, Fr(1, 2), 5, -3], nX)]
    R = rng.randint(1, nX - 1)
    inst = instance_libre(cl, n, X, rng.randint(2, 3), R, rng)
    esp = espaces_aleatoires(inst, rng)
    for o in range(len(inst['occ'])):
        p = pc.faisable(inst, esp, o)
        d = pc.certificat_dual(inst, esp, o)
        nb += 1
        if (p is None) == (d is None):
            incoh += 1
        if p is not None:
            nfais += 1
log(f"L17 : {nb} systèmes (60 instances libres, points rationnels, R de 1 à |X| − 1, espaces aléatoires) : "
    f"faisables {nfais}, infaisables {nb - nfais} ; cas où « solution » et « certificat dual » coexistent ou manquent tous deux : {incoh}")


# ---------------- L22 : une ligne « somme » par groupe ----------------
def espaces_somme(inst):
    return {t: [[[Fr(1)] * len(S)] if S else [] for S in inst['groupes'][t]] for t in inst['X']}


nb = 0
e_suff = 0
e_nec = 0
e_crit = 0
crit_testes = 0
stats = [0, 0]
for it in range(150):
    cl, n = rng.choice(form)
    nX = rng.randint(2, 5)
    X = [Fr(x) for x in rng.sample([1, 2, 3, 4, -1, Fr(1, 2), 5, -3], nX)]
    R = rng.randint(1, nX)
    inst = instance_libre(cl, n, X, rng.randint(2, 4), R, rng)
    esp = espaces_somme(inst)
    for o, (e, v) in enumerate(inst['occ']):
        fais = pc.faisable(inst, esp, o) is not None
        stats[fais] += 1
        nb += 1
        Z = []
        Zx = {x: 0 for x in range(n) if x != v}
        for t in X:
            G = inst['groupes'][t]
            g = next(h for h, S in enumerate(G) if v in S)
            if g != inst['alpha'][t][e]:
                if len(G[g]) >= 2:
                    Z.append(t)
                for x in G[g]:
                    if x != v:
                        Zx[x] += 1
        if len(Z) <= R and not fais:
            e_suff += 1
        if fais and any(c > R for c in Zx.values()):
            e_nec += 1
        if R == nX - 1:
            crit_testes += 1
            gens = []
            for t in X:
                for h, S in enumerate(inst['groupes'][t]):
                    if not S:
                        continue
                    if h == inst['alpha'][t][e]:
                        for x in S:
                            gens.append([Fr(int(y == x)) for y in range(n)])
                    else:
                        gens.append([Fr(int(y in S)) for y in range(n)])
            ev = [Fr(int(y == v)) for y in range(n)]
            dans = rank(gens + [ev]) == rank(gens) if gens else False
            if dans != fais:
                e_crit += 1
log(f"L22 : {nb} occurrences (150 instances libres, 2 à 4 groupes, 2 à 5 points, R de 1 à |X|) avec une seule ligne « somme » par groupe : "
    f"faisables {stats[1]}, infaisables {stats[0]} ; échecs de la condition suffisante |Z| ≤ R : {e_suff} ; "
    f"échecs de la condition nécessaire |Z(x′)| ≤ R : {e_nec} ; R = |X| − 1 : {crit_testes} cas, échecs du critère exact : {e_crit}")


# ---------------- L16 (ii) / L21 : ρ^C >= rang W >= rang(E - A(0)) >= famille sans cycle ----------------
def verifie_L21(spec, choix):
    (nm, cl, n, r, Q, R, gr, mode) = spec
    inst = pc.instance_depuis_horaires(nm, cl, n, r, Q, R, gr, mode)
    Rs = R + 1
    sch, info = horaires.construit(cl, n, r, Q, Rs, inst['a'], inst['d'], choix)
    occ = sch['occ']
    labs = info['labs']
    idx = {u: i for i, u in enumerate(labs)}
    L = len(labs)
    M0 = info['M0']
    IM = [[Fr(int(i == j)) - M0.get((labs[i], labs[j]), Fr(0)) for j in range(L)] for i in range(L)]
    C = row_space_basis(IM, L)
    lab = [(inst['a'][v], inst['d'][e]) for (e, v) in occ]
    copie = []
    vus = {}
    for u in lab:
        copie.append(vus.get(u, 0))
        vus[u] = vus.get(u, 0) + 1
    h = info['h']
    occupant = {(copie[o], lab[o]): o for o in range(len(occ))}
    # W^T : lignes de C appliquées à chaque copie, en coordonnées de variables
    WT = []
    for k in range(h):
        for j in range(len(C)):
            vec = [Fr(0)] * n
            for (kk, w), o2 in occupant.items():
                if kk == k:
                    vec[occ[o2][1]] += C[j][idx[w]]
            WT.append(vec)
    rW = rank(WT) if WT else 0
    # E - A(0) : partie mesurée des formes en 0
    EmA = []
    supp_ok = True
    for o, (e, v) in enumerate(occ):
        u = lab[o]
        row = [Fr(0)] * n
        for (kk, w), o2 in occupant.items():
            if kk == copie[o]:
                row[occ[o2][1]] += IM[idx[u]][idx[w]]
        EmA.append(row)
        A0 = [Fr(int(x == v)) - row[x] for x in range(n)]
        for x in range(n):
            if A0[x] != 0 and horaires.dist(inst['d'][e], inst['a'][x]) > Rs - 1:
                supp_ok = False
    rE = rank(EmA)
    # famille sans cycle gloutonne : occurrences de variables distinctes, éloignées (dist >= R_s), sans cycle
    cand = [o for o, (e, v) in enumerate(occ) if horaires.dist(inst['a'][v], inst['d'][e]) >= Rs]
    best = 0
    for essai in range(200):
        rng.shuffle(cand)
        F = []
        vs = set()
        for o in cand:
            if occ[o][1] in vs:
                continue
            F2 = F + [o]
            if sans_cycle(F2, occ, inst, Rs):
                F = F2
                vs.add(occ[o][1])
        best = max(best, len(F))
    rC = [sum(len(b) for b in sch['espaces'][t]) for t in sch['X']]
    return nm, choix, rC, rW, rE, best, supp_ok


def sans_cycle(F, occ, inst, Rs):
    arcs = {o: [o2 for o2 in F if o2 != o and horaires.dist(inst['d'][occ[o][0]], inst['a'][occ[o2][1]]) <= Rs - 1] for o in F}
    etat = {}

    def dfs(x):
        etat[x] = 1
        for y in arcs[x]:
            if etat.get(y) == 1:
                return False
            if etat.get(y) is None and not dfs(y):
                return False
        etat[x] = 2
        return True
    return all(dfs(o) for o in F if etat.get(o) is None)


ech = 0
for spec in pc.INSTANCES:
    for choix in ('zero', 'identite', 'cliques'):
        nm, ch, rC, rW, rE, fam, supp = verifie_L21(spec, choix)
        ok = supp and min(rC) >= rW >= rE >= fam
        ech += not ok
        log(f"L16 (ii) {nm.split(',')[0]} M0 = {ch} : ρ_t^C = {rC} ≥ rang Wᵀ = {rW} ≥ rang(E − A(0)) = {rE} ≥ famille sans cycle = {fam} ; support de A(0) permis : {supp} ; {'ok' if ok else 'ÉCHEC'}")
log(f"L16 (ii) : échecs = {ech}")


# ---------------- exemples limites ----------------
# (1) aucune ligne : ρ_t = 0 partout ; L17 exige que chaque occurrence étrangère perde sa variable
cl, n = pc.K4, 4
X = [Fr(1), Fr(2), Fr(3)]
inst = instance_libre(cl, n, X, 2, 2, random.Random(5))
esp0 = {t: [[] for S in inst['groupes'][t]] for t in X}
res = []
for o, (e, v) in enumerate(inst['occ']):
    nb_etr = sum(1 for t in X if v not in inst['groupes'][t][inst['alpha'][t][e]])
    fais = pc.faisable(inst, esp0, o) is not None
    res.append((nb_etr, fais))
ok = all(f == (k <= 2) for k, f in res)
log(f"Limite « aucune ligne » (K4, 3 points, R = 2) : occurrence faisable exactement quand elle est étrangère en ≤ R points : {ok} ({res})")

# (2) une seule ligne « somme », groupes fixes d'un point à l'autre
inst = instance_libre(pc.FANO, 7, [Fr(1), Fr(2), Fr(3), Fr(4)], 3, 1, random.Random(8))
G0 = inst['groupes'][Fr(1)]
a0 = inst['alpha'][Fr(1)]
for t in inst['X']:
    inst['groupes'][t] = G0
    inst['alpha'][t] = a0
esp = espaces_somme(inst)
fais = [pc.faisable(inst, esp, o) is not None for o in range(len(inst['occ']))]
# avec des groupes fixes, une ligne somme par groupe : la forme doit valoir la même chose sur tout le groupe
# en au moins |X| = 4 > R = 1 points ; on vérifie : faisable ssi v n'est pas étrangère ou est seule dans son groupe
attendu = []
for (e, v) in inst['occ']:
    g = next(h for h, S in enumerate(G0) if v in S)
    attendu.append(g == a0[e] or len(G0[g]) == 1)
log(f"Limite « groupes fixes, une ligne somme » (Fano, 3 groupes, 4 points, R = 1) : faisable ⇔ (non étrangère ou groupe singleton) : {fais == attendu}")

open('sortie_verif_q345.txt', 'w').write('\n'.join(out) + '\n')
