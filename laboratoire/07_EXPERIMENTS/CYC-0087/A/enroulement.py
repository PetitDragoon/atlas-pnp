# CYC-0087, explorateur A : contrôles des identités d'enroulement sur G_{k,r}.
#  (a) la famille F de 4-cycles couvre chaque arête deux fois ;
#  (b) nombre d'arêtes parcourues en sens opposés = (2k+1)(2r-1) (formule du rapport) ;
#  (c) identité sur F_2 : 1 = sum_F S(F) + sum_{opp} (s(e)+s(ebar)+1), égalité de polynômes ;
#  (d) identité sur Z : sum_{F base} W(F) - sum_{F autres} W(F) = 2 W(C0 parcouru à rebours) ;
#  (e) rang sur Q de l'application bord des faces = |F| = |E| - |V| + 1 (noyau nul) ;
#  (f) pour le cycle impair court par z (longueur 2r+3) : plus petit N avec N*C dans l'image entière
#      du bord (recherche de a rationnel puis dénominateur).
# Usage : python3 -B enroulement.py
import sys
from fractions import Fraction
sys.path.insert(0, '.')


def graph_faces(k, r):
    n = 2 * k + 1
    V = [(v, i) for i in range(r + 1) for v in range(n)] + ['z']
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset([(v, 0), (w, 0)]))
        for i in range(r):
            E.add(frozenset([(v, i), (w, i + 1)])); E.add(frozenset([(w, i), (v, i + 1)]))
        E.add(frozenset(['z', (v, r)]))
    F = []
    for m in range(n):
        F.append(('B', [(m, 0), ((m + 1) % n, 1), ((m + 2) % n, 0), ((m + 1) % n, 0)]))
    for i in range(r - 1):
        for m in range(n):
            F.append(('L', [(m, i + 1), ((m + 1) % n, i), ((m + 2) % n, i + 1), ((m + 1) % n, i + 2)]))
    for m in range(n):
        F.append(('T', [(m, r - 1), ((m + 1) % n, r), 'z', ((m - 1) % n, r)]))
    return V, E, F


def arcs(cyc):
    return list(zip(cyc, cyc[1:] + cyc[:1]))


def check(k, r):
    n = 2 * k + 1
    V, E, F = graph_faces(k, r)
    vid = {x: j for j, x in enumerate(V)}
    cnt, dirs = {}, {}
    for _, f in F:
        assert len(set(f)) == 4
        for a, b in arcs(f):
            e = frozenset([a, b]); assert e in E
            cnt[e] = cnt.get(e, 0) + 1; dirs.setdefault(e, []).append((a, b))
    assert set(cnt) == E and all(c == 2 for c in cnt.values())
    opp = sum(1 for d in dirs.values() if d[0] != d[1])
    assert opp == n * (2 * r - 1), (opp, n * (2 * r - 1))
    # (c) F_2 : monômes x_{u,a} x_{v,b} codés (vid, a, vid, b) triés
    def s(u, v):
        return [tuple(sorted([(vid[u], a), (vid[v], (a + 1) % 3)])) for a in range(3)]
    acc = {}
    def addp(p):
        for t in p: acc[t] = acc.get(t, 0) ^ 1
    for _, f in F:
        for a, b in arcs(f): addp(s(a, b))
    for d in dirs.values():
        if d[0] != d[1]:
            a, b = d[0]; addp(s(a, b)); addp(s(b, a)); addp([()])
    assert sorted(t for t, c in acc.items() if c) == [()]
    # (d) sur Z : w(u,v) = s(u,v) - s(v,u)
    accz = {}
    def addw(u, v, c):
        for t in s(u, v): accz[t] = accz.get(t, 0) + c
        for t in s(v, u): accz[t] = accz.get(t, 0) - c
    for kind, f in F:
        sg = 1 if kind == 'B' else -1
        for a, b in arcs(f): addw(a, b, sg)
    for m in range(n):  # moins 2 W(C0 à rebours) : arcs (m+1,0) -> (m,0)
        addw(((m + 1) % n, 0), (m, 0), -2)
    assert all(c == 0 for c in accz.values())
    # (e) rang de la matrice faces x arêtes (orientée) sur Q
    elist = sorted(E, key=lambda e: sorted(map(str, e)))
    eidx = {e: j for j, e in enumerate(elist)}
    ref = {e: tuple(sorted(e, key=str)) for e in elist}
    def bvec(cyc):
        vec = {}
        for a, b in arcs(cyc):
            e = frozenset([a, b]); sg = 1 if (a, b) == ref[e] else -1
            vec[eidx[e]] = vec.get(eidx[e], 0) + sg
        return {j: x for j, x in vec.items() if x}
    rows = [bvec(f) for _, f in F]
    rank, piv = rank_q(rows)
    assert rank == len(F) == len(E) - len(V) + 1, (rank, len(F), len(E) - len(V) + 1)
    # (f) cycle court par z : z, (0,r), puis descente alternée 0/1, arête (0,0)-(1,0), remontée alternée
    path = []
    for i in range(r, -1, -1):
        path.append((0 if (r - i) % 2 == 0 else 1, i))
    up = []
    for i in range(0, r + 1):
        up.append((1 if path[r - i][0] == 0 else 0, i))
    cyc = ['z'] + path + up
    assert len(cyc) == 2 * r + 3 and len(set(cyc)) == len(cyc)
    for a, b in arcs(cyc):
        assert frozenset([a, b]) in E, (a, b)
    N = min_multiple(rows, bvec(cyc), len(E))
    return opp, len(F), N


