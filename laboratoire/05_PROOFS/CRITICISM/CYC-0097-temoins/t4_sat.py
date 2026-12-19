"""Partie 6 : circuits de P_F, Q_F, H, G_F (portes comptées), identité, extraction, cas dégénérés."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semi import *

class Ops:
    """semi-anneau abstrait par fonctions (pour Z_max) ou par tables."""
    def __init__(self, nom, add, mul, zero, one, tirer):
        self.nom, self.add, self.mul, self.zero, self.one, self.tirer = nom, add, mul, zero, one, tirer
def from_table(S):
    return Ops(S.nom, lambda x, y: S.A[x][y], lambda x, y: S.M[x][y], S.z, S.o, lambda r: r.randrange(S.s))
def zmax():
    def add(x, y):
        if x is None: return y
        if y is None: return x
        return max(x, y)
    def mul(x, y): return None if x is None or y is None else x + y
    return Ops('Zmax', add, mul, None, 0, lambda r: r.choice([None, -3, -2, -1, 0, 1, 2, 3]))

_VIDE = object()
class Circ:
    def __init__(self, O): self.O = O; self.g = 0
    def add(self, x, y): self.g += 1; return self.O.add(x, y)
    def mul(self, x, y): self.g += 1; return self.O.mul(x, y)

def occurrences(F):
    occ = []  # (variable, polarité, clause)
    for ci, C in enumerate(F):
        for (x, pos) in C: occ.append((x, pos, ci))
    return occ

def P_circ(O, F, z):
    c = Circ(O); occ = occurrences(F)
    vars_ = sorted(set(o[0] for o in occ))
    res = _VIDE
    for x in vars_:
        Ox = [i for i, o in enumerate(occ) if o[0] == x]
        p1 = z[2 * Ox[0] + 1]; p0 = z[2 * Ox[0]]
        for i in Ox[1:]: p1 = c.mul(p1, z[2 * i + 1]); p0 = c.mul(p0, z[2 * i])
        f = c.add(p1, p0)
        res = f if res is _VIDE else c.mul(res, f)
    return (O.one if res is _VIDE else res), c.g

def Q_circ(O, F, z):
    c = Circ(O); occ = occurrences(F); res = _VIDE; i0 = 0
    for ci, C in enumerate(F):
        k = len(C); ids = list(range(i0, i0 + k)); i0 += k
        Tj = [z[2 * i + (1 if occ[i][1] else 0)] for i in ids]
        Fj = [z[2 * i + (0 if occ[i][1] else 1)] for i in ids]
        if k == 0: QC = O.zero
        elif k == 1: QC = Tj[0]
        else:
            Sj = [None] * k
            for j in range(1, k): Sj[j] = c.add(Tj[j], Fj[j])
            R = [None] * (k + 1); R[k - 1] = Sj[k - 1]
            for j in range(k - 2, 0, -1): R[j] = c.mul(Sj[j], R[j + 1])
            inner = c.add(c.mul(Tj[k - 2], R[k - 1]), c.mul(Fj[k - 2], Tj[k - 1]))
            for j in range(k - 3, -1, -1): inner = c.add(c.mul(Tj[j], R[j + 1]), c.mul(Fj[j], inner))
            QC = inner
        res = QC if res is _VIDE else c.mul(res, QC)
    return (O.one if res is _VIDE else res), c.g

def H_circ(O, n, z):
    c = Circ(O)
    if n == 0: return O.zero, 0
    S1 = c.add(z[0], z[1]); T = c.mul(S1, S1); h = c.mul(z[0], z[1]); P = T
    if n == 1: return h, 1
    for i in range(1, n):
        Si = c.add(z[2 * i], z[2 * i + 1]); Ti = c.mul(Si, Si); Fi = c.mul(z[2 * i], z[2 * i + 1])
        h = c.add(c.mul(h, Ti), c.mul(P, Fi))
        if i < n - 1: P = c.mul(P, Ti)
    return h, c.g

def brut(O, F, z, nvars_decl=None):
    occ = occurrences(F); r = len(occ)
    def u(a):
        p = O.one
        for i in range(r): p = O.mul(p, z[2 * i + a[i]])
        return p
    A_ = [a for a in itertools.product((0, 1), repeat=r) if all(a[i] == a[j] for i in range(r) for j in range(r) if occ[i][0] == occ[j][0])]
    B_ = [b for b in itertools.product((0, 1), repeat=r) if all(any(b[i] == (1 if occ[i][1] else 0) for i in range(r) if occ[i][2] == ci) for ci in range(len(F)))]
    P = O.zero
    for a in A_: P = O.add(P, u(a))
    Q = O.zero
    for b in B_: Q = O.add(Q, u(b))
    H = O.zero
    allv = list(itertools.product((0, 1), repeat=r))
    us = {a: u(a) for a in allv}
    for a in allv:
        for b in allv:
            if a != b: H = O.add(H, O.mul(us[a], us[b]))
    return P, Q, H, A_, B_, us

def satisfiable(F):
    vs = sorted(set(x for C in F for (x, _) in C))
    sols = []
    for val in itertools.product((0, 1), repeat=len(vs)):
        asg = dict(zip(vs, val))
        if all(any(asg[x] == (1 if p else 0) for (x, p) in C) for C in F): sols.append(asg)
    return sols

def GF(O, F, z):
    r = len(occurrences(F))
    P, _ = P_circ(O, F, z); Q, _ = Q_circ(O, F, z); H, _ = H_circ(O, r, z)
    return O.add(H, O.mul(P, Q)), H

def extraction_circuits(O, F, z):
    """6.4 : renvoie (affectation, nombre de tests)."""
    occ = occurrences(F); r = len(occ)
    vars_ = sorted(set(o[0] for o in occ))
    H, _ = H_circ(O, r, z); Q, _ = Q_circ(O, F, z)
    def phi(x, c):
        p = O.one
        for i, o in enumerate(occ):
            if o[0] == x: p = O.mul(p, z[2 * i + c])
        return p
    Phi = {x: O.add(phi(x, 1), phi(x, 0)) for x in vars_}
    Pi = O.one; tests = 0; asg = {}
    for k, x in enumerate(vars_):
        Sig = O.one
        for y in vars_[k + 1:]: Sig = O.mul(Sig, Phi[y])
        T = O.mul(O.mul(O.mul(Pi, phi(x, 1)), Sig), Q)
        tests += 1
        val = 1 if O.add(H, T) != H else 0
        asg[x] = val; Pi = O.mul(Pi, phi(x, val))
    return asg, tests

def extraction_boite_noire(O, F, z):
    """6.5 : n'utilise que des évaluations de G_F et H ; renvoie (bits des occurrences, évaluations)."""
    occ = occurrences(F); r = len(occ)
    zz = list(z); p = []; ev = 0
    for i in range(r):
        y = list(zz); y[2 * i + 1] = O.zero  # éteindre Z_{i,1} : préfixe p0
        g, h = GF(O, F, y); ev += 1
        if g != h: p.append(0); zz = y
        else:
            p.append(1); zz[2 * i] = O.zero
    return p, ev

