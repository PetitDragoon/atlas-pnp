# CYC-0087, explorateur A : degré NS sur F_p (ou Q) du système P(H) ∪ {W(C0)}, où H est
# G_{k,r} privé de z (bande de Möbius) ou G_{k,r} tronqué aux couches 0..t, et C0 le cycle de base.
# Sert à chercher une « voie de l'enroulement » plus courte que P(C0) ∪ {W(C0)} (théorème B) :
# si P(H) ∪ {W(C0)} se réfute au degré D_H, alors d_NS(G_{k,r}) <= D_H + 1 (même preuve).
# Usage : python3 -B sous_w.py k r t p dmax   (H = couches 0..t, sans z ; t <= r)
import sys, itertools, time
from fractions import Fraction


def build(k, t):
    n = 2 * k + 1
    V = [(v, i) for i in range(t + 1) for v in range(n)]
    vid = {x: j for j, x in enumerate(V)}
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add((vid[(v, 0)], vid[(w, 0)]))
        for i in range(t):
            E.add((vid[(v, i)], vid[(w, i + 1)])); E.add((vid[(w, i)], vid[(v, i + 1)]))
    E = sorted((min(a, b), max(a, b)) for a, b in E)
    C0 = [(vid[(v, 0)], vid[((v + 1) % n, 0)]) for v in range(n)]
    vperms = []
    for s in range(n):
        for e in (1, -1):
            vperms.append([vid[((e * v + s) % n, i)] for (v, i) in V])
    return len(V), E, C0, vperms


def run(k, t, p, d):
    t0 = time.time()
    nv, E, C0, vperms = build(k, t)
    adj = [set() for _ in range(nv)]
    for a, b in E:
        adj[a].add(b); adj[b].add(a)
    cperms = list(itertools.permutations(range(3)))
    tables = [[vp[c // 3] * 3 + cp[c % 3] for c in range(3 * nv)] for vp in vperms for cp in cperms]
    canon = lambda codes: min(tuple(sorted(tb[c] for c in codes)) for tb in tables)
    vcanon = lambda T: min(tuple(sorted(vp[v] for v in T)) for vp in vperms)
    norm = (lambda x: x % p) if p else (lambda x: x)
    lev = min(d, nv)
    def proper(colv):
        return all(not (colv.get(u) is not None and colv.get(u) == colv.get(v)) for u, v in E
                   if u in colv and v in colv)
    col_id = {}
    def cid(colv):
        c = canon(tuple(sorted(v * 3 + a for v, a in colv.items())))
        if c not in col_id:
            col_id[c] = len(col_id)
        return col_id[c]
    def val(colv):
        if not proper(colv):
            return {}
        miss = [v for v in range(nv) if v not in colv][: lev - len(colv)]
        out = {}
        def rec(j, c2):
            if j == len(miss):
                i = cid(c2); out[i] = norm(out.get(i, 0) + 1); return
            v = miss[j]
            for a in range(3):
                if all(c2.get(u) != a for u in adj[v]):
                    c2[v] = a; rec(j + 1, c2); del c2[v]
        rec(0, dict(colv))
        return {i: x for i, x in out.items() if x}
    def partial(size):
        reps = set()
        for T in itertools.combinations(range(nv), size):
            if vcanon(T) != T:
                continue
            def rec(j, c2):
                if j == size:
                    reps.add(canon(tuple(sorted(v * 3 + a for v, a in c2.items())))); return
                v = T[j]
                for a in range(3):
                    if all(c2.get(u) != a for u in adj[v]):
                        c2[v] = a; rec(j + 1, c2); del c2[v]
            rec(0, {})
        return reps
    rows = []
    def sub(a, b, c=1):
        r = dict(a)
        for i, x in b.items():
            y = norm(r.get(i, 0) - c * x)
            if y: r[i] = y
            else: r.pop(i, None)
        return r
    if lev == d:
        for beta in partial(d - 1):
            colv = {x // 3: x % 3 for x in beta}
            margs = []
            for v in range(nv):
                if v in colv: continue
                m = {}
                for a in range(3):
                    if all(colv.get(u) != a for u in adj[v]):
                        c2 = dict(colv); c2[v] = a; i = cid(c2); m[i] = norm(m.get(i, 0) + 1)
                margs.append(m)
            for m in margs[1:]:
                r = sub(m, margs[0])
                if r: rows.append(r)
    for beta in partial(min(d - 2, nv)):
        colv = {x // 3: x % 3 for x in beta}
        row = {}
        for (u, v) in C0:
            for a in range(3):
                for (x, y), sg in (((u, v), 1), ((v, u), -1)):
                    c2 = dict(colv); ok = True
                    for vert, col in ((x, a), (y, (a + 1) % 3)):
                        if vert in c2 and c2[vert] != col: ok = False
                        c2[vert] = col
                    if ok:
                        row = sub(row, val(c2), -sg)
        if row: rows.append(row)
    freq = {}
    for r in rows:
        for i in r: freq[i] = freq.get(i, 0) + 1
    order = {i: j for j, i in enumerate(sorted(range(len(col_id)), key=lambda i: freq.get(i, 0)))}
    pivots = {}
    def reduce(row):
        while row:
            c = min(row)
            if c not in pivots: return row, c
            f = row[c]
            for cc, vv in pivots[c].items():
                y = norm(row.get(cc, 0) - f * vv)
                if y: row[cc] = y
                else: row.pop(cc, None)
        return row, None
    rows = [{order[i]: x for i, x in r.items()} for r in rows]
    rows.sort(key=min)
    for r in rows:
        r, c = reduce(r)
        if c is None: continue
        inv = pow(r[c], p - 2, p) if p else 1 / Fraction(r[c])
        pivots[c] = {cc: norm(vv * inv) for cc, vv in r.items()}
    N = {order[i]: x for i, x in val({}).items()}
    _, c = reduce(N)
    ref = c is None
    print(f'  H = G_{{{k},.}} couches 0..{t} sans z ({nv} sommets), p={p}, d={d} : inconnues {len(col_id)}, '
          f'équations {len(rows)}, rang {len(pivots)}, {time.time()-t0:.1f} s -> '
          + ('réfutation de degré <= d' if ref else 'pas de réfutation'), flush=True)
    return ref


if __name__ == '__main__':
    k, r, t, p, dmax = map(int, sys.argv[1:6])
    for d in range(2, dmax + 1):
        if run(k, t, p, d):
            print(f'D_H(k={k}, couches 0..{t}) = {d}'); break
