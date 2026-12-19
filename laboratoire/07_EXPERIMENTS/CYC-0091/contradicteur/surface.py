"""CYC-0091, contradicteur (phase 7) : contrôles indépendants de la structure de surface et de ses usages.

Code neuf, bibliothèque standard seulement ; n'importe rien du rédacteur ni du cycle 87.
Le graphe est construit à partir de la définition de l'énoncé figé ; les faces sont celles du § 5.1
du brouillon (c'est l'objet de l'épreuve).

Parties :
  surface   faces = 4-cycles du graphe ; chaque arête dans exactement deux faces distinctes ; liens de
            sommets = un seul cycle ; chi = 1 ; arêtes cohérentes = n(2r-1) ; rang de d_2 sur F_2, F_3, F_5 ;
            dual G* simple, 4-régulier, connexe, conforme au § 5.3 ; familles Z (r+2 cycles) et diagonales.
  q1c       identité de la proposition 5.2 comme égalité de polynômes ; Phi(a,c) + Phi(c,a) = 2 X_a X_c.
  q1d       dimension de l'espace des (lambda, mu) qui rendent sum lambda f_Q + sum mu E1 constant, sur F_2, F_3, F_5.
  kprime    valeurs de K' sur les colorations propres de G[U] (graphe réel) ; ensemble attendu du lemme 4.2.
  homs      pli et marche du § 2 : homomorphismes, contrôlés arête par arête.
  aut       |Aut(G_{k,r})| par recherche exhaustive (lemme 7.1 : <= 2n pour k >= 2).
  export    écrit les arêtes de G*_{k,r} (construit à partir des faces) pour coupes.c.
Usage : python3 -B surface.py [parties...]
"""
import sys
import time
import itertools


# ------------------------------------------------------------------ graphe de l'énoncé
def graphe(k, r):
    n = 2 * k + 1
    V = [(v, i) for i in range(r + 1) for v in range(n)] + ['z']
    E = set()
    def add(a, b):
        E.add(frozenset((a, b)))
    for v in range(n):
        w = (v + 1) % n
        add((v, 0), (w, 0))
        for i in range(r):
            add((v, i), (w, i + 1))
            add((w, i), (v, i + 1))
        add('z', (v, r))
    return n, V, E


def faces(k, r):
    """Faces du § 5.1, avec leur sens de parcours."""
    n = 2 * k + 1
    S = lambda j, i: (j % n, i)
    F = {}
    for j in range(n):
        F[(0, j)] = (S(j - 1, 0), S(j, 1), S(j + 1, 0), S(j, 0))
        for i in range(1, r):
            F[(i, j)] = (S(j, i - 1), S(j - 1, i), S(j, i + 1), S(j + 1, i))
        F[(r, j)] = ('z', S(j - 1, r), S(j, r - 1), S(j + 1, r))
    # pour r = 1, B_j (i = 0) et T_j (i = r = 1) sont deux faces distinctes : clés (0, j) et (1, j)
    return F


def bords(cyc):
    return [(cyc[t], cyc[(t + 1) % 4]) for t in range(4)]


def rang_mod(rows, p):
    piv = {}
    rk = 0
    for row in rows:
        row = {c: v % p for c, v in row.items() if v % p}
        while row:
            l = min(row)
            if l not in piv:
                inv = pow(row[l], p - 2, p)
                piv[l] = {c: v * inv % p for c, v in row.items()}
                rk += 1
                break
            f = row[l]
            for c, x in piv[l].items():
                y = (row.get(c, 0) - f * x) % p
                if y:
                    row[c] = y
                else:
                    row.pop(c, None)
    return rk


def structure(k, r):
    n, V, E = graphe(k, r)
    F = faces(k, r)
    inc = {e: [] for e in E}
    for q, cyc in F.items():
        assert len(set(cyc)) == 4, ('face dégénérée', k, r, q)
        for (u, v) in bords(cyc):
            e = frozenset((u, v))
            assert e in E, ('pas une arête', k, r, q, u, v)
            inc[e].append((q, (u, v)))
    return n, V, E, F, inc


