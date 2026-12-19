"""Partie 7 et tableau des hypothèses : retrait de la commutativité de ⊗, de l'absorption par 0, de 0 ≠ 1."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semi import *
import t4_sat as T4

rng = random.Random(7)

def prefixes_vivants(S, z, n):
    """2.2 : descente dans l'arbre des préfixes, sans commutativité (facteurs dans l'ordre)."""
    D, h, G, u = D_of(S, z, n)
    Ssum = [S.A[z[2 * i]][z[2 * i + 1]] for i in range(n)]
    def U(p):
        r = S.o
        for i in range(n): r = S.M[r][z[2 * i + p[i]] if i < len(p) else Ssum[i]]
        return r
    def vivant(p):
        x = U(p); return S.A[h][S.M[x][x]] != h
    feuilles = []; tests = 1
    if vivant(()):
        front = [()]
        for k in range(n):
            nf = []
            for p in front:
                for c in (0, 1):
                    tests += 1
                    if vivant(p + (c,)): nf.append(p + (c,))
            front = nf
        feuilles = front
    return sorted(feuilles) == sorted(D), tests

def H_rec(S, z, n):
    if n == 0: return S.z
    S1 = S.A[z[0]][z[1]]; P = S.M[S1][S1]; h = S.M[z[0]][z[1]]
    for i in range(1, n):
        Si = S.A[z[2 * i]][z[2 * i + 1]]; Ti = S.M[Si][Si]; Fi = S.M[z[2 * i]][z[2 * i + 1]]
        h = S.A[S.M[h][Ti]][S.M[P][Fi]]; P = S.M[P][Ti]
    return h

def bilan(S, n_max=2, exhaust=True, label=''):
    nb = nu_beta(S); nu = nb['nu'][0]
    out = {'nu': nu, 'beta': nb['beta'][0]}
    maxd = 0; pref_ok = True; Hrec_ok = True; coh_ok = True; irr_ok = True; loc_ok = True
    for n in range(1, n_max + 1):
        pts = itertools.product(range(S.s), repeat=2 * n) if exhaust else ([rng.randrange(S.s) for _ in range(2 * n)] for _ in range(20000))
        for z in pts:
            z = list(z)
            D, h, G, u = D_of(S, z, n)
            maxd = max(maxd, len(D))
            ok, _ = prefixes_vivants(S, z, n); pref_ok &= ok
            Hrec_ok &= (H_rec(S, z, n) == h)
            for a in D:  # 1.1
                s = S.somme(u[b] for b in u if b != a)
                if S.le(u[a], s): irr_ok = False
            # 2.1 localisation pour une f aléatoire
            f = {a: rng.random() < 0.5 for a in u}
            v = S.A[h][S.somme(S.M[u[a]][u[a]] for a in u if f[a])]
            v2 = S.A[h][S.somme(S.M[u[a]][u[a]] for a in D if f[a])]
            loc_ok &= v == v2
        for w in indices(n):  # L0.6
            z = [S.o if w[i] == c else S.z for i in range(n) for c in (0, 1)]
            D = D_of(S, z, n)[0]
            coh_ok &= D == [w]
    out.update(maxD=maxd, borne_nu=maxd <= nu, prefixes=pref_ok, H_recurrence=Hrec_ok, coherents=coh_ok, irredondance=irr_ok, localisation=loc_ok)
    return out

print('== Sans commutativité : matrices booléennes 2x2 ==')
S = M2B()
print('axiomes (sans commutativité) :', 'OK' if not axiomes(S, commut=False) else axiomes(S, commut=False)[:2],
      '; commutatif ?', not axiomes(S) == [] and any(e[0] == 'mulcomm' for e in axiomes(S)))
print(bilan(S, 2, True))
# P_F factorisé contre somme brute, et identité / extraction en boîte noire avec P_F, Q_F définis par leurs sommes
O = T4.from_table(S)
fails_fact = 0; tot = 0; ident_ok = True; bn_ok = True
for t in range(60):
    nv = rng.randint(1, 2); m = rng.randint(1, 3)
    F = [[(rng.randrange(nv), rng.random() < 0.5) for _ in range(rng.choice([1, 2, 3]))] for _ in range(m)]
    r = len(T4.occurrences(F))
    if r > 6: continue
    sols = T4.satisfiable(F)
    for _ in range(5):
        z = [rng.randrange(16) for _ in range(2 * r)]
        P, _ = T4.P_circ(O, F, z); Q, _ = T4.Q_circ(O, F, z)
        Pb, Qb, Hb, A_, B_, us = T4.brut(O, F, z); tot += 1
        if (P, Q) != (Pb, Qb): fails_fact += 1
        g = O.add(Hb, O.mul(Pb, Qb))
        if g != Hb and not sols: ident_ok = False
        if g != Hb:
            # boîte noire avec les sommes brutes
            occ = T4.occurrences(F); zz = list(z); bits = []
            for i in range(r):
                y = list(zz); y[2 * i + 1] = S.z
                Pb2, Qb2, Hb2, *_ = T4.brut(O, F, y)
                if O.add(Hb2, O.mul(Pb2, Qb2)) != Hb2: bits.append(0); zz = y
                else: bits.append(1); zz[2 * i] = S.z
            ok = all(bits[i] == bits[j] for i in range(r) for j in range(r) if occ[i][0] == occ[j][0]) and \
                 all(any(bits[i] == (1 if occ[i][1] else 0) for i in range(r) if occ[i][2] == ci) for ci in range(len(F)))
            bn_ok &= ok
print('P_F/Q_F factorisés différents des sommes : %d sur %d points ; identité 6.2 (insat => G_F = H) : %s ; extraction 6.5 : %s' % (fails_fact, tot, ident_ok, bn_ok))

print('\n== Sans absorption par 0 : semi-anneaux commutatifs idempotents de taille 3 et 4 où 0 n est pas absorbant ==')
def sups(s):
    """additions : monoïdes commutatifs idempotents d'élément neutre 0."""
    res = []
    others = [(x, y) for x in range(1, s) for y in range(x + 1, s)]
    for vals in itertools.product(range(s), repeat=len(others)):
        A = [[0] * s for _ in range(s)]
        for x in range(s): A[x][x] = x; A[0][x] = x; A[x][0] = x
        for (x, y), v in zip(others, vals): A[x][y] = v; A[y][x] = v
        if all(A[A[x][y]][w] == A[x][A[y][w]] for x in range(s) for y in range(s) for w in range(s)): res.append(A)
    return res
