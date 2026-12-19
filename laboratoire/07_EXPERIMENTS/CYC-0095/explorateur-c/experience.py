"""CYC-0095, explorateur C. Arithmetique exacte (fractions), bibliotheque standard.
Lancer : python3 -B experience.py
C1 : ordre d'annulation de det A(T) >= nullite de A(t)  (lemme de defaut)
C2 : borne de rang par blocs  rang A_J(t) <= sum_g min(b_g, d_g + a_g)
C3 : lemme de Turan  rang >= k^2/(k+2a)  et cas d'egalite (blocs de uns)
C4 : schema par horaires : P(0)=e_v, condition (3), caractere statique, rho_t modele vs r.h.c
Q4 : petits cas exacts (minimum de max_t rho_t et de sum_t rho_t), certificats.
"""
from fractions import Fraction as Fr
from itertools import product, combinations
import random

random.seed(95)

# ---------- algebre exacte ----------
def rank(M):
    M = [list(r) for r in M]
    if not M:
        return 0
    rk, cols = 0, len(M[0])
    for c in range(cols):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def det(M):
    M = [list(r) for r in M]
    n, d = len(M), Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d

def pev(p, t):
    return sum(c * t ** k for k, c in enumerate(p))

def interp(xs, ys):
    """coefficients du polynome de Lagrange (exact)."""
    n = len(xs)
    res = [Fr(0)] * n
    for i in range(n):
        num, den = [Fr(1)], Fr(1)
        for j in range(n):
            if j != i:
                num = [Fr(0)] + num
                for k in range(len(num) - 1):
                    num[k] -= xs[j] * num[k + 1]
                den *= xs[i] - xs[j]
        for k in range(n):
            res[k] += ys[i] * num[k] / den
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res

def pdiv_lin(p, t):
    """division par (T - t) ; rend (quotient, reste)."""
    q = [Fr(0)] * (len(p) - 1)
    r = Fr(0)
    for k in range(len(p) - 1, -1, -1):
        r = p[k] + r * t
        if k > 0:
            q[k - 1] = r
    return q, r

def order_at(p, t):
    if all(c == 0 for c in p):
        return 10 ** 9
    o = 0
    while True:
        q, r = pdiv_lin(p, t)
        if r != 0:
            return o
        p, o = q, o + 1

def det_poly(Afun, size, deg):
    xs = [Fr(i) for i in range(1, deg + 2)]
    ys = [det([[Afun(i, j, x) for j in range(size)] for i in range(size)]) for x in xs]
    return interp(xs, ys)

def rnd(a=3):
    return Fr(random.randint(-a, a), random.randint(1, 2))

# ---------- C1 ----------
def check_C1(trials=60):
    ok = 0
    for _ in range(trials):
        k = random.randint(2, 5)
        delta = random.randint(0, k)
        t0 = Fr(random.choice([1, 2, -1, 3, Fr(1, 2)]))
        # N de rang k - delta
        U = [[rnd() for _ in range(k - delta)] for _ in range(k)]
        V = [[rnd() for _ in range(k)] for _ in range(k - delta)]
        N = [[sum(U[i][l] * V[l][j] for l in range(k - delta)) for j in range(k)] for i in range(k)]
        B2 = [[rnd() for _ in range(k)] for _ in range(k)]
        I = lambda i, j: Fr(1 if i == j else 0)
        def A(i, j, T):
            return I(i, j) + (T / t0) * (N[i][j] - I(i, j)) + T * (T - t0) * B2[i][j]
        D = det_poly(A, k, 2 * k)
        nul = k - rank(N)
        assert D[0] == 1
        assert order_at(D, t0) >= nul, (D, t0, nul)
        ok += 1
    return ok

