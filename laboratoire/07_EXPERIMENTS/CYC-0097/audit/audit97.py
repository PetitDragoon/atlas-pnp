# Commande : cd laboratoire/07_EXPERIMENTS/CYC-0097/audit && python3 -I -B audit97.py > sortie_audit97.txt
# Auditeur CYC-0097, 15 décembre 2026. Rejeu indépendant (sections i à vi de l'audit).
import sys, random, time
from fractions import Fraction as Fr
from itertools import product, combinations
sys.path.insert(0, '.')
from sa_audit import *

t0 = time.time()
F_ = Fr
TEMOINS = [B(), C3(), B2(), Lam(), Pi3(), PZ(3)]

print('== (i) Axiomes, nu, beta, max|D| (n = 1, 2, exhaustif) ==')
for S in TEMOINS:
    assert not S.axiomes(), (S.nom, S.axiomes()[:3])
    nu, _ = plus_grand(S, admissible); beta, _ = plus_grand(S, irredondante)
    mx = []
    for n in (1, 2):
        m = 0; npts = 0
        for z in points(S, n):
            D, u, H = Dset(S, n, z); npts += 1
            m = max(m, len(D))
            # irrédondance sur tous les b != a (lemme 1.1)
            for a in D:
                assert not S.le(u[a], S.somme([u[b] for b in indices(n) if b != a]))
        mx.append((m, npts))
    print('%-7s |S|=%d  nu=%d  beta=%d  max|D| n=1: %d (%d pts)  n=2: %d (%d pts)' %
          (S.nom, len(S.el), nu, beta, mx[0][0], mx[0][1], mx[1][0], mx[1][1]))

print('\n== (ii) P(Z4) : nu, familles admissibles, max|D| n = 1, 2 (n = 3 en C : pz4.c) ==')
P4 = PZ(4)
assert not P4.axiomes()
def nom(x): return '{' + ','.join(str(i) for i in range(4) if x >> i & 1) + '}'
nu4, _ = plus_grand(P4, admissible)
tri = familles(P4, admissible, 3)
print('nu =', nu4, '; triplets admissibles :', [[nom(x) for x in f] for f in tri],
      '; quadruplets admissibles :', len(familles(P4, admissible, 4)),
      '; triplets examinés :', len(list(combinations(P4.el, 3))))
print('beta =', plus_grand(P4, irredondante)[0])
for n in (1, 2):
    h = {}
    for z in points(P4, n):
        k = len(Dset(P4, n, z)[0]); h[k] = h.get(k, 0) + 1
    print('n=%d histogramme |D| :' % n, dict(sorted(h.items())))

print('\n== (iii) Jeux exacts, Z = S^{2n}, decision et restitution, q = 1, 2, 3 ==')
V2_DEC = {('B',1):(F_(1,3),0,0),('C3',1):(F_(1,3),0,0),('Lambda',1):(F_(1,3),0,0),
          ('B2',1):(0,0,0),('Pi3',1):(0,0,0),('P(Z3)',1):(0,0,0),
          ('B',2):(F_(3,7),F_(1,3),F_(1,5)),('C3',2):(F_(3,7),F_(1,3),F_(1,5)),('Lambda',2):(F_(3,7),F_(1,3),F_(1,5)),
          ('B2',2):(F_(1,3),0,0),('Pi3',2):(F_(1,3),0,0),('P(Z3)',2):(F_(1,3),0,0)}
V2_RES = {('B',1):(F_(1,3),0,0),('C3',1):(F_(1,3),0,0),('Lambda',1):(F_(1,3),0,0),
          ('B2',1):(0,0,0),('Pi3',1):(F_(1,3),0,0),('P(Z3)',1):(0,0,0),
          ('B',2):(F_(3,5),F_(2,5),F_(1,5)),('C3',2):(F_(3,5),F_(2,5),F_(1,5)),('Lambda',2):(F_(3,5),F_(2,5),F_(1,5)),
          ('B2',2):(F_(2,5),0,0),('Pi3',2):(F_(3,5),F_(1,5),0),('P(Z3)',2):(F_(2,5),0,0)}
