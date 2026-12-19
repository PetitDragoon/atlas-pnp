"""Question 4 (et contrôles des questions 1 et 3) sur de petites instances explicites.

Pour chaque instance (formule, points X = {1..Q}, groupes et affectations des clauses fixés en chaque point,
degré R du modèle) :
  - minorant certifié de rho*_max = min max_t rho_t et de rho*_sum = min Σ_t rho_t :
    plus petite configuration de dimensions (d_{t,h}) qui satisfait L4 sous la forme fine L3'
    pour toutes les familles de variables distinctes (exhaustif si n <= 8) ;
  - majorant certifié : espaces explicites trouvés par recherche locale, formes reconstruites par le
    critère linéaire L17, schéma complet vérifié en fractions (condition (3), P(0) = e_v, degré <= R) ;
  - schéma par horaires sur les mêmes groupes (degré R du modèle = R_s - 1) : rho_t des mesures
    du manuscrit (rho^C) et des plus petits espaces pour ses formes (rho^min), r*h*c ;
  - contrôle de L1, L3' et L4 avec les rangs exacts sur les schémas obtenus.
Sortie : sortie_petits_cas.txt
"""
import random
import sys
import time
from fractions import Fraction as Fr
from itertools import product, combinations
from algebre import (rank, rref, row_space_basis, solve, nullspace, peval, pnorm, pdeg, pmat_det, ord_at)
from modele import (occurrences, verifie_condition3, verifie_P0, espaces_minimaux, dims, chute_L3prime,
                    rang_famille_en, matrice_famille, groupe_de)
import horaires

random.seed(950095)
out = []


def log(s=''):
    print(s, flush=True)
    out.append(s)


# ------------------------------------------------------------------ instances
K4 = [[0, 1, 2], [1, 2, 3], [0, 2, 3], [0, 1, 3]]
FANO = [[0, 1, 3], [1, 2, 4], [2, 3, 5], [3, 4, 6], [4, 5, 0], [5, 6, 1], [6, 0, 2]]
DISJ = [[0, 1, 2], [3, 4, 5]]
CHAINE = [[0, 1, 2], [1, 2, 3], [2, 3, 4], [0, 3, 4]]
PET_ADJ = {0: [1, 4, 5], 1: [0, 2, 6], 2: [1, 3, 7], 3: [2, 4, 8], 4: [3, 0, 9],
           5: [0, 7, 8], 6: [1, 8, 9], 7: [2, 9, 5], 8: [3, 5, 6], 9: [4, 6, 7]}
PETERSEN = [sorted(PET_ADJ[x]) for x in range(10)]


def horaires_aleatoires(clauses, n, r, Q, rng, mode='majorite'):
    # horaires de variables équilibrés à chaque position (tourniquet mélangé)
    a = [[0] * Q for _ in range(n)]
    for t in range(Q):
        perm = list(range(n))
        rng.shuffle(perm)
        for i, v in enumerate(perm):
            a[v][t] = i % r
    a = [tuple(x) for x in a]
    d = []
    for c in clauses:
        dd = []
        for t in range(Q):
            if mode == 'majorite':
                cnt = {}
                for v in c:
                    cnt[a[v][t]] = cnt.get(a[v][t], 0) + 1
                best = max(cnt.values())
                dd.append(rng.choice([g for g in cnt if cnt[g] == best]))
            else:
                dd.append(rng.randrange(r))
        d.append(tuple(dd))
    return a, d


def instance_depuis_horaires(nom, clauses, n, r, Q, R, graine, mode='majorite'):
    rng = random.Random(graine)
    a, d = horaires_aleatoires(clauses, n, r, Q, rng, mode)
    X = [Fr(t) for t in range(1, Q + 1)]
    groupes = {}
    alpha = {}
    for t in X:
        G = [[v for v in range(n) if a[v][int(t) - 1] == g] for g in range(r)]
        groupes[t] = G
        alpha[t] = [d[e][int(t) - 1] for e in range(len(clauses))]
    return dict(nom=nom, clauses=clauses, n=n, r=r, Q=Q, R=R, a=a, d=d, X=X, groupes=groupes, alpha=alpha,
                occ=occurrences(clauses))