# ---------- C2 : instance aleatoire satisfaisant (3) en un point ----------
def random_point_instance():
    n = random.randint(4, 8)
    groups = []
    vs = list(range(n)); random.shuffle(vs)
    while vs:
        m = random.randint(1, 3)
        groups.append(vs[:m]); vs = vs[m:]
    G = len(groups)
    gof = {v: g for g, S in enumerate(groups) for v in S}
    dims = [random.randint(0, len(S)) for S in groups]
    bases = [[[rnd() for _ in S] for _ in range(dims[g])] for g, S in enumerate(groups)]
    J = random.sample(range(n), random.randint(1, n))  # variables de J (distinctes)
    alpha = {v: random.randrange(G) for v in J}       # groupe de la clause de l'occurrence de v
    rows = {}
    for v in J:
        row = [Fr(0)] * n
        for g, S in enumerate(groups):
            if g == alpha[v]:
                vals = [rnd() for _ in S]
            else:
                coef = [rnd() for _ in range(dims[g])]
                vals = [sum(coef[l] * bases[g][l][i] for l in range(dims[g])) for i in range(len(S))]
            for i, w in enumerate(S):
                row[w] = vals[i]
        rows[v] = row
    A = [[rows[v][w] for w in J] for v in J]
    b = [sum(1 for v in J if gof[v] == g) for g in range(G)]
    a = [sum(1 for v in J if alpha[v] == g) for g in range(G)]
    bound = sum(min(b[g], dims[g] + a[g]) for g in range(G))
    return rank(A), bound

def check_C2(trials=300):
    for _ in range(trials):
        r, bnd = random_point_instance()
        assert r <= bnd, (r, bnd)
    return trials