ecarts = 0
cases = []
for S in TEMOINS:
    for n in (1, 2):
        N = 2 ** n
        parts = {}; Ds = set()
        for z in points(S, n):
            P, D = partition_point(S, n, z)
            cl = {}
            for e, v in P.items(): cl.setdefault(v, set()).add(e)
            key = frozenset(frozenset(c) for c in cl.values())
            parts[key] = P; Ds.add(D)
        partitions = list(parts.values())
        V = indices(n)
        dec, res, form = [], [], []
        for q in (1, 2, 3):
            ed, _ = erreur_jeu(partitions, N, q, 'dec')
            er, ops = erreur_jeu(partitions, N, q, 'res')
            # kappa_q et C_q depuis les D(z)
            Uq = {frozenset()}
            for _ in range(q): Uq = Uq | {u | D for u in Uq for D in Ds}
            kap = valeur_couverture(Uq, V); Cq = max(len(u) for u in Uq)
            Mq = max(len(s) - 1 for s in ops if 0 in s); Mpq = max(len(s - {0}) for s in ops)
            Lq = F_(N - Mq, N + 1) if Mpq == Mq + 1 else F_(N - Mq, N)
            ok = (ed == (1 - kap) / (2 - kap) and kap == F_(Cq, N) and er == Lq)
            dec.append(ed); res.append(er); form.append((Cq, str(kap), Mq, Mpq, ok))
            cases.append((S.nom, n, q, ed, er))
        e1 = tuple(dec) != tuple(F_(x) for x in V2_DEC[(S.nom, n)])
        e2 = tuple(res) != tuple(F_(x) for x in V2_RES[(S.nom, n)])
        ecarts += e1 + e2
        print('%-7s n=%d  decision %s  restitution %s  (C_q, kappa_q, M_q, M\'_q, formules) %s  ecart v2 : %s' %
              (S.nom, n, [str(x) for x in dec], [str(x) for x in res], form, 'OUI' if (e1 or e2) else 'non'))
print('cases en ecart avec le tableau de la v2 :', ecarts)
random.seed(97)
tir = random.sample(cases, 6)
print('tirage (graine 97), trois decisions et trois restitutions :')
for k, (s, n, q, ed, er) in enumerate(tir):
    print('  ', s, 'n=%d q=%d' % (n, q), ('decision = ' + str(ed)) if k < 3 else ('restitution = ' + str(er)))

print('\n== (iv) Fano contre triples, B^3, n = 3 ==')
S3 = Bk(3); n = 3; V = indices(3)
def idx(a): return 4 * a[0] + 2 * a[1] + a[2]
def realise(E):
    # composante k : point cohérent du k-ième élément de E ; autres composantes nulles
    z = []
    for i in range(n):
        r0 = r1 = 0
        for k, e in enumerate(E):
            bit = (e >> (2 - i)) & 1
            if bit: r1 |= 1 << k
            else: r0 |= 1 << k
        z.append((r0, r1))
    return tuple(z)
toutes = [E for m in range(4) for E in combinations(range(8), m)]
okr = all(frozenset(idx(a) for a in Dset(S3, n, realise(E))[0]) == frozenset(E) for E in toutes)
print('toute partie de taille <= 3 realisee comme D(z) :', okr, '(%d parties)' % len(toutes))
fano = [(1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6)]
assert all(a ^ b == c for a, b, c in fano)
triples = list(combinations(range(1, 8), 3))
for nomf, fam in (('Fano', fano), ('triples', triples)):
    Zs = [realise(E) for E in fam] + [realise((0,))]
    partitions = []
    Ds = set()
    for z in Zs:
        P, D = partition_point(S3, n, z)
        partitions.append(P); Ds.add(frozenset(idx(a) for a in D))
    out = []
    for q in (1, 2, 3):
        Uq = {frozenset()}
        for _ in range(q): Uq = Uq | {u | D for u in Uq for D in Ds}
        kap = valeur_couverture(Uq, range(8))
        ed, _ = erreur_jeu(partitions, 8, q, 'dec')
        out.append('q=%d kappa=%s C=%d jeu=%s formule=%s' % (q, kap, max(map(len, Uq)), ed, (1 - kap) / (2 - kap)))
    print(nomf, ' | '.join(out))