# ------------------------------------------------------------------ familles et minorant
def signatures(inst, max_fam=300000):
    n = inst['n']
    occ = inst['occ']
    occ_de = {v: [o for o, (e, w) in enumerate(occ) if w == v] for v in range(n)}
    gdict = {t: groupe_de(inst['groupes'][t], n) for t in inst['X']}
    sigs = set()
    choix = [[None] + occ_de[v] for v in range(n)]
    total = 1
    for c in choix:
        total *= len(c)
    if total <= max_fam:
        it = product(*choix)
        exhaustif = True
    else:
        rng = random.Random(1)
        it = (tuple(rng.choice(c) for c in choix) for _ in range(max_fam))
        exhaustif = False
    for sel in it:
        F = [o for o in sel if o is not None]
        if not F:
            continue
        parts = []
        for t in inst['X']:
            g = gdict[t]
            m = {}
            b = {}
            for o in F:
                e, v = occ[o]
                m[g[v]] = m.get(g[v], 0) + 1
                aa = inst['alpha'][t][e]
                b[aa] = b.get(aa, 0) + 1
            parts.append(tuple(sorted((h, m[h], b.get(h, 0)) for h in m)))
        sigs.add((len(F), tuple(parts)))
    # on ne garde que les signatures qui peuvent contraindre (chute possible > 0)
    return [s for s in sigs], exhaustif


def config_ok(sigs, inst, dconf):
    R = inst['R']
    for k, parts in sigs:
        tot = 0
        for ti, p in enumerate(parts):
            dt = dconf[ti]
            for (h, m, b) in p:
                x = m - dt[h] - b
                if x > 0:
                    tot += x
        if tot > k * R:
            return False
    return True


def compositions(total, caps):
    if not caps:
        if total == 0:
            yield ()
        return
    for x in range(min(total, caps[0]) + 1):
        for rest in compositions(total - x, caps[1:]):
            yield (x,) + rest


def minorant_max(inst, sigs):
    caps = [[len(S) for S in inst['groupes'][t]] for t in inst['X']]
    for rho in range(0, inst['n'] + 1):
        par_point = [list(compositions(min(rho, sum(c)), c)) for c in caps]
        for dconf in product(*par_point):
            if config_ok(sigs, inst, dconf):
                return rho, dconf
    return None, None


def minorant_somme(inst, sigs, limite=200000):
    caps = [len(S) for t in inst['X'] for S in inst['groupes'][t]]
    shape = [len(inst['groupes'][t]) for t in inst['X']]
    for B in range(0, sum(caps) + 1):
        nb = 0
        for flat in compositions(B, caps):
            nb += 1
            if nb > limite:
                return None, None
            dconf = []
            i = 0
            for s in shape:
                dconf.append(flat[i:i + s])
                i += s
            if config_ok(sigs, inst, dconf):
                return B, dconf
    return None, None


# ------------------------------------------------------------------ critère linéaire L17
_cache_orth = {}


def orth(basis, s):
    key = (tuple(tuple(v) for v in basis), s)
    if key not in _cache_orth:
        if not basis:
            _cache_orth[key] = [[Fr(int(i == j)) for i in range(s)] for j in range(s)]
        elif len(basis) == s:
            _cache_orth[key] = []
        else:
            _cache_orth[key] = nullspace(basis, s)
    return _cache_orth[key]