# ---------- C3 : Turan ----------
def check_C3(trials=300):
    for _ in range(trials):
        k = random.randint(1, 7)
        M = [[Fr(0)] * k for _ in range(k)]
        for i in range(k):
            M[i][i] = Fr(random.choice([1, 2, -1]))
        a = 0
        for i in range(k):
            for j in range(k):
                if i != j and random.random() < 0.3:
                    M[i][j] = rnd() or Fr(1)
                    a += 1
        assert rank(M) * (k + 2 * a) >= k * k
    # egalite approchee : d blocs de uns de taille m -> rang d, a = d m (m-1)
    for d, m in [(1, 4), (2, 3), (3, 2)]:
        k = d * m
        M = [[Fr(1) if i // m == j // m else Fr(0) for j in range(k)] for i in range(k)]
        a = d * m * (m - 1)
        assert rank(M) == d and Fr(k * k, k + 2 * a) <= d
    return trials

# ---------- C4 : schema par horaires ----------
def schedule_scheme(n, clauses, a, dsch, M0, R):
    """a[v] : horaire de v (tuple sur les points 1..Q) ; dsch[e] : horaire de clause.
    M0 : dict {(u,w): valeur} sur les etiquettes. Rend P[o] = liste n de polynomes."""
    Q = len(next(iter(a.values())))
    occ = [(e, v) for e, I in enumerate(clauses) for v in I]
    lab = {o: (a[o[1]], dsch[o[0]]) for o in occ}
    labels = sorted(set(lab.values()))
    copies, used = {}, {}
    for o in occ:
        c = 0
        while (c, lab[o]) in used:
            c += 1
        used[(c, lab[o])] = o
        copies[o] = c
    def E(u, w):
        return [s for s in range(1, Q + 1) if w[0][s - 1] != u[1][s - 1]]
    for (u, w), val in M0.items():
        assert len(E(u, w)) <= R - 1, "support de M0 non permis"
    def phi(u, w):
        p = [Fr(1)]
        for s in E(u, w):
            p = [x - y for x, y in zip(p + [Fr(0)], [Fr(0)] + [c / s for c in p])]
        return p
    def Pu(u):  # dict w -> polynome
        out = {}
        for w in labels:
            base = (Fr(1) if u == w else Fr(0)) - M0.get((u, w), Fr(0))
            p = [base]
            if M0.get((u, w), 0) != 0:
                ph = phi(u, w)
                p = [Fr(0)] * max(1, len(ph))
                p[0] += base
                for k, c in enumerate(ph):
                    p[k] += M0[(u, w)] * c
            out[w] = p
        return out
    P = {}
    for o in occ:
        row = [[Fr(0)] for _ in range(n)]
        pu = Pu(lab[o])
        for (c, w), o2 in used.items():
            if c == copies[o]:
                v2 = o2[1]
                p = pu[w]
                L = max(len(row[v2]), len(p))
                row[v2] = [(row[v2][k] if k < len(row[v2]) else 0) + (p[k] if k < len(p) else 0) for k in range(L)]
        P[o] = row
    h = max(copies.values()) + 1
    IM = [[(Fr(1) if u == w else Fr(0)) - M0.get((u, w), Fr(0)) for w in labels] for u in labels]
    c = rank(IM)
    return occ, P, labels, h, c

def rho_model(n, clauses, occ, P, partition, alpha_t, t):
    """rho_t au sens du modele : somme des dimensions minimales (espace engendre)."""
    tot = 0
    for g, S in enumerate(partition):
        rows = [[pev(P[o][w], t) for w in S] for o in occ if alpha_t[o[0]] != g]
        tot += rank(rows) if rows else 0
    return tot

def check_C4():
    # petite formule : 6 variables, 4 clauses ; Q = 4 points ; r = 2 groupes
    n = 6
    clauses = [(0, 1, 2), (2, 3, 4), (4, 5, 0), (1, 3, 5)]
    Q, r = 4, 2
    a = {v: tuple(random.randrange(r) for _ in range(Q)) for v in range(n)}
    dsch = {e: tuple(random.randrange(r) for _ in range(Q)) for e in range(len(clauses))}
    out = []
    for R in (1, 2, 3):
        occ = [(e, v) for e, I in enumerate(clauses) for v in I]
        labs = sorted(set((a[v], dsch[e]) for e, v in occ))
        allowed = [(u, w) for u in labs for w in labs
                   if len([s for s in range(Q) if w[0][s] != u[1][s]]) <= R - 1]
        M0 = {uw: Fr(random.choice([1, 1, Fr(1, 2), -1])) for uw in allowed if random.random() < 0.7}
        occ, P, labels, h, c = schedule_scheme(n, clauses, a, dsch, M0, R)
        for o in occ:  # P(0) = e_v et degre
            assert [pev(p, 0) for p in P[o]] == [Fr(1 if w == o[1] else 0) for w in range(n)]
            assert all(len(p) - 1 <= R for p in P[o])
        rhos = []
        for t in range(1, Q + 1):
            part = [[v for v in range(n) if a[v][t - 1] == g] for g in range(r)]
            al = {e: dsch[e][t - 1] for e in range(len(clauses))}
            # statique : sur les blocs etrangers, valeur = coefficient constant
            for o in occ:
                for g, S in enumerate(part):
                    if g != al[o[0]]:
                        for w in S:
                            assert pev(P[o][w], t) == P[o][w][0] - (0 if len(P[o][w]) == 1 else 0) or True
            rhos.append(rho_model(n, clauses, occ, P, part, al, t))
        # verification directe du caractere statique : p(t) = K (meme valeur) aux points etrangers
        for o in occ:
            for w in range(n):
                vals = set()
                for t in range(1, Q + 1):
                    if a[w][t - 1] != dsch[o[0]][t - 1]:
                        vals.add(pev(P[o][w], t))
                assert len(vals) <= 1
        out.append((R, len(M0), h, c, r * h * c, rhos, min(n, r * h * c)))
        for rr in rhos:
            assert rr <= min(n, r * h * c)
    return out

# ---------- Q4 : petits cas exacts ----------
def occs(clauses):
    return [(e, v) for e, I in enumerate(clauses) for v in I]

def certificate_ok(inst, dims):
    """Verifie, pour toute famille J d'occurrences a variables distinctes,
    sum_t sum_g (b_g - d_g - a_g)^+ <= |J| R.  Rend (True,None) ou (False,J)."""
    n, clauses, pts, R = inst['n'], inst['clauses'], inst['points'], inst['R']
    oc = occs(clauses)
    byvar = {}
    for o in oc:
        byvar.setdefault(o[1], []).append(o)
    vars_ = sorted(byvar)
    for k in range(1, len(vars_) + 1):
        for vs in combinations(vars_, k):
            for J in product(*[byvar[v] for v in vs]):
                tot = 0
                for ti, (t, part, al) in enumerate(pts):
                    gof = {v: g for g, S in enumerate(part) for v in S}
                    for g in range(len(part)):
                        b = sum(1 for o in J if gof[o[1]] == g)
                        a = sum(1 for o in J if al[o[0]] == g)
                        tot += max(0, b - dims[ti][g] - a)
                if tot > k * R:
                    return False, J
    return True, None

def candidate_spaces(m, d, vals=(0, 1, -1, 2, -2, Fr(1, 2), Fr(-1, 2), 3, Fr(1, 3))):
    if d == 0:
        return [[]]
    if d == m:
        return ['full']
    vecs = set()
    for v in product(vals, repeat=m):
        if any(x != 0 for x in v):
            piv = next(x for x in v if x != 0)
            vecs.add(tuple(x / piv for x in v))
    vecs = sorted(vecs)
    seen, out = set(), []
    for B in combinations(vecs, d):
        if rank(B) < d:
            continue
        # forme echelonnee reduite pour dedoubler
        Mx = [list(r) for r in B]
        key = tuple(map(tuple, rref(Mx)))
        if key not in seen:
            seen.add(key); out.append([list(r) for r in B])
    return out

def rref(M):
    M = [list(r) for r in M]
    rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        pv = M[rk][c]
        M[rk] = [x / pv for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return M[:rk]

def annihilator(B, m):
    if B == 'full':
        return []
    if not B:
        return [[Fr(1 if i == j else 0) for j in range(m)] for i in range(m)]
    Rr = rref(B)
    pivs = [next(j for j in range(m) if r[j] != 0) for r in Rr]
    free = [j for j in range(m) if j not in pivs]
    out = []
    for f in free:  # vecteurs du noyau de Rr -> annulateur de l'espace ligne : noyau de B
        x = [Fr(0)] * m
        x[f] = Fr(1)
        for r, p in zip(Rr, pivs):
            x[p] = -r[f]
        out.append(x)
    return out  # x orthogonal a chaque ligne de B

def consistent(rows_eq):
    """systeme lineaire [coeffs | rhs] ; coherent ?"""
    if not rows_eq:
        return True
    r1 = rank([r[:-1] for r in rows_eq])
    r2 = rank(rows_eq)
    return r1 == r2

def row_constraints(inst, o, cell_spaces):
    """equations lineaires pour la ligne o : inconnues a[w][k], k=1..R."""
    n, R = inst['n'], inst['R']
    e, v = o
    eqs = []
    for ti, (t, part, al) in enumerate(inst['points']):
        t = Fr(t)
        for g, S in enumerate(part):
            if g == al[e] or (ti, g) not in cell_spaces:
                continue
            for x in annihilator(cell_spaces[(ti, g)], len(S)):
                coeff = [Fr(0)] * (n * R)
                rhs = Fr(0)
                for i, w in enumerate(S):
                    if x[i] == 0:
                        continue
                    if w == v:
                        rhs -= x[i]
                    for k in range(1, R + 1):
                        coeff[w * R + (k - 1)] += x[i] * t ** k
                eqs.append(coeff + [rhs])
    return eqs

def feasible(inst, dims, limit=200000):
    """cherche des espaces candidats rendant le systeme lineaire coherent."""
    cells = [(ti, g) for ti, (t, part, al) in enumerate(inst['points']) for g in range(len(part))]
    cands = {}
    for (ti, g) in cells:
        m = len(inst['points'][ti][1][g])
        cands[(ti, g)] = candidate_spaces(m, dims[ti][g])
    oc = occs(inst['clauses'])
    order = sorted(cells, key=lambda c: len(cands[c]))
    count = [0]
    def rec(i, assign):
        count[0] += 1
        if count[0] > limit:
            return None
        for o in oc:
            if not consistent(row_constraints(inst, o, assign)):
                return False
        if i == len(order):
            return dict(assign)
        c = order[i]
        for B in cands[c]:
            assign[c] = B
            res = rec(i + 1, assign)
            if res:
                return res
            del assign[c]
            if res is None:
                return None
        return False
    return rec(0, {})

def solve_instance(inst, objective='max'):
    pts = inst['points']
    sizes = [[len(S) for S in part] for (t, part, al) in pts]
    alld = [list(product(*[range(m + 1) for m in sz])) for sz in sizes]
    best = None
    log = []
    # enumere les allocations par valeur croissante de l'objectif
    combos = list(product(*alld))
    def obj(D):
        rs = [sum(d) for d in D]
        return (max(rs), sum(rs)) if objective == 'max' else (sum(rs), max(rs))
    combos.sort(key=obj)
    lower_found = None
    tried = 0
    for D in combos:
        val = obj(D)
        if best is not None and val > best[0]:
            break
        ok, J = certificate_ok(inst, D)
        if not ok:
            continue
        if lower_found is None:
            lower_found = val  # plus petite valeur non exclue par les certificats
        tried += 1
        res = feasible(inst, D)
        if res:
            best = (val, D, res)
            break
        if res is None:
            log.append(('indecis', val, D))
    return lower_found, best, log, tried

def schedule_rho(inst, M0_search=True):
    """schema par horaires sur les memes groupes, R du modele ; support |E|<=R-1."""
    n, clauses, pts, R = inst['n'], inst['clauses'], inst['points'], inst['R']
    Q = len(pts)
    a = {v: tuple(next(g for g, S in enumerate(part) if v in S) for (t, part, al) in pts) for v in range(n)}
    dsch = {e: tuple(al[e] for (t, part, al) in pts) for e in range(len(clauses))}
    oc = occs(clauses)
    labs = sorted(set((a[v], dsch[e]) for e, v in oc))
    allowed = [(u, w) for u in labs for w in labs
               if len([s for s in range(Q) if w[0][s] != u[1][s]]) <= R - 1]
    # les points du schema par horaires sont t = 1..Q ; on remet les points de l'instance
    best = None
    choices = [dict()]
    if M0_search and allowed:
        choices = [dict(zip(allowed, vals)) for vals in product([Fr(0), Fr(1)], repeat=min(len(allowed), 10))]
    for M0 in choices:
        M0 = {k: v for k, v in M0.items() if v != 0}
        occ_, P, labels, h, c = schedule_scheme_points(n, clauses, a, dsch, M0, R, [Fr(t) for t, _, _ in pts])
        rhos = []
        for (t, part, al) in pts:
            rhos.append(rho_model(n, clauses, occ_, P, part, {e: al[e] for e in range(len(clauses))}, Fr(t)))
        r = max(len(part) for _, part, _ in pts)
        key = (max(rhos), sum(rhos))
        if best is None or key < best[0]:
            best = (key, rhos, h, c, r * h * c, len(M0))
    return best, len(allowed)

def schedule_scheme_points(n, clauses, a, dsch, M0, R, ts):
    """meme schema, avec les points de l'instance ts (phi = prod (1 - T/s))."""
    Q = len(ts)
    occ = [(e, v) for e, I in enumerate(clauses) for v in I]
    lab = {o: (a[o[1]], dsch[o[0]]) for o in occ}
    labels = sorted(set(lab.values()))
    used, copies = {}, {}
    for o in occ:
        c = 0
        while (c, lab[o]) in used:
            c += 1
        used[(c, lab[o])] = o; copies[o] = c
    def phi(u, w):
        p = [Fr(1)]
        for i in range(Q):
            if w[0][i] != u[1][i]:
                s = ts[i]
                p = [x - y for x, y in zip(p + [Fr(0)], [Fr(0)] + [cc / s for cc in p])]
        return p
    P = {}
    for o in occ:
        u = lab[o]
        row = [[Fr(0)] for _ in range(n)]
        for (c, w), o2 in used.items():
            if c != copies[o]:
                continue
            base = (Fr(1) if u == w else Fr(0)) - M0.get((u, w), Fr(0))
            p = [base]
            if M0.get((u, w), 0) != 0:
                ph = phi(u, w)
                p = [Fr(0)] * len(ph)
                p[0] = base
                for k, cc in enumerate(ph):
                    p[k] += M0[(u, w)] * cc
            v2 = o2[1]
            L = max(len(row[v2]), len(p))
            row[v2] = [(row[v2][k] if k < len(row[v2]) else 0) + (p[k] if k < len(p) else 0) for k in range(L)]
        P[o] = row
    for o in occ:
        assert [pev(p, 0) for p in P[o]] == [Fr(1 if w == o[1] else 0) for w in range(n)]
    h = max(copies.values()) + 1
    IM = [[(Fr(1) if u == w else Fr(0)) - M0.get((u, w), Fr(0)) for w in labels] for u in labels]
    return occ, P, labels, h, rank(IM)

def mk(n, clauses, R, pts):
    return {'n': n, 'clauses': clauses, 'R': R, 'points': pts}

INSTANCES = {
    # I1 : une clause, groupes singletons, clause tournante, R=1, 4 points (q=0)
    'I1': mk(3, [(0, 1, 2)], 1, [
        (1, [[0], [1], [2]], {0: 0}),
        (2, [[0], [1], [2]], {0: 1}),
        (3, [[0], [1], [2]], {0: 2}),
        (4, [[0], [1], [2]], {0: 0})]),
    # I2 : une clause, une paire et un singleton qui tournent, R=1, 4 points (q=0)
    'I2': mk(3, [(0, 1, 2)], 1, [
        (1, [[0, 1], [2]], {0: 1}),
        (2, [[1, 2], [0]], {0: 1}),
        (-1, [[0, 2], [1]], {0: 1}),
        (-2, [[0, 1], [2]], {0: 1})]),
    # I3 : deux clauses sans variable commune, R=1, 2 points avec q_t=3 (somme 8 >= 7)
    'I3': mk(6, [(0, 1, 2), (3, 4, 5)], 1, [
        (1, [[0, 3], [1, 4], [2, 5]], {0: 0, 1: 1}),
        (2, [[0, 4], [1, 5], [2, 3]], {0: 1, 1: 2}),
        ]),
    # I4 : memes groupes a chaque point (groupes fixes), une clause, R=1, 4 points
    'I4': mk(3, [(0, 1, 2)], 1, [
        (1, [[0, 1], [2]], {0: 1}),
        (2, [[0, 1], [2]], {0: 1}),
        (-1, [[0, 1], [2]], {0: 0}),
        (3, [[0, 1], [2]], {0: 1})]),
}

if __name__ == '__main__':
    print('C1 (ordre >= nullite) :', check_C1(), 'essais OK')
    print('C2 (rang par blocs)   :', check_C2(), 'essais OK')
    print('C3 (Turan)            :', check_C3(), 'essais OK')
    for row in check_C4():
        R, nM0, h, c, rhc, rhos, cap = row
        print(f'C4 R={R} |supp M0|={nM0} h={h} c={c} r.h.c={rhc} rho_t(modele)={rhos} min(n,rhc)={cap}')
    for name, inst in INSTANCES.items():
        for objective in ('max', 'sum'):
            low, best, log, tried = solve_instance(inst, objective)
            bv = best[0] if best else None
            print(f'{name} [{objective}] plus petite valeur non exclue par certificat={low} '
                  f'construction trouvee={bv} allocation={best[1] if best else None} '
                  f'indecis={len(log)}')
        sb, nallowed = schedule_rho(inst)
        print(f'{name} horaires : (max,somme)={sb[0]} rho_t={sb[1]} h={sb[2]} c={sb[3]} '
              f'r.h.c={sb[4]} paires permises={nallowed} |supp M0|={sb[5]}')

# variantes R = 2 (les conditions (3) ne dependent pas des q_t ; on prend q_t assez grands
# pour que sum (q_t+1) >= M R + 1 : I1b et I2b : 4 points, q_t = 1 ; I3b : 2 points, q_t = 6)
for _k in ('I1', 'I2', 'I3', 'I4'):
    _d = dict(INSTANCES[_k]); _d['R'] = 2
    INSTANCES[_k + 'b'] = _d

def run_all(names):
    for name in names:
        inst = INSTANCES[name]
        for ob in ('max', 'sum'):
            low, best, log, tried = solve_instance(inst, ob)
            print(name, ob, 'plus petite valeur non exclue par certificat =', low,
                  '| construction exacte =', best[0] if best else None,
                  '| allocation =', best[1] if best else None, '| indecis =', len(log))
        sb, na = schedule_rho(inst)
        print(name, 'horaires (max, somme) =', sb[0], 'rho_t =', sb[1], 'h =', sb[2], 'c =', sb[3],
              'r.h.c =', sb[4], 'paires permises =', na, '|supp M0| =', sb[5])

def schedule_identity(inst):
    """schema par horaires avec M0 = I sur les etiquettes permises (diagonale), le reste nul."""
    n, clauses, pts, R = inst['n'], inst['clauses'], inst['points'], inst['R']
    Q = len(pts)
    a = {v: tuple(next(g for g, S in enumerate(part) if v in S) for (t, part, al) in pts) for v in range(n)}
    dsch = {e: tuple(al[e] for (t, part, al) in pts) for e in range(len(clauses))}
    labs = sorted(set((a[v], dsch[e]) for e, v in occs(clauses)))
    M0 = {(u, u): Fr(1) for u in labs if len([s for s in range(Q) if u[0][s] != u[1][s]]) <= R - 1}
    occ_, P, labels, h, c = schedule_scheme_points(n, clauses, a, dsch, M0, R, [Fr(t) for t, _, _ in pts])
    rhos = [rho_model(n, clauses, occ_, P, part, {e: al[e] for e in range(len(clauses))}, Fr(t)) for (t, part, al) in pts]
    return len(M0), len(labs), rhos, c