def partie_surface(kmax, rmax):
    print('[surface]')
    t0 = time.time()
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            n, V, E, F, inc = structure(k, r)
            deux = all(len(l) == 2 and l[0][0] != l[1][0] for l in inc.values())
            # liens
            liens = True
            for x in V:
                ax = [e for e in E if x in e]
                nb = {e: [] for e in ax}
                for q, cyc in F.items():
                    if x in cyc:
                        t = cyc.index(x)
                        e1 = frozenset((x, cyc[(t + 1) % 4]))
                        e2 = frozenset((x, cyc[(t - 1) % 4]))
                        nb[e1].append(e2)
                        nb[e2].append(e1)
                if any(len(l) != 2 for l in nb.values()):
                    liens = False
                    continue
                vus = {ax[0]}
                pile = [ax[0]]
                while pile:
                    c = pile.pop()
                    for d in nb[c]:
                        if d not in vus:
                            vus.add(d)
                            pile.append(d)
                if len(vus) != len(ax):
                    liens = False
            chi = len(V) - len(E) + len(F)
            coh = sum(1 for l in inc.values() if l[0][1] != l[1][1])
            # d_2 avec orientation de référence = sens de la première face
            Eid = {e: i for i, e in enumerate(sorted(E, key=str))}
            ref = {e: l[0][1] for e, l in inc.items()}
            rows = []
            for q, cyc in F.items():
                row = {}
                for (u, v) in bords(cyc):
                    e = frozenset((u, v))
                    row[Eid[e]] = row.get(Eid[e], 0) + (1 if ref[e] == (u, v) else -1)
                rows.append(row)
            ker = {p: len(F) - rang_mod(rows, p) for p in (2, 3, 5)}
            # dual
            Gs = {q: [] for q in F}
            for e, l in inc.items():
                a, b = l[0][0], l[1][0]
                Gs[a].append(b)
                Gs[b].append(a)
            simple = all(len(set(v)) == len(v) == 4 for v in Gs.values())
            vus = {next(iter(F))}
            pile = list(vus)
            while pile:
                c = pile.pop()
                for d in Gs[c]:
                    if d not in vus:
                        vus.add(d)
                        pile.append(d)
            connexe = len(vus) == len(F)
            motif = True
            for (i, j), vois in Gs.items():
                att = []
                att += [(0, (j + 1) % n), (0, (j - 1) % n)] if i == 0 else [(i - 1, (j + 1) % n), (i - 1, (j - 1) % n)]
                att += [(r, (j + 2) % n), (r, (j - 2) % n)] if i == r else [(i + 1, (j + 1) % n), (i + 1, (j - 1) % n)]
                if sorted(vois) != sorted(att):
                    motif = False
            # familles : classes d'arêtes de G -> arêtes de G*
            def de(e):
                l = inc[e]
                return frozenset((l[0][0], l[1][0]))
            H0 = [de(e) for e in E if all(x != 'z' and x[1] == 0 for x in e)]
            Hr = [de(e) for e in E if 'z' in e]
            Zs = [[de(e) for e in E if 'z' not in e and sorted(x[1] for x in e) == [i, i + 1]] for i in range(r)]
            fam = [H0, Hr] + Zs
            def cycle_unique(aretes):
                deg = {}
                for a in aretes:
                    for x in a:
                        deg[x] = deg.get(x, 0) + 1
                if any(d != 2 for d in deg.values()):
                    return False
                adj = {}
                for a in aretes:
                    x, y = tuple(a)
                    adj.setdefault(x, []).append(y)
                    adj.setdefault(y, []).append(x)
                s0 = next(iter(adj))
                vu = {s0}
                pl = [s0]
                while pl:
                    c = pl.pop()
                    for d in adj[c]:
                        if d not in vu:
                            vu.add(d)
                            pl.append(d)
                return len(vu) == len(adj)
            toutes = [a for c in fam for a in c]
            fam_ok = (len(fam) == r + 2 and all(cycle_unique(c) for c in fam)
                      and len(toutes) == len(set(toutes)) == len(E))
            # diagonales
            diag = []
            for j in range(n):
                for sg in (1, -1):
                    som = [(i, (j + sg * i) % n) for i in range(r + 1)]
                    diag.append((som, [frozenset((som[i], som[i + 1])) for i in range(r)]))
            aretes_Gs = {de(e) for e in E}
            dt = [a for _, c in diag for a in c]
            inter = {de(e) for e in E if 'z' not in e and not all(x[1] == 0 for x in e)}
            diag_ok = (len(dt) == len(set(dt)) and set(dt) == inter and set(dt) <= aretes_Gs)
            cpt = {q: 0 for q in F}
            for som, _ in diag:
                for q in som:
                    cpt[q] += 1
            diag_ok = diag_ok and all(v == 2 for v in cpt.values())
            sommets_fam = [{x for a in c for x in a} for c in fam]
            diag_ok = diag_ok and all(set(som) & sf for som, _ in diag for sf in sommets_fam)
            ok = (deux and liens and chi == 1 and coh == n * (2 * r - 1) and ker == {2: 1, 3: 0, 5: 0}
                  and simple and connexe and motif and fam_ok and diag_ok)
            print(f'  k={k} r={r} V={len(V)} E={len(E)} F={len(F)} chi={chi} deux_faces={deux} liens={liens} '
                  f'coh={coh}/{n*(2*r-1)} ker_d2(F2,F3,F5)={ker[2]},{ker[3]},{ker[5]} G*: simple4reg={simple} '
                  f'connexe={connexe} motif={motif} Z={fam_ok} diag={diag_ok} -> {"OK" if ok else "ECHEC"}')
            assert ok
    print(f'  [{time.time() - t0:.1f} s]')


