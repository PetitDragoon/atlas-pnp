"""Question 6 : circuits de P_F, Q_F, G_F ; G_F = f^ pour f = indicatrice des affectations
cohérentes et satisfaisantes ; extraction d'une affectation depuis un point z où G_F(z) != H(z)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from semirings import *

# formule : liste de clauses, clause = liste de littéraux (var, signe) signe=1 positif


def occurrences(F):
    occ = []
    for ci, C in enumerate(F):
        for (v, s) in C:
            occ.append((ci, v, s))
    return occ


def P_circuit(S, F, z, fix=None):
    """P_F = prod_x ( sum_c prod_{i in O_x} Z_{i,c} ) ; fix : dict i -> bit imposé (rail opposé mis à 0)."""
    occ = occurrences(F)
    Z = lambda i, c: S.zero if (fix and i in fix and fix[i] != c) else z[2 * i + c]
    res = S.one
    for v in sorted(set(o[1] for o in occ)):
        O = [i for i, o in enumerate(occ) if o[1] == v]
        res = S.mul(res, S.add(prod_(S, [Z(i, 0) for i in O]), prod_(S, [Z(i, 1) for i in O])))
    return res


def Q_circuit(S, F, z, fix=None):
    occ = occurrences(F)
    Z = lambda i, c: S.zero if (fix and i in fix and fix[i] != c) else z[2 * i + c]
    res = S.one
    for ci, C in enumerate(F):
        O = [i for i, o in enumerate(occ) if o[0] == ci]
        fac = S.zero
        for beta in product([0, 1], repeat=len(O)):
            if any(beta[k] == occ[O[k]][2] for k in range(len(O))):
                fac = S.add(fac, prod_(S, [Z(O[k], beta[k]) for k in range(len(O))]))
        res = S.mul(res, fac)
    return res


def H_fast(S, n, z):
    eq, df = S.one, S.zero
    for i in range(n):
        Ei = S.add(S.mul(z[2 * i], z[2 * i]), S.mul(z[2 * i + 1], z[2 * i + 1]))
        Fi = S.mul(z[2 * i], z[2 * i + 1])
        eq, df = S.mul(eq, Ei), S.add(S.mul(df, S.add(Ei, Fi)), S.mul(eq, Fi))
    return df


def sat_set(F):
    occ = occurrences(F)
    r = len(occ)
    out = []
    for a in product([0, 1], repeat=r):
        cons = all(a[i] == a[j] for i in range(r) for j in range(r) if occ[i][1] == occ[j][1])
        sat = all(any(a[i] == occ[i][2] for i in range(r) if occ[i][0] == ci) for ci in range(len(F)))
        if cons and sat:
            out.append(a)
    return out


def brute_sat(F):
    vs = sorted(set(v for C in F for v, s in C))
    for val in product([0, 1], repeat=len(vs)):
        d = dict(zip(vs, val))
        if all(any(d[v] == s for v, s in C) for C in F):
            return True
    return False


def extract(S, F, z):
    """Fixe les variables une à une ; un test d'égalité par variable."""
    occ = occurrences(F)
    n = len(occ)
    h = H_fast(S, n, z)
    G = lambda fix: S.add(h, S.mul(P_circuit(S, F, z, fix), Q_circuit(S, F, z, fix)))
    if G({}) == h:
        return None, 1
    fix, tests = {}, 1
    for v in sorted(set(o[1] for o in occ)):
        O = [i for i, o in enumerate(occ) if o[1] == v]
        trial = dict(fix); trial.update({i: 0 for i in O})
        tests += 1
        if G(trial) != h:
            fix = trial
        else:
            fix.update({i: 1 for i in O})
    a = tuple(fix[i] for i in range(n))
    return a, tests


EDGE = {
    'vide': [],
    'clause vide': [[]],
    'clause vide + autre': [[(0, 1)], []],
    'tautologie': [[(0, 1), (0, 0)]],
    'variable répétée': [[(0, 1), (0, 1), (1, 0)]],
    'clauses répétées': [[(0, 1), (1, 1)], [(0, 1), (1, 1)], [(0, 0)]],
    'insatisfaisable': [[(0, 1)], [(0, 0)]],
    'x ou x, non x': [[(0, 1), (0, 1)], [(0, 0)]],
}


def rand_formula(nv, m):
    F = []
    for _ in range(m):
        k = random.choice([0, 1, 2, 3]) if random.random() < 0.15 else random.choice([1, 2, 3])
        F.append([(random.randrange(nv), random.randrange(2)) for _ in range(k)])
    return F


def check(S, F, npoints=None):
    occ = occurrences(F)
    n = len(occ)
    sat = set(sat_set(F))
    assert (len(sat) > 0) == brute_sat(F)
    pts = product(S.E, repeat=2 * n) if npoints is None else (tuple(random.choice(S.E) for _ in range(2 * n)) for _ in range(npoints))
    for z in pts:
        x = ux(S, n, z)
        h = Hval(S, n, x)
        assert h == H_fast(S, n, z)
        g = S.add(h, S.mul(P_circuit(S, F, z), Q_circuit(S, F, z)))
        fhat = sum_(S, [h] + [S.mul(x[a], x[a]) for a in sat])
        assert g == fhat, (F, z)
        a, t = extract(S, F, z)
        if g != h:
            assert a in sat and a in D_of(S, n, z), (F, z, a)
        else:
            assert a is None
    return len(sat) > 0


if __name__ == '__main__':
    random.seed(7)
    for mk in [B, C3, B2, Lam, Pi3, PZ3]:
        S = mk()
        for name, F in EDGE.items():
            r = len(occurrences(F))
            s = check(S, F, None if len(S.E) ** (2 * r) <= 70000 else 3000)
        cnt = 0
        for _ in range(150):
            F = rand_formula(3, random.randint(0, 3))
            r = len(occurrences(F))
            if r > 6:
                continue
            check(S, F, None if len(S.E) ** (2 * r) <= 5000 else 400)
            cnt += 1
        print(f"{S.name}: cas limites + {cnt} formules aléatoires : G_F = f^(Sat), extraction correcte")
    for name, F in EDGE.items():
        print(f"  {name}: satisfaisable={brute_sat(F)}, r={len(occurrences(F))}, |Sat bits|={len(sat_set(F))}")