def rank_q(rows):
    piv = {}
    for row in rows:
        row = {c: Fraction(x) for c, x in row.items()}
        while row:
            c = min(row)
            if c in piv:
                f = row[c]
                for cc, vv in piv[c].items():
                    y = row.get(cc, 0) - f * vv
                    if y: row[cc] = y
                    else: row.pop(cc, None)
            else:
                piv[c] = {cc: vv / row[c] for cc, vv in row.items()}
                break
    return len(piv), piv


def min_multiple(rows, target, ne):
    # résout sum a_F rows[F] = target sur Q (élimination sur la transposée), puis N = ppcm des dénominateurs
    nF = len(rows)
    # système : pour chaque arête j, sum_F a_F rows[F][j] = target[j]
    eqs = []
    for j in range(ne):
        eq = {F: Fraction(rows[F][j]) for F in range(nF) if j in rows[F]}
        eqs.append((eq, Fraction(target.get(j, 0))))
    piv = {}
    for eq, b in eqs:
        eq = dict(eq)
        while eq:
            c = min(eq)
            if c in piv:
                pe, pb = piv[c]; f = eq[c]
                for cc, vv in pe.items():
                    y = eq.get(cc, 0) - f * vv
                    if y: eq[cc] = y
                    else: eq.pop(cc, None)
                b -= f * pb
            else:
                inv = 1 / eq[c]
                piv[c] = ({cc: vv * inv for cc, vv in eq.items()}, b * inv)
                break
        else:
            assert b == 0, 'pas dans l image rationnelle'
    # remontée
    sol = {}
    for c in sorted(piv, reverse=True):
        pe, pb = piv[c]
        sol[c] = pb - sum(vv * sol.get(cc, 0) for cc, vv in pe.items() if cc != c)
    from math import lcm
    N = 1
    for x in sol.values():
        N = lcm(N, x.denominator)
    return N


if __name__ == '__main__':
    for k in range(1, 6):
        for r in range(1, 6):
            opp, nf, N = check(k, r)
            print(f'k={k} r={r} : faces {nf}, arêtes opposées {opp} = (2k+1)(2r-1), identités F2 et Z vérifiées, '
                  f'rang = |F| ; cycle par z de longueur {2*r+3} : N = {N}')