# ------------------------------------------------------------------ polynômes (dictionnaires)
def X(u, a):
    return (u, a % 3)


def mono(*xs):
    return tuple(sorted(xs, key=str))


def padd(p, q, c=1):
    out = dict(p)
    for m, x in q.items():
        y = out.get(m, 0) + c * x
        if y:
            out[m] = y
        else:
            out.pop(m, None)
    return out


def pmul(p, q):
    out = {}
    for m1, x1 in p.items():
        for m2, x2 in q.items():
            m = tuple(sorted(m1 + m2, key=str))
            y = out.get(m, 0) + x1 * x2
            if y:
                out[m] = y
            else:
                out.pop(m, None)
    return out


def sig(u, v):
    return {mono(X(u, a), X(v, a + 1)): 1 for a in range(3)}


def Phi(u, w):
    p = {}
    for a in range(3):
        p = padd(p, {mono(X(u, a), X(w, a)): 1})
        p = padd(p, {mono(X(u, a), X(w, a + 2)): 2})
    return p


def Xs(u):
    return {mono(X(u, a)): 1 for a in range(3)}


def partie_q1c(cas):
    print('[q1c]')
    a, c = 'a', 'c'
    lhs = padd(Phi(a, c), Phi(c, a))
    rhs = {m: 2 * x for m, x in pmul(Xs(a), Xs(c)).items()}
    print(f'  Phi(a,c) + Phi(c,a) = 2 X_a X_c : {lhs == rhs}')
    assert lhs == rhs
    for (k, r) in cas:
        n, V, E, F, inc = structure(k, r)
        L = {}
        for cyc in F.values():
            for (u, v) in bords(cyc):
                L = padd(L, sig(u, v))
            L = padd(L, {(): -2})
        R = {(): n * (2 * r - 1) - 2 * n * (r + 1)}
        for e, l in inc.items():
            (q1, d1), (q2, d2) = l
            if d1 != d2:   # cohérente : on retranche E1(e)
                u, v = d1
                L = padd(L, padd(padd(sig(u, v), sig(v, u)), {(): -1}), -1)
            else:
                u, v = d1
                R = padd(R, sig(u, v), 2)
        ok = L == R
        print(f'  G_{{{k},{r}}} : sum f_Q - sum_coh E1 = n(2r-1) + 2(sum_incoh sigma - n(r+1)) : {ok} ; '
              f'constante = {R.get((), 0)} ; mod 2 = 1 : {all(x % 2 == 0 for m, x in R.items() if m) and R[()] % 2 == 1}')
        assert ok