def systeme_occurrence(inst, espaces, o):
    n, R = inst['n'], inst['R']
    e, v = inst['occ'][o]
    A = []
    b = []
    for t in inst['X']:
        for h, S in enumerate(inst['groupes'][t]):
            if h == inst['alpha'][t][e] or not S:
                continue
            for nu in orth(espaces[t][h], len(S)):
                row = [Fr(0)] * (n * R)
                for j in range(1, R + 1):
                    tj = t ** j
                    for ix, x in enumerate(S):
                        if nu[ix]:
                            row[(j - 1) * n + x] += nu[ix] * tj
                rhs = -nu[S.index(v)] if v in S else Fr(0)
                A.append(row)
                b.append(rhs)
    return A, b


def faisable(inst, espaces, o):
    A, b = systeme_occurrence(inst, espaces, o)
    return solve(A, b, inst['n'] * inst['R'])


def certificat_dual(inst, espaces, o):
    """L17, sens « infaisable » : cherche (λ_t), λ_t ⊥ W_t(o), Σ_t t^j λ_t = 0 (j = 1..R), (Σ λ_t)_v ≠ 0."""
    n, R = inst['n'], inst['R']
    e, v = inst['occ'][o]
    # paramétrage : λ_t = Σ_{h, ν} c_{t,h,ν} ν (étendu par 0), ν base de 𝓡_{t,h}^⊥ (h ≠ α)
    gens = []
    for t in inst['X']:
        for h, S in enumerate(inst['groupes'][t]):
            if h == inst['alpha'][t][e] or not S:
                continue
            for nu in orth(espaces[t][h], len(S)):
                full = [Fr(0)] * n
                for ix, x in enumerate(S):
                    full[x] = nu[ix]
                gens.append((t, full))
    if not gens:
        return None
    # contraintes Σ c_g t_g^j full_g = 0 pour j = 1..R : matrice (R*n) x |gens|
    A = []
    for j in range(1, R + 1):
        for x in range(n):
            A.append([t ** j * full[x] for (t, full) in gens])
    ker = nullspace(A, len(gens))
    for c in ker:
        val = sum(ci * full[v] for ci, (t, full) in zip(c, gens))
        if val != 0:
            return c
    return None


def toutes_faisables(inst, espaces, liste=None):
    for o in (liste if liste is not None else range(len(inst['occ']))):
        if faisable(inst, espaces, o) is None:
            return False
    return True


# ------------------------------------------------------------------ recherche locale (majorant)
def pool(s, rng):
    vecs = []
    for tup in product([-1, 0, 1], repeat=s):
        nz = [x for x in tup if x]
        if nz and nz[0] == 1:
            vecs.append([Fr(x) for x in tup])
    return vecs


def sous_espace_aleatoire(cur, d, s, rng, P):
    if d == 0:
        return []
    for _ in range(20):
        if cur and rng.random() < 0.5:
            vecs = []
            for _ in range(d):
                coeffs = [Fr(rng.choice([-1, 0, 1, 2])) for _ in cur]
                vecs.append([sum(c * b[i] for c, b in zip(coeffs, cur)) for i in range(s)])
        else:
            vecs = [list(rng.choice(P)) for _ in range(d)]
        if rank(vecs) == d:
            return row_space_basis(vecs, s)
    return None