def check_formula(O, F, rng, npts=20, label=''):
    occ = occurrences(F); r = len(occ); m = len(F)
    sols = satisfiable(F)
    out = {'ok_brut': True, 'ok_ident': True, 'ok_ext': True, 'ok_bn': True}
    m2 = sum(1 for C in F if len(C) == 2); m3 = sum(1 for C in F if len(C) == 3)
    diff_found = False
    for t in range(npts):
        z = [O.tirer(rng) for _ in range(2 * r)]
        P, gp = P_circ(O, F, z); Q, gq = Q_circ(O, F, z); H, gh = H_circ(O, r, z)
        Pb, Qb, Hb, A_, B_, us = brut(O, F, z)
        if (P, Q, H) != (Pb, Qb, Hb): out['ok_brut'] = False
        g = O.add(H, O.mul(P, Q))
        if g != H:
            diff_found = True
            if not sols: out['ok_ident'] = False
            asg, tests = extraction_circuits(O, F, z)
            if not all(any(asg[x] == (1 if pp else 0) for (x, pp) in C) for C in F) or tests != len(set(o[0] for o in occ)): out['ok_ext'] = False
            bits, ev = extraction_boite_noire(O, F, z)
            ok = all(bits[i] == bits[j] for i in range(r) for j in range(r) if occ[i][0] == occ[j][0]) and \
                 all(any(bits[i] == (1 if occ[i][1] else 0) for i in range(r) if occ[i][2] == ci) for ci in range(m))
            if not ok or ev != r: out['ok_bn'] = False
    # points cohérents des solutions
    for asg in sols:
        w = [asg[o[0]] for o in occ]
        z = [O.one if w[i] == c else O.zero for i in range(r) for c in (0, 1)]
        g, h = GF(O, F, z)
        if g == h: out['ok_ident'] = False
    gates = (gp, gq, gh)
    attendu = (2 * r - 1 if r >= 1 else 0, 4 * m2 + 9 * m3 + m - 1 if m >= 1 else 0, 7 * r - 5 if r >= 2 else (1 if r == 1 else 0))
    out['portes'] = gates == attendu
    out['sat'] = bool(sols); out['gates'] = gates
    return out