def partie_q1d(cas):
    print('[q1d]')
    for (k, r) in cas:
        n, V, E, F, inc = structure(k, r)
        faces_l = list(F)
        aretes_l = sorted(E, key=str)
        # colonnes : lambda_Q puis mu_e ; lignes : monômes non constants
        cols = []
        for q in faces_l:
            p = {}
            for (u, v) in bords(F[q]):
                p = padd(p, sig(u, v))
            cols.append(p)
        for e in aretes_l:
            u, v = tuple(e)
            cols.append(padd(sig(u, v), sig(v, u)))
        monos = sorted({m for p in cols for m in p if m}, key=str)
        mid = {m: i for i, m in enumerate(monos)}
        # rang de la matrice (colonnes = variables) : on travaille sur les colonnes comme lignes
        res = {}
        for p in (2, 3, 5):
            rows = [{mid[m]: x for m, x in col.items() if m} for col in cols]
            rk = rang_mod(rows, p)
            res[p] = len(cols) - rk
        print(f'  G_{{{k},{r}}} : dim {{(lambda, mu) : combinaison constante}} sur F2, F3, F5 = {res[2]}, {res[3]}, {res[5]}')
        assert res == {2: 1, 3: 0, 5: 0}


def partie_kprime(kmax):
    print('[kprime]')
    for k in range(1, kmax + 1):
        n, V, E, F, inc = structure(k, 1)
        v = [(j % n, 0) for j in range(n + 1)]
        U = [v[0], v[1]] + [v[2 * i + 1] for i in range(1, k)]
        U = list(dict.fromkeys(U))
        aretes_U = [e for e in E if all(x in U for x in e)]
        def rho(cu, cv):
            return 1 if cv == (cu + 1) % 3 else (-1 if cu == (cv + 1) % 3 else 0)
        vals = set()
        for ch in itertools.product(range(3), repeat=len(U)):
            col = dict(zip(U, ch))
            if any(col[x] == col[y] for x, y in (tuple(e) for e in aretes_U)):
                continue
            K = rho(col[v[0]], col[v[1]]) - 2 * sum(rho(col[v[2 * i - 1]], col[v[(2 * i + 1) % n]]) for i in range(1, k + 1))
            vals.add(K)
        att = {x for x in range(-(2 * k + 1), 2 * k + 2) if x % 3 == 0 and x % 2 != 0}
        if k == 1:
            att = {-3, 3}
        print(f'  k={k} : |U|={len(U)} arêtes de G[U] = {len(aretes_U)} ; valeurs = {sorted(vals)} ; '
              f'= multiples impairs de 3, |.| <= 2k+1 : {vals == att}')
        assert vals == att