print('\n== (iii bis) P(Z4), Z = S^{2n} : decision et restitution (non calculees dans la v2) ==')
for n in (1, 2):
    N = 2 ** n; parts = {}; Ds = set()
    for z in points(P4, n):
        P, D = partition_point(P4, n, z)
        cl = {}
        for e, v in P.items(): cl.setdefault(v, set()).add(e)
        parts[frozenset(frozenset(c) for c in cl.values())] = P; Ds.add(D)
    pl = list(parts.values())
    print('P(Z4) n=%d decision %s restitution %s' % (n,
          [str(erreur_jeu(pl, N, q, 'dec')[0]) for q in (1, 2, 3)],
          [str(erreur_jeu(pl, N, q, 'res')[0]) for q in (1, 2, 3)]))

# ---------- 3-SAT ----------
def occurrences(F): return [(ci, v, s) for ci, C in enumerate(F) for (v, s) in C]
def AB(F):
    occ = occurrences(F); r = len(occ)
    A, Bs = [], []
    for a in product((0, 1), repeat=r):
        val = {}
        coh = True
        for i, (ci, v, s) in enumerate(occ):
            if v in val and val[v] != a[i]: coh = False
            val.setdefault(v, a[i])
        if coh: A.append(a)
        if all(any(a[i] == (1 if s else 0) for i, (ci, v, s) in enumerate(occ) if ci == k) for k in range(len(F))):
            Bs.append(a)
    return A, Bs, r
def satisfaisable(F):
    vs = sorted({v for C in F for (v, s) in C})
    return any(all(any(al[vs.index(v)] == (1 if s else 0) for (v, s) in C) for C in F)
               for al in product((0, 1), repeat=len(vs)))
def objets(S, F, z):
    A, Bs, r = AB(F)
    u = uvals(S, r, z); H = Hval(S, r, u)
    P = S.somme([u[a] for a in A]); Q = S.somme([u[b] for b in Bs])
    return S.add(H, S.mul(P, Q)), H, u, set(A) & set(Bs), A, Bs, r

def extraction_boite_noire(S, F, z):
    """6.5 : r évaluations de G_F aux points z^(p) ; rend p."""
    A, Bs, r = AB(F)
    def eteint(p):
        return tuple((z[i] if i >= len(p) else
                      ((z[i][0], S.zero) if p[i] == 0 else (S.zero, z[i][1]))) for i in range(r))
    p = ()
    evals = 0
    for i in range(r):
        G, H = objets(S, F, eteint(p + (0,)))[:2]; evals += 1
        p = p + ((0,) if G != H else (1,))
    return p, evals

def extraction_circuits(S, F, z):
    """6.4 : un test par variable ayant une occurrence ; Φ_x^c = ⊗_{i∈O_x} Z_{i,c}."""
    occ = occurrences(F); r = len(occ)
    G, H, u, sol, A, Bs, _ = objets(S, F, z)
    Q = S.somme([u[b] for b in Bs])
    vs = sorted({v for (_, v, _) in occ})
    O = {x: [i for i, (_, v, _) in enumerate(occ) if v == x] for x in vs}
    Phi = {(x, c): S.prod([z[i][c] for i in O[x]]) for x in vs for c in (0, 1)}
    Pi = S.one; choix = {}; tests = 0
    for k, x in enumerate(vs):
        Sig = S.prod([S.add(Phi[(y, 0)], Phi[(y, 1)]) for y in vs[k + 1:]])
        T = S.prod([Pi, Phi[(x, 1)], Sig, Q]); tests += 1
        c = 1 if S.add(H, T) != H else 0
        choix[x] = c; Pi = S.mul(Pi, Phi[(x, c)])
    return choix, tests, len(vs)