def main():
    rng = random.Random(2026)
    semis = [from_table(S) for S in [B(), C3(), Bk(2), Lam(), Pi3(), PZ(3), PZ(4), Ltreillis(6)]] + [zmax()]
    deg = {
        'formule vide': [],
        'clause vide seule': [[]],
        'clause vide + autre': [[(0, True)], []],
        'tautologie x v -x': [[(0, True), (0, False)]],
        'x v x v x': [[(0, True), (0, True), (0, True)]],
        'x, -x (insat)': [[(0, True)], [(0, False)]],
        'clauses répétées': [[(0, True), (1, False)], [(0, True), (1, False)], [(1, True)]],
        'polarités opposées répétées': [[(0, True), (0, False), (1, True)], [(1, False)]],
        '3 clauses strictes': [[(0, True), (1, True), (2, False)], [(0, False), (1, True), (2, True)], [(0, True), (1, False), (2, True)]],
        'insat 2 var': [[(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)], [(0, False), (1, False)]],
    }
    print('== Cas dégénérés et formules fixes ==')
    for nom, F in deg.items():
        res = []
        for O in semis:
            o = check_formula(O, F, rng, npts=12)
            res.append(all(v for k, v in o.items() if k.startswith('ok')) and o['portes'])
        print('%-28s r=%d sat=%s portes(P,Q,H)=%s tout OK dans %d/%d semi-anneaux' % (nom, len(occurrences(F)), bool(satisfiable(F)), check_formula(semis[0], F, rng, 1)['gates'], sum(res), len(res)))

    print('\n== Formules aléatoires (clauses de 0 à 3 occurrences, r <= 7) ==')
    tot = 0; bad = 0
    for t in range(150):
        nv = rng.randint(1, 3); m = rng.randint(1, 4); F = []
        for _ in range(m):
            k = rng.choice([1, 2, 2, 3, 3])
            F.append([(rng.randrange(nv), rng.random() < 0.5) for _ in range(k)])
        if len(occurrences(F)) > 7: continue
        for O in semis:
            o = check_formula(O, F, rng, npts=8)
            tot += 1
            if not (all(v for k, v in o.items() if k.startswith('ok')) and o['portes']): bad += 1; print('ÉCHEC', O.nom, F, o)
    print('couples (formule, semi-anneau) :', tot, 'échecs :', bad)

    print('\n== Variable déclarée sans occurrence ==')
    F = [[(0, True)]]
    print('F = (x0), variables déclarées {x0, x1} : affectations satisfaisantes des 2 variables = 2, |A_F ∩ B_F| =',
          len([a for a in itertools.product((0, 1), repeat=1) if a[0] == 1]))

if __name__ == '__main__':
    main()