def partie_homs(kmax, rmax):
    print('[homs]')
    nb = 0
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            n, V, E, F, inc = structure(k, r)
            for kp in range(1, k + 1):
                n2, V2, E2, _, _ = structure(kp, r)
                def f(v):
                    if v <= 2 * kp:
                        return v
                    return 2 * kp if (v - 2 * kp) % 2 == 0 else 2 * kp - 1
                phi = lambda x: 'z' if x == 'z' else (f(x[0]), x[1])
                assert all(frozenset((phi(a), phi(b))) in E2 for a, b in (tuple(e) for e in E)), ('pli', k, r, kp)
                nb += 1
            if r >= 3:
                n2, V2, E2, _, _ = structure(k, r - 2)
                def g(x):
                    if x == 'z':
                        return 'z'
                    v, i = x
                    return (v, i if i <= r - 2 else (r - 3 if i == r - 1 else r - 2))
                assert all(frozenset((g(a), g(b))) in E2 for a, b in (tuple(e) for e in E)), ('marche', k, r)
                nb += 1
    print(f'  {nb} applications contrôlées arête par arête : toutes des homomorphismes')


def automorphismes(V, E):
    adj = {x: set() for x in V}
    for e in E:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    # ordre BFS depuis un sommet de degré maximal ; recherche avec contrôle d'adjacence
    ordre = []
    vu = set()
    for s0 in sorted(V, key=lambda x: -len(adj[x])):
        if s0 in vu:
            continue
        vu.add(s0)
        file = [s0]
        while file:
            c = file.pop(0)
            ordre.append(c)
            for d in sorted(adj[c], key=str):
                if d not in vu:
                    vu.add(d)
                    file.append(d)
    deg = {x: len(adj[x]) for x in V}
    compte = 0
    img = {}
    used = set()
    def rec(t):
        nonlocal compte
        if t == len(ordre):
            compte += 1
            return
        x = ordre[t]
        cand = V
        # candidats : voisins de l'image d'un voisin déjà placé
        placés = [y for y in adj[x] if y in img]
        if placés:
            cand = adj[img[placés[0]]]
        for y in cand:
            if y in used or deg[y] != deg[x]:
                continue
            if all((img[w] in adj[y]) == (w in adj[x]) for w in img):
                img[x] = y
                used.add(y)
                rec(t + 1)
                del img[x]
                used.discard(y)
    rec(0)
    return compte


def partie_aut(cas):
    print('[aut]')
    for (k, r) in cas:
        n, V, E = graphe(k, r)
        t0 = time.time()
        a = automorphismes(V, E)
        print(f'  G_{{{k},{r}}} : |Aut| = {a} (2n = {2*n}) [{time.time()-t0:.1f} s]')
        if k >= 2:
            assert a <= 2 * n


def partie_export(cas, dossier):
    for (k, r) in cas:
        n, V, E, F, inc = structure(k, r)
        idx = {q: i for i, q in enumerate(sorted(F))}
        with open(f'{dossier}/dual_{k}_{r}.txt', 'w') as fh:
            fh.write(f'{k} {r} {len(F)} {len(E)}\n')
            for e, l in inc.items():
                fh.write(f'{idx[l[0][0]]} {idx[l[1][0]]}\n')


if __name__ == '__main__':
    parts = sys.argv[1:] or ['surface', 'q1c', 'q1d', 'kprime', 'homs', 'aut']
    T = time.time()
    if 'surface' in parts:
        partie_surface(10, 10)
    if 'q1c' in parts:
        partie_q1c([(1, 1), (1, 4), (2, 1), (2, 2), (3, 2), (4, 3), (5, 5), (6, 2)])
    if 'q1d' in parts:
        partie_q1d([(1, 1), (2, 1), (2, 2), (3, 3), (4, 3)])
    if 'kprime' in parts:
        partie_kprime(9)
    if 'homs' in parts:
        partie_homs(6, 7)
    if 'aut' in parts:
        partie_aut([(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2), (4, 3), (3, 4)])
    if 'export' in parts:
        import os
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'duaux')
        os.makedirs(d, exist_ok=True)
        cas = [(k, r) for k in range(1, 8) for r in range(1, 10) if (2 * k + 1) * (r + 1) <= 30]
        partie_export(cas, d)
        print(f'[export] {len(cas)} duaux écrits dans {d}')
    print(f'tout vrai [{time.time() - T:.1f} s]')
