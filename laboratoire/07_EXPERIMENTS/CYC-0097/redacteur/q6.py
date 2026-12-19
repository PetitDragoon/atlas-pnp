"""Question 6 : circuits de P_F, Q_F (portes comptées), identité G_F = f^, extraction (v tests) et boîte noire (r évaluations)."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from sa import *
random.seed(6)

class Ctr:
    def __init__(s, S): s.S, s.g = S, 0
    def add(s, x, y): s.g += 1; return s.S.add(x, y)
    def mul(s, x, y): s.g += 1; return s.S.mul(x, y)
    def prod(s, xs):
        if not xs: return s.S.one
        r = xs[0]
        for x in xs[1:]: r = s.mul(r, x)
        return r
    def sum(s, xs):
        if not xs: return s.S.zero
        r = xs[0]
        for x in xs[1:]: r = s.add(r, x)
        return r

# F : liste de clauses, clause = liste de littéraux (var, signe) ; occurrences numérotées dans l'ordre
def occs(F):
    O = []; 
    for ci, C in enumerate(F):
        for (x, sgn) in C: O.append((ci, x, sgn))
    return O

def P_circ(c, F, z):
    O = occs(F); vars_ = sorted({x for (_, x, _) in O})
    facs = []
    for x in vars_:
        idx = [i for i, o in enumerate(O) if o[1] == x]
        facs.append(c.add(c.prod([z[i][1] for i in idx]), c.prod([z[i][0] for i in idx])))
    return c.prod(facs)

def Q_circ(c, F, z):
    O = occs(F); facs = []; pos = 0
    for C in F:
        k = len(C); idx = list(range(pos, pos + k)); pos += k
        if k == 0: facs.append(c.S.zero); continue
        T = [z[i][1 if O[i][2] else 0] for i in idx]; Fa = [z[i][0 if O[i][2] else 1] for i in idx]
        # Q^{(k)} = T_k ; Q^{(j)} = T_j R_{j+1} + F_j Q^{(j+1)} ; R_j = S_j R_{j+1}, R_k = S_k
        if k == 1: facs.append(T[0]); continue
        Ssum = [None] + [c.add(T[j], Fa[j]) for j in range(1, k)]
        R = [None] * (k + 1); R[k - 1] = Ssum[k - 1]
        for j in range(k - 2, 0, -1): R[j] = c.mul(Ssum[j], R[j + 1])
        Qv = T[k - 1]
        for j in range(k - 2, -1, -1): Qv = c.add(c.mul(T[j], R[j + 1]), c.mul(Fa[j], Qv))
        facs.append(Qv)
    return c.prod(facs)

def H_circ(c, z, n):
    if n == 0: return c.S.zero
    if n == 1: return c.mul(z[0][0], z[0][1])
    S1 = c.add(z[0][0], z[0][1]); P = c.mul(S1, S1); h = c.mul(z[0][0], z[0][1])
    for i in range(1, n):
        Si = c.add(z[i][0], z[i][1]); Ti = c.mul(Si, Si); Fi = c.mul(z[i][0], z[i][1])
        h = c.add(c.mul(h, Ti), c.mul(P, Fi))
        if i < n - 1: P = c.mul(P, Ti)
    return h

def sets(F):
    O = occs(F); r = len(O); A = []; Bset = []
    for a in product((0, 1), repeat=r):
        if all(a[i] == a[j] for i in range(r) for j in range(r) if O[i][1] == O[j][1]): A.append(a)
        pos = 0; okc = True
        for C in F:
            k = len(C)
            if not any(a[pos + t] == (1 if O[pos + t][2] else 0) for t in range(k)): okc = False
            pos += k
        if okc: Bset.append(a)
    return O, A, Bset

def sat_brute(F):
    vs = sorted({x for C in F for (x, _) in C}); res = []
    for val in product((0, 1), repeat=len(vs)):
        d = dict(zip(vs, val))
        if all(any(d[x] == (1 if s else 0) for (x, s) in C) for C in F): res.append(d)
    return res

def expected_gates(F):
    O = occs(F); r = len(O); v = len({o[1] for o in O}); m = len(F)
    gP = 2 * r - 1 if r >= 1 else 0
    g = {0: 0, 1: 0, 2: 4, 3: 9}
    gQ = sum(g[len(C)] for C in F) + max(m - 1, 0)
    gH = 0 if r == 0 else (1 if r == 1 else 7 * r - 5)
    return gP, gQ, gH

NEG = float('-inf')
Zm = SR('Zmax', [NEG, -3, -1, 0, 2, 5], max, lambda x, y: x + y, NEG, 0)
SRS = [B, C3, Lam, Pi3, PZ3, PZ4, Bk(3), Zm]
degen = {'vide': [], 'clause vide': [[]], 'clause vide + autre': [[], [(1, True)]], 'tautologie': [[(1, True), (1, False)]],
         'variable répétée': [[(1, True), (1, True), (2, False)]], 'clauses répétées': [[(1, True), (2, True)], [(1, True), (2, True)], [(1, False)]],
         'insat': [[(1, True)], [(1, False)]], 'insat 2': [[(1, True), (2, True)], [(1, False)], [(2, False)]]}
def randF():
    m = random.randint(1, 3); return [[(random.randint(1, 3), random.random() < .5) for _ in range(random.randint(0 if random.random() < .05 else 1, 3))] for _ in range(m)]
forms = list(degen.items()) + [('alea%d' % i, randF()) for i in range(120)]
bad_gate = bad_id = bad_sat = bad_ext = bad_bb = 0; n_ext = 0
for name, F in forms:
    O, A, Bs = sets(F); r = len(O); sols = sat_brute(F)
    if (len(set(A) & set(Bs)) > 0) != (len(sols) > 0) or len(set(A) & set(Bs)) != len(sols): bad_sat += 1
    for S in SRS:
        for _ in range(25):
            z = [(random.choice(S.E), random.choice(S.E)) for _ in range(r)]
            cP, cQ, cH = Ctr(S), Ctr(S), Ctr(S)
            P = P_circ(cP, F, z); Q = Q_circ(cQ, F, z); h = H_circ(cH, z, r)
            if (cP.g, cQ.g, cH.g) != expected_gates(F): bad_gate += 1
            u = u_vals(S, z, r)
            if P != S.sum([u[a] for a in A]) or Q != S.sum([u[b] for b in Bs]) or h != H_val(S, u): bad_id += 1
            G = S.add(h, S.mul(P, Q))
            fhat = S.add(h, S.sum([S.mul(u[a], u[a]) for a in set(A) & set(Bs)]))
            if G != fhat: bad_id += 1
            if G == h: continue
            n_ext += 1
            # extraction avec circuit : v tests
            vs = sorted({o[1] for o in O}); fixed = {}; tests = 0
            for x in vs:
                trial = dict(fixed); trial[x] = 1
                zz = [(S.zero if (O[i][1] in trial and trial[O[i][1]] == 1) else z[i][0], S.zero if (O[i][1] in trial and trial[O[i][1]] == 0) else z[i][1]) for i in range(r)]
                T = S.mul(P_circ(Ctr(S), F, zz), Q)  # P restreint, Q en z
                tests += 1
                fixed[x] = 1 if S.add(h, T) != h else 0
            if tests != len(vs) or fixed not in sols: bad_ext += 1
            # boîte noire : r évaluations de G_F, extinction des rails par occurrence
            cur = list(z); p = []
            for i in range(r):
                z0 = list(cur); z0[i] = (cur[i][0], S.zero)  # éteint Z_{i,1} : garde le bit 0
                G0 = S.add(H_val(S, u_vals(S, z0, r)), S.mul(P_circ(Ctr(S), F, z0), Q_circ(Ctr(S), F, z0)))
                if G0 != H_val(S, u_vals(S, z0, r)): cur = z0; p.append(0)
                else: z1 = list(cur); z1[i] = (S.zero, cur[i][1]); cur = z1; p.append(1)
            if tuple(p) not in set(A) & set(Bs): bad_bb += 1
print('formules :', len(forms), ' écarts portes / identités / satisfaisabilité / extraction / boîte noire :', bad_gate, bad_id, bad_sat, bad_ext, bad_bb, ' extractions :', n_ext)
# exemple : 3-FNC stricte à m clauses : P = 2r-1, Q = 10m-1, H = 7r-5
F = [[(1, True), (2, False), (3, True)], [(2, True), (3, True), (4, False)]]
print('3-FNC stricte m=2, r=6 :', expected_gates(F))