print('\n== (v) 3-SAT : cinq cas degeneres, tous les points de B et C3, et Pi3 pour r <= 2 ==')
CAS = [('formule vide', []),
       ('clause vide et (x1)', [[(1, True)], []]),
       ('tautologie (x1 v -x1)', [[(1, True), (1, False)]]),
       ('variable repetee (x1 v x1 v -x2)', [[(1, True), (1, True), (2, False)]]),
       ('clauses repetees (x1 v x2)(x1 v x2)(-x1)', [[(1, True), (2, True)], [(1, True), (2, True)], [(1, False)]])]
for nomF, F in CAS:
    sat = satisfaisable(F)
    lignes = []
    for S in (B(), C3(), Pi3()):
        A, Bs, r = AB(F)
        if S.nom == 'Pi3' and r > 2: continue
        dist = 0; fhat_ok = True; ext_ok = True; ext_bn_ok = True; tests = set(); nev = set()
        for z in points(S, r):
            G, H, u, sol, _, _, _ = objets(S, F, z)
            fh = S.add(H, S.somme([S.mul(u[a], u[a]) for a in sol]))
            fhat_ok &= (fh == G)
            if G != H:
                dist += 1
                choix, t, v = extraction_circuits(S, F, z); tests.add((t, v))
                occ = occurrences(F)
                a = tuple(choix[vv] for (_, vv, _) in occ)
                ext_ok &= (a in sol)
                p, ne = extraction_boite_noire(S, F, z); nev.add(ne)
                ext_bn_ok &= (p in sol)
        lignes.append('%s: G_F=fchap %s, points distinguants %d, extraction circuits %s (tests,v)=%s, boite noire %s evals=%s'
                      % (S.nom, fhat_ok, dist, ext_ok, sorted(tests), ext_bn_ok, sorted(nev)))
    print('%s | satisfaisable=%s | |A&B|=%d | ' % (nomF, sat, len(set(AB(F)[0]) & set(AB(F)[1]))) + ' ; '.join(lignes))

print('\n== (vi) Temoins des objections ==')
# O5
F = [[(0, True)]]
A, Bs, r = AB(F)
nb_aff = sum(1 for x0, x1 in product((0, 1), repeat=2) if x0 == 1)
print('O5 : F = (x0), variables declarees {x0, x1} : affectations satisfaisantes =', nb_aff,
      '; |A_F & B_F| =', len(set(A) & set(Bs)))
# O3
Sb = B()
for n, Zs, q, attendu in ((1, [((0, 1),)], 1, '1/2'), (2, [((0, 1), (0, 1))], 2, '3/4')):
    pl = [partition_point(Sb, n, z)[0] for z in Zs]
    er, ops = erreur_jeu(pl, 2 ** n, q, 'res'); ed, _ = erreur_jeu(pl, 2 ** n, q, 'dec')
    N = 2 ** n
    Mq = max(len(s) - 1 for s in ops if 0 in s); Mpq = max(len(s - {0}) for s in ops)
    Lq = F_(N - Mq, N + 1) if Mpq == Mq + 1 else F_(N - Mq, N)
    print('O3 : B, n=%d, Z=%s, q=%d : restitution exacte %s (attendu %s), L_q = %s (M=%d, M\'=%d), decision %s'
          % (n, Zs, q, er, attendu, Lq, Mq, Mpq, ed))