def recherche_locale(inst, essais=40, restarts=6, objectif='max', rng=None, budget=120.0):
    rng = rng or random.Random(7)
    t0 = time.time()
    best = None
    pools = {}
    for r_i in range(restarts):
        esp = {t: [[[Fr(int(i == j)) for i in range(len(S))] for j in range(len(S))] for S in inst['groupes'][t]]
               for t in inst['X']}
        progres = True
        while progres and time.time() - t0 < budget:
            progres = False
            cands = []
            for ti, t in enumerate(inst['X']):
                rt = sum(len(b) for b in esp[t])
                for h, S in enumerate(inst['groupes'][t]):
                    if len(esp[t][h]) > 0:
                        cands.append((rt, rng.random(), t, h))
            if objectif == 'max':
                cands.sort(reverse=True)
            else:
                rng.shuffle(cands)
            for (_, _, t, h) in cands:
                S = inst['groupes'][t][h]
                s = len(S)
                if s not in pools:
                    pools[s] = pool(s, rng)
                cur = esp[t][h]
                dnew = len(cur) - 1
                concernees = [o for o, (e, v) in enumerate(inst['occ']) if inst['alpha'][t][e] != h]
                for _ in range(essais):
                    sub = sous_espace_aleatoire(cur, dnew, s, rng, pools[s])
                    if sub is None:
                        continue
                    esp[t][h] = sub
                    if toutes_faisables(inst, esp, concernees):
                        progres = True
                        break
                    esp[t][h] = cur
                if progres:
                    break
        rmax = max(sum(len(b) for b in esp[t]) for t in inst['X'])
        rsum = sum(sum(len(b) for b in esp[t]) for t in inst['X'])
        key = (rmax, rsum) if objectif == 'max' else (rsum, rmax)
        if best is None or key < best[0]:
            best = (key, {t: [list(b) for b in esp[t]] for t in inst['X']})
        if time.time() - t0 > budget:
            break
    return best[1]


def schema_explicite(inst, esp):
    """Reconstruit les formes (L17) et vérifie tout le schéma en fractions."""
    n, R = inst['n'], inst['R']
    formes = []
    for o, (e, v) in enumerate(inst['occ']):
        sol = faisable(inst, esp, o)
        assert sol is not None
        P = []
        for x in range(n):
            p = [Fr(int(x == v))] + [sol[(j - 1) * n + x] for j in range(1, R + 1)]
            P.append(pnorm(p))
        formes.append(P)
    sch = dict(n=n, occ=inst['occ'], X=inst['X'], groupes=inst['groupes'], alpha=inst['alpha'],
               espaces=esp, formes=formes)
    viol = verifie_condition3(sch)
    p0 = verifie_P0(sch, R)
    return sch, len(viol), p0


# ------------------------------------------------------------------ contrôle L1, L3', L4 sur un schéma
def controle_familles(sch, R, max_fam=4000, rng=None):
    rng = rng or random.Random(3)
    n = sch['n']
    occ = sch['occ']
    occ_de = {v: [o for o, (e, w) in enumerate(occ) if w == v] for v in range(n)}
    choix = [[None] + occ_de[v] for v in range(n)]
    total = 1
    for c in choix:
        total *= len(c)
    if total <= max_fam:
        fams = [tuple(x for x in sel if x is not None) for sel in product(*choix)]
    else:
        fams = [tuple(x for x in (rng.choice(c) for c in choix) if x is not None) for _ in range(max_fam)]
    fams = [F for F in set(fams) if F]
    e_L3 = 0
    e_L4 = 0
    e_L1 = 0
    tendus = 0
    for F in fams:
        k = len(F)
        tot = 0
        tot_ch = 0
        dN = None
        for t in sch['X']:
            rk = rang_famille_en(sch, list(F), t)
            ch = chute_L3prime(sch, list(F), t)
            if ch > k - rk:
                e_L3 += 1
            tot += k - rk
            tot_ch += ch
            if k - rk > 0 and k <= 4:
                if dN is None:
                    dN = pmat_det(matrice_famille(sch, list(F)))
                if ord_at(dN, t) < k - rk:
                    e_L1 += 1
        if tot > k * R:
            e_L4 += 1
        if tot_ch == k * R and tot_ch > 0:
            tendus += 1
    return len(fams), e_L1, e_L3, e_L4, tendus


# ------------------------------------------------------------------ le schéma par horaires sur les mêmes groupes
def compare_horaires(inst):
    res = {}
    Rs = inst['R'] + 1
    for choix in ('zero', 'identite', 'cliques'):
        sch, info = horaires.construit(inst['clauses'], inst['n'], inst['r'], inst['Q'], Rs, inst['a'], inst['d'], choix)
        viol = verifie_condition3(sch)
        p0 = verifie_P0(sch, Rs - 1)
        rC = [sum(len(b) for b in sch['espaces'][t]) for t in sch['X']]
        espmin = espaces_minimaux(sch)
        rmin = [sum(len(b) for b in espmin[t]) for t in sch['X']]
        res[choix] = dict(viol=len(viol), p0=p0, rC=rC, rmin=rmin, info=info, sch=sch, espmin=espmin)
    return res