trouves = []
for s in (3, 4):
    for A in sups(s):
        for one in range(1, s):
            free = [(x, y) for x in range(s) for y in range(x, s) if x != one and y != one]
            for vals in itertools.product(range(s), repeat=len(free)):
                M = [[None] * s for _ in range(s)]
                for x in range(s): M[one][x] = x; M[x][one] = x
                for (x, y), v in zip(free, vals): M[x][y] = v; M[y][x] = v
                if all(M[0][x] == 0 for x in range(s)): continue  # on veut 0 non absorbant
                S_ = from_tables('NA', A, M, 0, one)
                if not axiomes(S_, commut=True, absorb=False): trouves.append(S_)
print('nombre de tables trouvées (taille 3 et 4, avec doublons par isomorphisme) :', len(trouves))
res_coh = 0; res_sat = 0; res_nu = 0; exemple = None
for S_ in trouves:
    b = bilan(S_, 2, True)
    if not b['coherents']: res_coh += 1
    if not b['borne_nu']: res_nu += 1
    # 6.2 sens satisfaisable => G_F != H, pour F = (x0) : r = 1
    O = T4.from_table(S_)
    F = [[(0, True)]]
    diff = any(T4.GF(O, F, list(z))[0] != T4.GF(O, F, list(z))[1] for z in itertools.product(range(S_.s), repeat=2))
    if not diff: res_sat += 1
    if exemple is None and not b['coherents']: exemple = (S_, b)
print('tables où L0.6 (D(w) = {w} aux points cohérents) échoue :', res_coh, '/', len(trouves))
print('tables où |D| > nu :', res_nu, '; tables où F = (x0), satisfaisable, a G_F = H partout :', res_sat)
if exemple:
    S_, b = exemple
    print('exemple : |S| =', S_.s, 'un =', S_.o, 'A =', S_.A, 'M =', S_.M, b)
    for n in (1, 2):
        for w in indices(n):
            z = [S_.o if w[i] == c else S_.z for i in range(n) for c in (0, 1)]
            print('   n=%d point cohérent de %s : D = %s' % (n, w, D_of(S_, z, n)[0]))