# O1 : semi-anneau idempotent commutatif où 0 n'est pas absorbant
def T3():
    # 0 < 1 < t (codé 2) ; ⊕ = max ; 1 neutre ; 0⊗0 = 0, 0⊗t = t, t⊗x = t
    def mul(x, y):
        if x == 1: return y
        if y == 1: return x
        if 2 in (x, y): return 2
        return 0
    return SA('T3', [0, 1, 2], max, mul, 0, 1)
T = T3()
print('O1 : T3 axiomes sans absorption :', T.axiomes(absorb=False) == [], '; absorbant ?', T.axiomes() == [],
      '; 2 (x) 0 =', T.mul(2, 0))
def enum_non_absorbants(taille):
    """semi-anneaux commutatifs, + idempotent de neutre 0, 1 neutre, 0 ≠ 1, 0 NON absorbant."""
    E = list(range(taille)); out = []
    # additions : demi-treillis de plus petit élément 0, donnés par un ordre ; on énumère les tables commutatives idempotentes
    paires = [(x, y) for x in E for y in E if x < y]
    adds = []
    for vals in product(E, repeat=len([p for p in paires if p[0] != 0])):
        A = {}
        for x in E: A[(x, x)] = x; A[(0, x)] = A[(x, 0)] = x
        it = iter(vals)
        for (x, y) in paires:
            if x == 0: continue
            v = next(it); A[(x, y)] = A[(y, x)] = v
        if all(A[(A[(x, y)], w)] == A[(x, A[(y, w)])] for x in E for y in E for w in E): adds.append(A)
    for A in adds:
        for one in E[1:]:
            libres = [(x, y) for x in E for y in E if x <= y and one not in (x, y)]
            for vals in product(E, repeat=len(libres)):
                M = {}
                for x in E: M[(x, one)] = M[(one, x)] = x
                for (x, y), v in zip(libres, vals): M[(x, y)] = M[(y, x)] = v
                S = SA('t', E, lambda x, y: A[(x, y)], lambda x, y: M[(x, y)], 0, one)
                if S.axiomes(absorb=False) == [] and S.axiomes() != []:
                    out.append(S)
    return out
tous = enum_non_absorbants(3) + enum_non_absorbants(4)
print('O1 : tables non absorbantes trouvees (tailles 3 et 4, isomorphes compris) :', len(tous))
FO = [('(x1)(vide)', [[(1, True)], []]), ('(x1 v -x2)(vide)', [[(1, True), (2, False)], []]),
      ('(x1)(-x1)(vide)', [[(1, True)], [(1, False)], []])]
viol_id = 0; viol_circ = 0; temoin_circ = None
for S in tous + [T]:
    for nomF, F in FO:
        A, Bs, r = AB(F)
        assert Bs == []
        for z in points(S, r):
            G, H = objets(S, F, z)[:2]
            if G != H: viol_id += 1
            # circuit factorisé : Q_F = (⊗ des clauses non vides) ⊗ 0
            occ = occurrences(F)
            Qc = S.zero
            fac = []
            for k, C in enumerate(F):
                ids = [i for i, (ci, _, _) in enumerate(occ) if ci == k]
                motifs = [m for m in product((0, 1), repeat=len(ids))
                          if any(m[j] == (1 if occ[i][2] else 0) for j, i in enumerate(ids))]
                fac.append(S.somme([S.prod([z[i][m[j]] for j, i in enumerate(ids)]) for m in motifs]))
            Qc = S.prod(fac)
            u = uvals(S, r, z)
            Pc = S.somme([u[a] for a in A])
            Gc = S.add(H, S.mul(Pc, Qc))
            if Gc != H:
                viol_circ += 1
                if temoin_circ is None: temoin_circ = (S.A, S.M, S.one, nomF, z, Gc, H)
print('O1 : identite G_F = H (G_F par la definition) violee :', viol_id, 'fois ;',
      'circuit factorise de Q_F different de H :', viol_circ, 'fois')