# ------------------------------------------------------------------ programme principal
INSTANCES = [
    ('I1 K4, r=2, Q=3, R=1', K4, 4, 2, 3, 1, 11, 'majorite'),
    ('I2 K4, r=2, Q=4, R=2, clauses au hasard', K4, 4, 2, 4, 2, 21, 'hasard'),
    ('I3 chaîne n=5, r=2, Q=3, R=1', CHAINE, 5, 2, 3, 1, 12, 'majorite'),
    ('I4 clauses disjointes n=6, r=2, Q=3, R=1', DISJ, 6, 2, 3, 1, 13, 'majorite'),
    ('I5 Fano, r=2, Q=3, R=1', FANO, 7, 2, 3, 1, 14, 'majorite'),
    ('I6 Fano, r=2, Q=4, R=2, clauses au hasard', FANO, 7, 2, 4, 2, 24, 'hasard'),
    ('I7 Fano, r=3, Q=2, R=1', FANO, 7, 3, 2, 1, 15, 'majorite'),
    ('I8 Fano, r=2, Q=4, R=1', FANO, 7, 2, 4, 1, 16, 'majorite'),
    ('I9 Fano, r=2, Q=4, R=2', FANO, 7, 2, 4, 2, 16, 'majorite'),
    ('I10 Petersen n=10, r=2, Q=3, R=1', PETERSEN, 10, 2, 3, 1, 17, 'majorite'),
    ('I11 Fano, r=2, Q=3, R=1, clauses au hasard', FANO, 7, 2, 3, 1, 31, 'hasard'),
    ('I12 K4, r=2, Q=4, R=1, clauses au hasard', K4, 4, 2, 4, 1, 32, 'hasard'),
]