print('\n== 0 = 1 (semi-anneau nul) ==')
S0 = from_tables('nul', [[0]], [[0]], 0, 0)
D, h, G, u = D_of(S0, [0, 0], 1)
print('n=1 : D =', D, '; G_F = H pour toute F : aucune évaluation ne distingue rien ; nu :', nu_beta(S0)['nu'][0])

print('\n== Sans absorption par 0 : extinction (L0.8), extraction 6.5, L0.9 ==')
def L08_viol(S_, n):
    for z in itertools.product(range(S_.s), repeat=2 * n):
        z = list(z); D = set(D_of(S_, z, n)[0])
        for R in itertools.chain.from_iterable(itertools.combinations([(i, c) for i in range(n) for c in (0, 1)], k) for k in (1, 2)):
            zr = list(z)
            for (i, c) in R: zr[2 * i + c] = S_.z
            Av = set(a for a in indices(n) if all((i, a[i]) not in R for i in range(n)))
            DR = set(D_of(S_, zr, n)[0])
            if not (D & Av <= DR <= Av): return (z, R, sorted(D), sorted(DR))
    return None
nv08 = 0; ex08 = None; nv65 = 0; ex65 = None
for S_ in trouves:
    v = L08_viol(S_, 2)
    if v: nv08 += 1; ex08 = ex08 or (S_, v)
    O = T4.from_table(S_)
    for F in ([[(0, True)], [(1, False)]], [[(0, True), (1, True)]], [[(0, False)]]):
        r = len(T4.occurrences(F)); occ = T4.occurrences(F); bad = False
        for z in itertools.product(range(S_.s), repeat=2 * r):
            z = list(z)
            Pb, Qb, Hb, *_ = T4.brut(O, F, z)
            if O.add(Hb, O.mul(Pb, Qb)) == Hb: continue
            zz = list(z); bits = []
            for i in range(r):
                y = list(zz); y[2 * i + 1] = S_.z
                P2, Q2, H2, *_ = T4.brut(O, F, y)
                if O.add(H2, O.mul(P2, Q2)) != H2: bits.append(0); zz = y
                else: bits.append(1); zz[2 * i] = S_.z
            ok = all(bits[i] == bits[j] for i in range(r) for j in range(r) if occ[i][0] == occ[j][0]) and \
                 all(any(bits[i] == (1 if occ[i][1] else 0) for i in range(r) if occ[i][2] == ci) for ci in range(len(F)))
            if not ok: bad = True; ex65 = ex65 or (S_, F, z, bits); break
        if bad: nv65 += 1; break
print('tables où L0.8 échoue (n = 2, une ou deux extinctions) :', nv08, '/', len(trouves))
if ex08:
    S_, (z, R, D, DR) = ex08
    print('   exemple : |S|=%d, un=%d, A=%s, M=%s ; z=%s, rails éteints %s : D(z)=%s, D(z^R)=%s' % (S_.s, S_.o, S_.A, S_.M, z, R, D, DR))
print('tables où l extraction en boîte noire 6.5 rend une non-solution :', nv65)
if ex65:
    S_, F, z, bits = ex65
    print('   exemple : |S|=%d, un=%d, A=%s, M=%s ; F=%s, z=%s, bits rendus %s' % (S_.s, S_.o, S_.A, S_.M, F, z, bits))

print('\n== Sans absorption par 0 : construction 1.6 (rails (1, 0)) et monotonie L0.9 ==')
v16 = 0; v09 = 0
for S_ in trouves:
    nu = nu_beta(S_)['nu'][0]
    m = {}
    for n in (1, 2):
        m[n] = max(len(D_of(S_, list(z), n)[0]) for z in itertools.product(range(S_.s), repeat=2 * n))
    if m[2] < min(2, nu): v16 += 1
    if m[2] < m[1]: v09 += 1
    # construction littérale de 1.6 : Z_{1,.} = (y1, y2), Z_{2,.} = (1, 0)
    for F in nu_beta(S_)['nu'][1] or []:
        if len(F) >= 2:
            y1, y2 = F[0], F[1]
            D = D_of(S_, [y1, y2, S_.o, S_.z], 2)[0]
            if len(D) < 2: v16 += 0; print('   construction 1.6 littérale en défaut : |D| =', len(D), 'table', S_.A, S_.M, 'un', S_.o, 'famille', F); break
            break
print('tables où max|D| (n=2) < min(2, nu) :', v16, '; tables où max|D| décroît de n=1 à n=2 :', v09)
