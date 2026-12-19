# CYC-0087, explorateur A : degré D_F(n) du Nullstellensatz pour le système
# P(C_n) ∪ {W(C_n)} (« 3-coloration du cycle impair d'enroulement nul »),
# codage booléen figé, W(C) = sum_i [s(v_i, v_{i+1}) - s(v_{i+1}, v_i)].
#
# Système dual : L sur les colorations propres partielles de taille d,
# cohérente (comme dans dual_ns.py), normalisée, et telle que L(x_beta * W) = 0
# pour toute coloration partielle beta de taille d-2 (les tailles inférieures
# s'en déduisent par les axiomes S). Groupe : diédral x S3 (W change de signe,
# l'ensemble des contraintes est invariant ; moyenne licite si p ne divise pas 12n).
#
# Usage : python3 -B cycle_w.py n p dmax      (p = 0 : exact sur Q)
# Variante (sous_w.py) : même système pour un sous-graphe H de G_{k,r} contenant C0.
import sys, itertools, time
from fractions import Fraction


def run(n, p, d, verbose=True):
    t0 = time.time()
    nv = n
    lev = min(d, n)  # au-delà de n, les monômes multilinéaires propres ont au plus n sommets
    E = [(i, (i + 1) % n) for i in range(n)]
    adj = [set() for _ in range(nv)]
    for a, b in E:
        adj[a].add(b); adj[b].add(a)
    vperms = []
    for s in range(n):
        for e in (1, -1):
            vperms.append([(e * v + s) % n for v in range(n)])
    cperms = list(itertools.permutations(range(3)))
    tables = [[vp[c // 3] * 3 + cp[c % 3] for c in range(3 * nv)] for vp in vperms for cp in cperms]
    def canon(codes):
        return min(tuple(sorted(t[c] for c in codes)) for t in tables)
    norm = (lambda x: x % p) if p else (lambda x: x)
    def proper(colv):
        return all(not (u in colv and v in colv and colv[u] == colv[v]) for u, v in E)
    col_id = {}
    def cid(alpha):
        c = canon(alpha)
        if c not in col_id:
            col_id[c] = len(col_id)
        return col_id[c]
    def val(colv):
        """Vecteur (dict) de L(x_gamma), gamma = colv, en inconnues de niveau d."""
        if not proper(colv):
            return {}
        miss = [v for v in range(nv) if v not in colv][: lev - len(colv)]
        out = {}
        for cols in itertools.product(range(3), repeat=len(miss)):
            c2 = dict(colv); c2.update(zip(miss, cols))
            if proper(c2):
                j = cid(tuple(sorted(v * 3 + a for v, a in c2.items())))
                out[j] = norm(out.get(j, 0) + 1)
        return {j: x for j, x in out.items() if x}
    pivots = {}
    def reduce(row):
        while row:
            c = min(row)
            if c in pivots:
                f = row[c]
                for cc, vv in pivots[c].items():
                    x = norm(row.get(cc, 0) - f * vv)
                    if x: row[cc] = x
                    else: row.pop(cc, None)
            else:
                return row, c
        return row, None
    def insert(row):
        row = {c: x for c, x in row.items() if x}
        row, c = reduce(row)
        if c is None:
            return
        inv = pow(row[c], p - 2, p) if p else 1 / Fraction(row[c])
        pivots[c] = {cc: norm(vv * inv) for cc, vv in row.items()}
    def sub(a, b):
        r = dict(a)
        for c, x in b.items():
            y = norm(r.get(c, 0) - x)
            if y: r[c] = y
            else: r.pop(c, None)
        return r
    def partial(size):
        reps = set()
        for T in itertools.combinations(range(nv), size):
            for cols in itertools.product(range(3), repeat=size):
                colv = dict(zip(T, cols))
                if proper(colv):
                    reps.add(canon(tuple(sorted(v * 3 + a for v, a in colv.items()))))
        return reps
    neq = 0
    # cohérence
    for beta in (partial(lev - 1) if lev == d else []):
        colv = {x // 3: x % 3 for x in beta}
        margs = []
        for v in range(nv):
            if v in colv:
                continue
            m = {}
            for a in range(3):
                c2 = dict(colv); c2[v] = a
                if proper(c2):
                    j = cid(tuple(sorted(x * 3 + y for x, y in c2.items())))
                    m[j] = norm(m.get(j, 0) + 1)
            margs.append(m)
        for m in margs[1:]:
            insert(sub(m, margs[0])); neq += 1
    # contraintes W
    if d >= 2:
        for beta in partial(min(d - 2, n)):
            colv = {x // 3: x % 3 for x in beta}
            row = {}
            for (u, v) in E:
                for a in range(3):
                    for (x, y), sg in (((u, v), 1), ((v, u), -1)):
                        c2 = dict(colv)
                        ok = True
                        for vert, col in ((x, a), (y, (a + 1) % 3)):
                            if vert in c2 and c2[vert] != col:
                                ok = False
                            c2[vert] = col
                        if not ok:
                            continue
                        vv = val(c2)
                        row = sub(row, vv) if sg == -1 else sub(row, {c: norm(-z) for c, z in vv.items()})
            if row:
                insert(row); neq += 1
    Nv = val({})
    Nred, c = reduce(dict(Nv))
    ref = c is None
    if verbose:
        print(f'  n={n} p={p} d={d} : inconnues {len(col_id)}, équations {neq}, rang {len(pivots)}, '
              f'{time.time()-t0:.1f} s -> ' + ('réfutation de degré <= d' if ref else 'pas de réfutation de degré d'),
              flush=True)
    return ref


if __name__ == '__main__':
    n, p, dmax = map(int, sys.argv[1:4])
    for d in range(2, min(dmax, n + 2) + 1):
        if run(n, p, d):
            print(f'D(n={n}) sur ' + ('Q' if p == 0 else f'F_{p}') + f' = {d}', flush=True)
            break
    else:
        print(f'D(n={n}) > {min(dmax, n + 2)}')