if temoin_circ:
    A_, M_, one, nomF, z, Gc, H = temoin_circ
    print('     premier temoin circuit : un =', one, 'produit', {k: v for k, v in M_.items() if k[0] <= k[1]},
          'addition', {k: v for k, v in A_.items() if k[0] < k[1]}, nomF, 'z =', z, 'G_circ =', Gc, 'H =', H)
# monotonie n = 1 -> 2 et nu sans absorption
dec = 0
for S in tous:
    m1 = max(len(Dset(S, 1, z)[0]) for z in points(S, 1)); m2 = max(len(Dset(S, 2, z)[0]) for z in points(S, 2))
    nu, _ = plus_grand(S, admissible)
    if m2 < m1 or m2 < min(2, nu) or m2 > nu: dec += 1
print('O1 : tables ou max|D| decroit de n=1 a n=2, ou n=2 < min(2,nu), ou > nu :', dec)

print('\n== Exemple 4.7 (Pi3, n = 2) : adaptatif contre non adaptatif ==')
P3 = Pi3(); n = 2
zp = (('v', 0), (0, 1))
def sig(z, t): return tuple((z[i] if not t[i] else (z[i][1], z[i][0])) for i in range(n))
Zs = [sig(zp, t) for t in product((0, 1), repeat=2)]
Zs += [tuple(((P3.one, P3.zero) if w[i] == 0 else (P3.zero, P3.one)) for i in range(n)) for w in indices(n)]
pl = [partition_point(P3, n, z)[0] for z in Zs]
def non_adaptatif(pl, N, q, mode):
    ops = set()
    for seq in product(range(len(pl)), repeat=q):
        cl = {}
        for e in range(N + 1): cl.setdefault(tuple(pl[j][e] for j in seq), set()).add(e)
        acc = {frozenset()}
        for C in cl.values():
            C = frozenset(C)
            lv = ({frozenset({0}), C - {0}} if 0 in C else {C}) if mode == 'dec' else {frozenset({e}) for e in C}
            acc = maximaux(a | o for a in acc for o in lv)
        ops |= acc
    return 1 - valeur_couverture(maximaux(ops), range(N + 1))
for q in (1, 2, 3):
    print('q=%d restitution adaptative %s non adaptative %s ; decision %s' %
          (q, erreur_jeu(pl, 4, q, 'res')[0], non_adaptatif(pl, 4, q, 'res'), erreur_jeu(pl, 4, q, 'dec')[0]))

print('\n== Sans commutativite : matrices booleennes 2x2, circuit factorise de P_F contre sa somme ==')
def Mat2():
    # bit 2i+j = coefficient (i, j)
    def mul(x, y):
        r = 0
        for i in range(2):
            for j in range(2):
                if any((x >> (2 * i + k) & 1) and (y >> (2 * k + j) & 1) for k in range(2)): r |= 1 << (2 * i + j)
        return r
    return SA('Mat2', range(16), lambda x, y: x | y, mul, 0, 0b1001)
M2 = Mat2()
print('axiomes sans commutativite :', M2.axiomes(commut=False) == [], '; commutatif :', M2.axiomes() == [])
F = [[(1, True), (2, True)], [(1, False)]]   # occurrences : x1, x2, x1
A, Bs, r = AB(F)
random.seed(7); diffP = 0; diffG = 0; essais = 3000
for _ in range(essais):
    z = tuple((random.randrange(16), random.randrange(16)) for _ in range(r))
    u = uvals(M2, r, z)
    Psum = M2.somme([u[a] for a in A])
    Pfac = M2.mul(M2.add(M2.mul(z[0][1], z[2][1]), M2.mul(z[0][0], z[2][0])), M2.add(z[1][0], z[1][1]))
    diffP += (Psum != Pfac)
print('F = (x1 v x2)(-x1) : P_F factorise differe de la somme en', diffP, 'points sur', essais, 'tires')

print('\ntemps total %.1f s' % (time.time() - t0))
