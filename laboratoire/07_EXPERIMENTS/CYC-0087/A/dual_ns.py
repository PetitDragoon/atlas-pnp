# CYC-0087, explorateur A : degré du Nullstellensatz, codage booléen figé,
# par le système dual (familles d-cohérentes à valeurs dans F_p).
#
# Fait utilisé (démontré dans le rapport, rubrique Dérivation, D1) : il n'existe
# pas de réfutation de degré d sur F  <=>  il existe L : {colorations propres
# alpha d'un ensemble T de d sommets} -> F telle que
#   (i)  pour tout beta propre de taille d-1 et tous v, v' hors de dom(beta) :
#        sum_a L(beta + v:a) = sum_a L(beta + v':a)   (les extensions impropres valent 0) ;
#   (ii) sum_{alpha sur T0} L(alpha) = 1 pour un ensemble T0 fixé de d sommets.
# On cherche L invariante par un groupe H d'automorphismes (sommets x couleurs) ;
# c'est sans perte si la caractéristique p ne divise pas |H| (moyenne sur H).
#
# Usage : python3 -B dual_ns.py k r p d [groupe]   (p = 0 : calcul exact sur Q, en fractions)
#   groupe : 'plein' (diédral x S3), 'rot' (Z/n x Z/3, ordre impair, pour p = 2),
#            'f3' (diédral x <(12)>, ordre 4n, pour p = 3 quand 3 ne divise pas n)
import sys, itertools, time
from fractions import Fraction


def graph(k, r):
    n = 2 * k + 1
    V = [(v, i) for i in range(r + 1) for v in range(n)] + ['z']
    vid = {x: j for j, x in enumerate(V)}
    E = set()
    def add(a, b):
        E.add((min(vid[a], vid[b]), max(vid[a], vid[b])))
    for v in range(n):
        w = (v + 1) % n
        add((v, 0), (w, 0))
        for i in range(r):
            add((v, i), (w, i + 1)); add((w, i), (v, i + 1))
        add('z', (v, r))
    return V, vid, sorted(E)


def group(k, r, kind):
    n = 2 * k + 1
    V, vid, E = graph(k, r)
    vperms = []
    refl = kind in ('plein', 'f3')
    for s in range(n):
        for e in ((1, -1) if refl else (1,)):
            p = [0] * len(V)
            for x in V:
                if x == 'z':
                    p[vid[x]] = vid[x]
                else:
                    v, i = x
                    p[vid[x]] = vid[((e * v + s) % n, i)]
            vperms.append(p)
    if kind == 'plein':
        cperms = list(itertools.permutations(range(3)))
    elif kind == 'rot':
        cperms = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    elif kind == 'f3':
        cperms = [(0, 1, 2), (1, 0, 2)]
    elif kind == 'aucun':
        cperms = [(0, 1, 2)]; vperms = [list(range(len(V)))]
    else:
        raise ValueError(kind)
    return vperms, cperms