def main(selection=None):
    lignes = []
    for (nom, cl, n, r, Q, R, gr, mode) in INSTANCES:
        if selection and not any(nom.startswith(s + ' ') for s in selection):
            continue
        t0 = time.time()
        inst = instance_depuis_horaires(nom, cl, n, r, Q, R, gr, mode)
        log(f"== {nom}")
        log(f"   horaires des variables a_v = {[''.join(map(str, x)) for x in inst['a']]} ; des clauses d_e = {[''.join(map(str, x)) for x in inst['d']]}")
        for t in inst['X']:
            log(f"   t = {t} : groupes {inst['groupes'][t]}, clauses → groupes {inst['alpha'][t]}")
        sigs, exh = signatures(inst)
        lbm, confm = minorant_max(inst, sigs)
        lbs, confs = minorant_somme(inst, sigs)
        log(f"   familles {'toutes' if exh else 'échantillon'} : {len(sigs)} signatures ; minorant (L3' + L4) : max_t ρ_t ≥ {lbm} (configuration {confm}), Σ_t ρ_t ≥ {lbs}")
        # majorants
        rng = random.Random(gr)
        esp_m = recherche_locale(inst, objectif='max', rng=rng)
        sch_m, nv_m, p0_m = schema_explicite(inst, esp_m)
        rho_m = [sum(dims(sch_m, t)) for t in inst['X']]
        esp_s = recherche_locale(inst, objectif='sum', rng=rng)
        sch_s, nv_s, p0_s = schema_explicite(inst, esp_s)
        rho_s = [sum(dims(sch_s, t)) for t in inst['X']]
        if max(rho_m) > lbm:
            esp_b = recherche_locale(inst, essais=100, restarts=30, objectif='max', rng=random.Random(gr + 1), budget=400.0)
            sch_b, nv_b, p0_b = schema_explicite(inst, esp_b)
            rho_b = [sum(dims(sch_b, t)) for t in inst['X']]
            log(f"   seconde recherche (30 départs) : ρ_t = {rho_b}, violations de (3) = {nv_b}, P(0)/degré : {p0_b}")
            if (max(rho_b), sum(rho_b)) < (max(rho_m), sum(rho_m)):
                esp_m, sch_m, nv_m, p0_m, rho_m = esp_b, sch_b, nv_b, p0_b, rho_b
        ubm = min(max(rho_m), max(rho_s))
        ubs = min(sum(rho_m), sum(rho_s))
        log(f"   majorant (espaces explicites, formes par L17, schéma vérifié : violations de (3) = {nv_m}+{nv_s}, P(0)=e_v et deg ≤ R : {p0_m and p0_s}) : "
            f"ρ_t = {rho_m} (max {max(rho_m)}), meilleure somme {rho_s} (Σ {sum(rho_s)})")
        # espaces minimaux pour les formes trouvées (peuvent être plus petits)
        emin = espaces_minimaux(sch_m)
        log(f"   espaces trouvés (max) : " + " ; ".join(f"t={t}: " + ", ".join(f"g{h}:dim {len(b)}" for h, b in enumerate(esp_m[t])) for t in inst['X']))
        # certificat dual sur une réduction impossible : on retire une dimension au point le plus chargé
        # contrôle L1/L3'/L4 sur le schéma trouvé
        nf, e1, e3, e4, tendus = controle_familles(sch_m, R)
        log(f"   contrôle des familles sur le schéma trouvé : {nf} familles, échecs L1 = {e1}, L3' = {e3}, L4 = {e4}, familles où L4 (forme L3') est une égalité : {tendus}")
        # horaires
        comp = compare_horaires(inst)
        for choix, rr in comp.items():
            info = rr['info']
            log(f"   horaires (R_s = {R + 1}, M0 = {choix}) : (3) violations = {rr['viol']}, P(0)/degré ≤ R : {rr['p0']}, h = {info['h']}, c = {info['c']}, r·h·c = {info['rhc']}, "
                f"ρ_t^C = {rr['rC']} (max {max(rr['rC'])}), ρ_t^min = {rr['rmin']} (max {max(rr['rmin'])}, Σ {sum(rr['rmin'])})")
        best_h = min(max(rr['rmin']) for rr in comp.values())
        best_hC = min(max(rr['rC']) for rr in comp.values())
        best_hs = min(sum(rr['rmin']) for rr in comp.values())
        q, okH = horaires.recuperation_hermite(len(inst['occ']), R, Q)
        log(f"   récupération de Hermite aux points 1..{Q}, ordre q = {q} : Λ exacte jusqu'au degré M·R = {len(inst['occ']) * R} : {okH}")
        verdict = 'égal' if lbm == ubm else f'encadré [{lbm}, {ubm}]'
        log(f"   ρ*_max : {verdict} ; horaires (meilleur M0) : max ρ^min = {best_h}, max ρ^C = {best_hC} ; ρ*_sum ∈ [{lbs}, {ubs}], horaires Σ ρ^min = {best_hs}")
        log(f"   durée {time.time() - t0:.1f} s")
        lignes.append((nom, lbm, ubm, lbs, ubs, best_h, best_hC, best_hs))
    log()
    log("Tableau : instance | ρ*_max min. | ρ*_max maj. | ρ*_Σ min. | ρ*_Σ maj. | horaires max ρ^min | horaires max ρ^C | horaires Σ ρ^min")
    for l in lignes:
        log(" | ".join(str(x) for x in l))
    return lignes


if __name__ == '__main__':
    sel = sys.argv[1:] or None
    main(sel)
    nomf = 'sortie_petits_cas.txt' if not sel else 'sortie_petits_cas_' + '_'.join(sel) + '.txt'
    open(nomf, 'w').write('\n'.join(out) + '\n')