def solve(nv, E, vperms, cperms, p, d, verbose=True):
    t0 = time.time()
    adj = [set() for _ in range(nv)]
    for a, b in E:
        adj[a].add(b); adj[b].add(a)
    tables = []
    for vp in vperms:
        for cp in cperms:
            tables.append([vp[c // 3] * 3 + cp[c % 3] for c in range(3 * nv)])
    def canon(codes):
        return min(tuple(sorted(t[c] for c in codes)) for t in tables)
    def vcanon(T):
        return min(tuple(sorted(vp[v] for v in T)) for vp in vperms)
    # représentants des (d-1)-ensembles sous la partie « sommets » du groupe
    reps = set()
    for T in itertools.combinations(range(nv), d - 1):
        if vcanon(T) == T:
            reps.add(T)
    def colorings(T):
        T = list(T); out = []
        def rec(j, cur, col):
            if j == len(T):
                out.append(tuple(cur)); return
            v = T[j]
            for a in range(3):
                if all(col.get(u) != a for u in adj[v]):
                    col[v] = a; cur.append(v * 3 + a)
                    rec(j + 1, cur, col)
                    cur.pop(); del col[v]
        rec(0, [], {})
        return out
    betas = set()
    for T in reps:
        for b in colorings(T):
            betas.add(canon(b))
    if verbose:
        print(f'  niveau d-1 : {len(betas)} orbites de colorations partielles ({time.time()-t0:.1f} s)', flush=True)
    col_id = {}
    def cid(alpha):
        c = canon(alpha)
        if c not in col_id:
            col_id[c] = len(col_id)
        return col_id[c]
    pivots = {}
    nrows = 0
    allrows = []
    def reduce(row):
        while row:
            c = min(row)
            if c in pivots:
                f = row[c]
                for cc, vv in pivots[c].items():
                    x = row.get(cc, 0) - f * vv
                    if p: x %= p
                    if x: row[cc] = x
                    else: row.pop(cc, None)
            else:
                return row, c
        return row, None
    def insert(row):
        row, c = reduce(row)
        if c is None:
            return
        if p:
            inv = pow(row[c], p - 2, p)
            pivots[c] = {cc: (vv * inv) % p for cc, vv in row.items()}
        else:
            inv = Fraction(1) / row[c]
            pivots[c] = {cc: vv * inv for cc, vv in row.items()}
    for beta in betas:
        dom = {x // 3 for x in beta}
        colv = {x // 3: x % 3 for x in beta}
        marg = []
        for v in range(nv):
            if v in dom:
                continue
            m = {}
            for a in range(3):
                if any(colv.get(u) == a for u in adj[v]):
                    continue
                alpha = tuple(sorted(beta + (v * 3 + a,)))
                j = cid(alpha)
                m[j] = (m.get(j, 0) + 1) % p if p else m.get(j, 0) + 1
            marg.append({c: x for c, x in m.items() if x})
        m0 = marg[0]
        for m in marg[1:]:
            row = dict(m)
            for c, x in m0.items():
                y = row.get(c, 0) - x
                if p: y %= p
                if y: row[c] = y
                else: row.pop(c, None)
            if row:
                nrows += 1
                allrows.append(row)
    # normalisation sur T0 = {0, ..., d-1}
    N = {}
    for alpha in colorings(tuple(range(d))):
        j = cid(alpha)
        N[j] = (N.get(j, 0) + 1) % p if p else N.get(j, 0) + 1
    N = {c: x for c, x in N.items() if x}
    # renumérotation des colonnes par fréquence croissante (heuristique contre le remplissage)
    freq = [0] * len(col_id)
    for row in allrows:
        for c in row:
            freq[c] += 1
    newid = {c: i for i, c in enumerate(sorted(range(len(col_id)), key=lambda c: freq[c]))}
    allrows.sort(key=lambda row: min(newid[c] for c in row))
    for row in allrows:
        insert({newid[c]: x for c, x in row.items()})
    if verbose:
        print(f'  élimination terminée ({time.time()-t0:.1f} s)', flush=True)
    Nred, c = reduce({newid[c]: x for c, x in N.items()})
    refutable = (c is None)
    if verbose:
        print(f'  inconnues (orbites niveau d) : {len(col_id)}, équations : {nrows}, rang : {len(pivots)}, '
              f'durée {time.time()-t0:.1f} s', flush=True)
    return refutable, len(col_id), nrows, len(pivots), time.time() - t0


if __name__ == '__main__':
    k, r, p, d = map(int, sys.argv[1:5])
    kind = sys.argv[5] if len(sys.argv) > 5 else 'plein'
    V, vid, E = graph(k, r)
    vperms, cperms = group(k, r, kind)
    print(f'G_{{{k},{r}}} : {len(V)} sommets, {len(E)} arêtes ; p = {p}, d = {d}, groupe {kind} '
          f'(ordre {len(vperms)*len(cperms)})', flush=True)
    ref, nu, ne, rk, dt = solve(len(V), E, vperms, cperms, p, d)
    print(f'RÉSULTAT k={k} r={r} p={p} d={d} : ' + ('réfutation de degré <= d EXISTE' if ref else
          'aucune réfutation de degré d (famille d-cohérente trouvée)'), flush=True)
