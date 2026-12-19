"""CYC-0091, rédacteur (phase 6) : contrôles finis des énoncés du brouillon DRAFTS/CYC-0091.md.

Bibliothèque standard seulement. Importe, en lecture seule, les outils du rédacteur du cycle 87
(07_EXPERIMENTS/CYC-0087/redacteur/outils.py et certificat_lean.py), relus avant usage.
Codage : sommet (v, i) -> i*n + v, z -> (r+1)*n ; couleurs 0, 1, 2 ; x_{u,a} -> 3u + a ;
s(u, v) = sum_a x_{u,a} x_{v,a+1} (pas montant u -> v).

Parties (toutes vérifient par développement exact, sans réduction implicite) :
  [surface]   faces F_{i,j} (i = 0 : B_j ; 1 <= i <= r-1 : D_{i,j} ; i = r : T_j) : arêtes, chaque arête
              dans deux faces distinctes, liens des sommets = un cycle, V - E + F = 1, arêtes cohérentes
              = n(2r - 1), noyau de d_2 sur F_2, F_3, F_5 ; structure du dual G* ; familles
              de diagonales et de cycles horizontaux (lemme de coupe).
  [face]      f_Q = E2(a,b,c) + E2(c,d,a) + 2(sum_al x_{a,al} S_c + S_a) : certificat entier de degré 3.
  [contraction] S(C_0) - K' = somme des Ch, valeurs de K' ; réfutation complète de degré k + 4
              (point par point sur K', k + 1 sommets), développée et égale à 1.
  [tseitin]   charges, parité totale, tiré en arrière de la contrainte de parité : nul sur les
              colorations propres de la face, certificat local de degré <= 8 ; sigma^2 - sigma en degré 4.
  [local]     lemme de complétude locale (codage booléen) : certificat construit et vérifié.
Usage : python3 -B verif_redacteur.py [parties...]   (par défaut : toutes)
"""
import sys
import os
import time
import itertools
from fractions import Fraction

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', 'CYC-0087', 'redacteur'))
from outils import (var, mono, padd, pmul, deg, ax_S, ax_A, ax_U, ax_B, s, rho, Graphe)  # noqa: E402
from certificat_lean import termes_E1, termes_E2, certificat  # noqa: E402


# ---------------------------------------------------------------- polynômes, termes
def acc_add(acc, p, c=1):
    for m, x in p.items():
        y = acc.get(m, 0) + c * x
        if y:
            acc[m] = y
        else:
            acc.pop(m, None)


def poly_t(t):
    """terme (c, m, (etiq, u, v, a, b)) -> polynôme ; etiq 0 = S_u, 1 = A_{uv,a}, 2 = U_{u,a,b}, 3 = B_{u,a}."""
    c, m, (e, u, v, a, b) = t
    p = {(): c}
    for (w, col) in m:
        p = pmul(p, {mono(var(w, col)): 1})
    ax = ax_S(u) if e == 0 else ax_A(u, v, a) if e == 1 else ax_U(u, a, b) if e == 2 else ax_B(u, a)
    return pmul(p, ax)


def somme(T):
    acc = {}
    for t in T:
        acc_add(acc, poly_t(t))
    return acc


def deg_terme(t):
    c, m, (e, u, v, a, b) = t
    return len(m) + (1 if e == 0 else 2)


def echelle(T, c):
    return [(c * x, m, e) for (x, m, e) in T]


def fois(T, mlist):
    return [(x, list(m) + list(mlist), e) for (x, m, e) in T]


# ---------------------------------------------------------------- réduction d'un monôme (lemme 0, U, A)
def reduire(mon, adj):
    """mon : tuple de variables. Renvoie (termes, reste) avec mon = somme(termes) + reste,
    reste = None (mon dans l'idéal) ou un monôme multilinéaire, coloration partielle propre."""
    T = []
    cur = list(mon)
    while True:
        vu = {}
        rep = None
        for x in cur:
            if x in vu:
                rep = x
                break
            vu[x] = 1
        if rep is None:
            break
        rest = list(cur)
        rest.remove(rep)
        rest.remove(rep)
        T.append((1, [(y // 3, y % 3) for y in rest], (3, rep // 3, 0, rep % 3, 0)))
        cur = rest + [rep]
    col = {}
    for x in cur:
        u, a = x // 3, x % 3
        if u in col:
            rest = list(cur)
            rest.remove(x)
            rest.remove(3 * u + col[u])
            T.append((1, [(y // 3, y % 3) for y in rest], (2, u, 0, col[u], a)))
            return T, None
        col[u] = a
    for u, a in col.items():
        for w in adj.get(u, ()):
            if col.get(w) == a:
                rest = list(cur)
                rest.remove(3 * u + a)
                rest.remove(3 * w + a)
                T.append((1, [(y // 3, y % 3) for y in rest], (1, u, w, a, 0)))
                return T, None
    return T, tuple(sorted(cur))


def cert_local(f, U, adj):
    """Lemme de complétude locale (codage booléen) : f nul sur les colorations propres de U
    => f = somme de termes de degré <= max(deg f, |U|). Renvoie les termes."""
    T = []
    part = {}
    for m, c in f.items():
        Tm, reste = reduire(m, adj)
        T += echelle(Tm, c)
        if reste is not None:
            part[reste] = part.get(reste, 0) + c
    plein = {}
    for alpha, c in part.items():
        if not c:
            continue
        dom = {x // 3 for x in alpha}
        manq = [w for w in U if w not in dom]
        al = [(x // 3, x % 3) for x in alpha]
        # x_alpha = x_alpha * prod X - sum_j x_alpha (prod_{i<j} X_{w_i}) S_{w_j}
        for j, wj in enumerate(manq):
            for ch in itertools.product(range(3), repeat=j):
                T.append((-c, al + list(zip(manq[:j], ch)), (0, wj, 0, 0, 0)))
        for ch in itertools.product(range(3), repeat=len(manq)):
            beta = al + list(zip(manq, ch))
            colb = dict(beta)
            bad = None
            for u, a in colb.items():
                for w in adj.get(u, ()):
                    if colb.get(w) == a:
                        bad = (u, w, a)
                        break
                if bad:
                    break
            if bad:
                u, w, a = bad
                rest = [(y, b) for (y, b) in beta if y not in (u, w)]
                T.append((c, rest, (1, u, w, a, 0)))
            else:
                key = tuple(sorted(colb.items()))
                plein[key] = plein.get(key, 0) + c
    assert all(v == 0 for v in plein.values()), "f ne s'annule pas sur une coloration propre"
    return T


def adjacence(E, U=None):
    adj = {}
    for e in E:
        u, v = tuple(e)
        if U is None or (u in U and v in U):
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)
    return adj


# ---------------------------------------------------------------- surface
def faces(k, r):
    n = 2 * k + 1
    G = Graphe(n, r)
    S = G.som
    F = {}
    for j in range(n):
        F[(0, j)] = (S(j - 1, 0), S(j, 1), S(j + 1, 0), S(j, 0)) if r >= 1 else None
        for i in range(1, r):
            F[(i, j)] = (S(j, i - 1), S(j - 1, i), S(j, i + 1), S(j + 1, i))
        F[(r, j)] = (G.z, S(j - 1, r), S(j, r - 1), S(j + 1, r))
    if r == 0:
        raise ValueError
    return G, F


def rang_mod(lignes, p):
    piv = {}
    rk = 0
    for row in lignes:
        row = {c: v % p for c, v in row.items() if v % p}
        while row:
            l = max(row)
            if l not in piv:
                piv[l] = row
                rk += 1
                break
            pr = piv[l]
            f = row[l] * pow(pr[l], p - 2, p) % p
            for c, x in pr.items():
                y = (row.get(c, 0) - f * x) % p
                if y:
                    row[c] = y
                else:
                    row.pop(c)
    return rk


def partie_surface(kmax, rmax):
    print("[surface]")
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            n = 2 * k + 1
            G, F = faces(k, r)
            E = sorted(tuple(sorted(e)) for e in G.E)
            eid = {e: i for i, e in enumerate(E)}
            inc = {e: [] for e in E}
            for q, cyc in F.items():
                assert len(set(cyc)) == 4
                for t in range(4):
                    u, v = cyc[t], cyc[(t + 1) % 4]
                    assert G.adj(u, v), (k, r, q)
                    inc[tuple(sorted((u, v)))].append((q, (u, v)))
            deux = all(len(l) == 2 and l[0][0] != l[1][0] for l in inc.values())
            # liens
            liens_ok = True
            for x in range(G.N):
                aretes_x = [e for e in E if x in e]
                nb = {e: [] for e in aretes_x}
                for q, cyc in F.items():
                    if x in cyc:
                        t = cyc.index(x)
                        e1 = tuple(sorted((x, cyc[(t + 1) % 4])))
                        e2 = tuple(sorted((x, cyc[(t - 1) % 4])))
                        nb[e1].append(e2)
                        nb[e2].append(e1)
                if any(len(l) != 2 for l in nb.values()):
                    liens_ok = False
                    continue
                dep = aretes_x[0]
                prec, cur, long = None, dep, 0
                while True:
                    nxt = nb[cur][0] if nb[cur][0] != prec else nb[cur][1]
                    prec, cur = cur, nxt
                    long += 1
                    if cur == dep:
                        break
                if long != len(aretes_x):
                    liens_ok = False
            chi = G.N - len(E) + len(F)
            # orientation de référence = sens de la première face ; charges ; cohérence
            ref = {}
            charge = {q: 0 for q in F}
            coh = 0
            for e, l in inc.items():
                (q1, d1), (q2, d2) = l
                ref[e] = d1
                if d2 != d1:
                    charge[q2] += 1
                    coh += 1
            # noyau de d_2
            lignes = []
            for q, cyc in F.items():
                row = {}
                for t in range(4):
                    u, v = cyc[t], cyc[(t + 1) % 4]
                    e = tuple(sorted((u, v)))
                    row[eid[e]] = row.get(eid[e], 0) + (1 if ref[e] == (u, v) else -1)
                lignes.append(row)
            noy = {p: len(F) - rang_mod(lignes, p) for p in (2, 3, 5)}
            # dual G*
            Gs = {}
            for e, l in inc.items():
                a, b = l[0][0], l[1][0]
                Gs.setdefault(a, []).append(b)
                Gs.setdefault(b, []).append(a)
            motif = True
            for (i, j), voisins in Gs.items():
                attendu = []
                if i == 0:
                    attendu += [(0, (j + 1) % n), (0, (j - 1) % n)]
                else:
                    attendu += [(i - 1, (j + 1) % n), (i - 1, (j - 1) % n)]
                if i == r:
                    attendu += [(r, (j + 2) % n), (r, (j - 2) % n)]
                else:
                    attendu += [(i + 1, (j + 1) % n), (i + 1, (j - 1) % n)]
                if sorted(voisins) != sorted(attendu):
                    motif = False
            # familles du lemme de coupe : diagonales (2n) et cycles horizontaux (r + 2)
            def ar(a, b):
                return frozenset((a, b))
            diag = []
            for j in range(n):
                for sg in (1, -1):
                    diag.append([ar((i, (j + sg * i) % n), (i + 1, (j + sg * (i + 1)) % n)) for i in range(r)])
            hor = [[ar((0, j), (0, (j + 1) % n)) for j in range(n)], [ar((r, j), (r, (j + 2) % n)) for j in range(n)]]
            for i in range(r):
                hor.append([ar((i + (t % 2), t % n), (i + ((t + 1) % 2), (t + 1) % n)) for t in range(2 * n)])
            aretes_Gs = {ar(l[0][0], l[1][0]) for l in inc.values()}
            fam_ok = True
            for fam in (diag, hor):
                tout = [e for c in fam for e in c]
                if len(tout) != len(set(tout)) or not set(tout) <= aretes_Gs:
                    fam_ok = False
            # chaque sommet sur exactement 2 diagonales et 2 cycles horizontaux ; diag. rencontre chaque niveau
            for fam in (diag, hor):
                cpt = {q: 0 for q in F}
                for c in fam:
                    for q in {x for e in c for x in e}:
                        cpt[q] += 1
                if any(v != 2 for v in cpt.values()):
                    fam_ok = False
            print(f"k={k} r={r} V={G.N} E={len(E)} F={len(F)} chi={chi} deux_faces={deux} liens={liens_ok} "
                  f"coherentes={coh} (n(2r-1)={n*(2*r-1)}) charge_totale_impaire={sum(charge.values()) % 2 == 1} "
                  f"dim_ker_d2 F2,F3,F5={noy[2]},{noy[3]},{noy[5]} dual_motif={motif} familles={fam_ok}")
            assert deux and liens_ok and chi == 1 and coh == n * (2 * r - 1) and motif and fam_ok
            assert noy == {2: 1, 3: 0, 5: 0}


# ---------------------------------------------------------------- identité de face
def partie_face():
    print("[face]")
    a, b, c, d = 0, 1, 2, 3
    fQ = {}
    for (u, v) in ((a, b), (b, c), (c, d), (d, a)):
        acc_add(fQ, s(u, v))
    acc_add(fQ, {(): -2})
    T = termes_E2(a, b, c) + termes_E2(c, d, a)
    T += [(2, [(a, al)], (0, c, 0, 0, 0)) for al in range(3)] + [(2, [], (0, a, 0, 0, 0))]
    ok = somme(T) == fQ and max(deg_terme(t) for t in T) <= 3 and all(isinstance(t[0], int) for t in T)
    # S(dQ) = f_Q - f_{Q renversé}
    fR = {}
    for (u, v) in ((a, d), (d, c), (c, b), (b, a)):
        acc_add(fR, s(u, v))
    acc_add(fR, {(): -2})
    SQ = {}
    for (u, v) in ((a, b), (b, c), (c, d), (d, a)):
        acc_add(SQ, rho(u, v))
    TR = termes_E2(a, d, c) + termes_E2(c, b, a)
    TR += [(2, [(a, al)], (0, c, 0, 0, 0)) for al in range(3)] + [(2, [], (0, a, 0, 0, 0))]
    ok2 = somme(T) == fQ and somme(TR) == fR and padd(fQ, fR, -1) == SQ
    print(f"f_Q = E2(a,b,c) + E2(c,d,a) + 2(X_a X_c - 1) : certificat entier de degré 3 : {ok} ; "
          f"S(dQ) = f_Q - f_(Q renversé) dans I_3^Z : {ok2} ; {len(T)} termes")
    assert ok and ok2
    # f_Q sur F_2 : somme des f_Q = n(2r-1) + somme E1 coherentes + 2(...) ; contrôle sur G_{k,r}
    for (k, r) in ((1, 1), (2, 1), (2, 2), (3, 2), (4, 3)):
        G, F = faces(k, r)
        tot = {}
        for cyc in F.values():
            for t in range(4):
                acc_add(tot, s(cyc[t], cyc[(t + 1) % 4]))
            acc_add(tot, {(): -2})
        # retrancher les E1 des arêtes cohérentes, réduire mod 2
        inc = {}
        for cyc in F.values():
            for t in range(4):
                u, v = cyc[t], cyc[(t + 1) % 4]
                inc.setdefault(frozenset((u, v)), []).append((u, v))
        for e, l in inc.items():
            if l[0] != l[1]:
                u, v = l[0]
                acc_add(tot, padd(padd(s(u, v), s(v, u)), {(): -1}), -1)
        mod2 = {m: x % 2 for m, x in tot.items() if x % 2}
        print(f"  G_{{{k},{r}}} : somme_Q f_Q - somme_coh E1 = {{1 mod 2}} : {mod2 == {(): 1}}")
        assert mod2 == {(): 1}


# ---------------------------------------------------------------- contraction de C_0, réfutation k + 4
def termes_Ch(a, b, c):
    T = echelle(termes_E2(a, b, c), 2) + echelle(termes_E1(a, b), -1) + echelle(termes_E1(b, c), -1)
    T += [(2, [(a, al)], (0, c, 0, 0, 0)) for al in range(3)] + [(2, [], (0, a, 0, 0, 0))]
    return T


def Kprime(G, k):
    v = [G.som(j, 0) for j in range(2 * k + 1)] + [G.som(0, 0)]
    K = dict(rho(v[0], v[1]))
    for i in range(1, k + 1):
        acc_add(K, rho(v[2 * i - 1], v[2 * i + 1]), -2)
    U = [v[0], v[1]] + [v[2 * i + 1] for i in range(1, k)]
    return K, U, v


def valeurs_Kprime(t):
    """valeurs de K' = rho(0,1) - 2 sum_i rho(w_{i-1}, w_i) (w_0 = 1, ..., w_t = 0) sur les
    colorations de t+1 sommets avec c(0) != c(1)."""
    vals = set()
    for col in itertools.product(range(3), repeat=t + 1):
        c0, c1 = col[0], col[1]
        if c0 == c1:
            continue
        def r_(x, y):
            return 1 if y == (x + 1) % 3 else (-1 if x == (y + 1) % 3 else 0)
        w = [c1] + list(col[2:]) + [c0]
        vals.add(r_(c0, c1) - 2 * sum(r_(w[i], w[i + 1]) for i in range(t)))
    return sorted(vals)


def partie_contraction(cas):
    print("[contraction]")
    for t in range(1, 8):
        print(f"  t={t} (g={2*t+1}) : valeurs de K' = {valeurs_Kprime(t)}")
    for (k, r) in cas:
        t0 = time.time()
        n = 2 * k + 1
        G = Graphe(n, r)
        K, U, v = Kprime(G, k)
        T2, _ = certificat(G)  # 2T(C_0) - n
        TW = list(T2)
        for j in range(n):
            TW += echelle(termes_E1(v[j], v[j + 1]), -1)
        TK = list(TW)
        for i in range(1, k + 1):
            TK += echelle(termes_Ch(v[2 * i - 1], v[2 * i], v[2 * i + 1]), -1)
        okK = somme(TK) == K and max(deg_terme(t) for t in TK) <= 3
        # réfutation : 1 = prod_U X - sum_j (prod_{i<j} X) S_j ; x_c pour chaque coloration de U
        adjU = adjacence(G.E, set(U))
        R = []
        for j, wj in enumerate(U):
            for ch in itertools.product(range(3), repeat=j):
                R.append((-1, list(zip(U[:j], ch)), (0, wj, 0, 0, 0)))
        for ch in itertools.product(range(3), repeat=len(U)):
            col = dict(zip(U, ch))
            xc = list(zip(U, ch))
            bad = next(((u, w) for u in U for w in adjU.get(u, ()) if col[u] == col[w]), None)
            if bad:
                u, w = bad
                R.append((1, [(y, b) for (y, b) in xc if y not in (u, w)], (1, u, w, col[u], 0)))
                continue
            xcp = {mono(*[var(y, b) for (y, b) in xc]): 1}
            prod = pmul(xcp, K)
            Tred = []
            val = 0
            for m, cf in prod.items():
                Tm, reste = reduire(m, adjU)
                Tred += echelle(Tm, cf)
                if reste is not None:
                    assert reste == tuple(sorted(var(y, b) for (y, b) in xc))
                    val += cf
            assert val != 0 and val % 3 == 0 and val % 2 == 1
            inv = Fraction(1, val)
            R += echelle(fois(TK, xc), inv) + echelle(Tred, -inv)
        tot = {}
        for tt in R:
            acc_add(tot, poly_t(tt))
        dmax = max(deg_terme(tt) for tt in R)
        dens = sorted({Fraction(tt[0]).denominator for tt in R})
        print(f"  G_{{{k},{r}}} : K' = S(C_0) - somme Ch, certificat de degré 3 : {okK} ; |U| = {len(U)} ; "
              f"réfutation développée = 1 : {tot == {(): 1}} ; degré max = {dmax} (k+4 = {k+4}) ; "
              f"{len(R)} termes ; dénominateurs {dens} [{time.time()-t0:.1f} s]")
        assert okK and tot == {(): 1} and dmax <= k + 4


# ---------------------------------------------------------------- Tseitin
def partie_tseitin(cas):
    print("[tseitin]")
    # sigma^2 - sigma dans I_4
    sg = s(0, 1)
    f = padd(pmul(sg, sg), sg, -1)
    T, reste = [], None
    for m, c in f.items():
        Tm, rr = reduire(m, {0: {1}, 1: {0}})
        T += echelle(Tm, c)
        if rr is not None:
            T = T  # restes : doivent se compenser
    tot = somme(T)
    print(f"  sigma^2 - sigma = somme de termes (B), (U) de degré <= 4 : {tot == f and max(deg_terme(t) for t in T) <= 4}")
    assert tot == f
    for (k, r) in cas:
        G, F = faces(k, r)
        inc = {}
        for q, cyc in F.items():
            for t in range(4):
                u, v = cyc[t], cyc[(t + 1) % 4]
                inc.setdefault(frozenset((u, v)), []).append((q, (u, v)))
        ref = {e: l[0][1] for e, l in inc.items()}
        charge = {q: 0 for q in F}
        for e, l in inc.items():
            if l[1][1] != l[0][1]:
                charge[l[1][0]] += 1
        dmax = 0
        nbf = 0
        for q, cyc in F.items():
            # pi_Q(sigma) = (1 - (-1)^c prod_e (1 - 2 sigma_e)) / 2, sigma_e dans le sens de référence
            P = {(): 1}
            for t in range(4):
                u, v = ref[frozenset((cyc[t], cyc[(t + 1) % 4]))]
                P = pmul(P, padd({(): 1}, s(u, v), -2))
            sgn = -1 if charge[q] % 2 else 1
            pi = {m: Fraction(-sgn * x, 2) for m, x in P.items()}
            acc_add(pi, {(): Fraction(1, 2)})
            pi = {m: x for m, x in pi.items() if x}
            adjQ = adjacence(G.E, set(cyc))
            # adjacence réduite aux 4 arêtes de la face
            adjF = {}
            for t in range(4):
                a_, b_ = cyc[t], cyc[(t + 1) % 4]
                adjF.setdefault(a_, set()).add(b_)
                adjF.setdefault(b_, set()).add(a_)
            T = cert_local(pi, list(cyc), adjF)
            tot = {}
            for tt in T:
                acc_add(tot, poly_t(tt))
            assert tot == pi, q
            dmax = max(dmax, max(deg_terme(tt) for tt in T), deg(pi))
            nbf += 1
        print(f"  G_{{{k},{r}}} : {nbf} faces, charge totale = {sum(charge.values())} (impaire : "
              f"{sum(charge.values()) % 2 == 1}) ; tiré en arrière pi_Q(sigma) nul sur les colorations propres de "
              f"chaque face, certificat local vérifié, degré max = {dmax} (<= 8)")
        assert dmax <= 8 and sum(charge.values()) % 2 == 1


# ---------------------------------------------------------------- lemme de complétude locale : contrôle
def partie_local():
    print("[local]")
    # K'^2 - 9 sur t + 1 = 4 sommets (g = 7), seule arête 0-1 : degré 4, coefficients entiers
    U = [0, 1, 2, 3]
    K = dict(rho(0, 1))
    for (x, y) in ((1, 2), (2, 3), (3, 0)):
        acc_add(K, rho(x, y), -2)
    f = padd(pmul(K, K), {(): -9})
    T = cert_local(f, U, {0: {1}, 1: {0}})
    tot = {}
    for tt in T:
        acc_add(tot, poly_t(tt))
    print(f"  K'^2 - 9 (g = 7, 4 sommets, une arête) dans I_4^Z : {tot == f} ; degré max = "
          f"{max(deg_terme(t) for t in T)} ; entiers : {all(Fraction(t[0]).denominator == 1 for t in T)}")
    assert tot == f


def partie_cinq(cas):
    """k <= 3 : 1 = (1/9) K'.K' - (1/9)(K'^2 - 9), degré 5, dénominateur 9 seulement."""
    print("[cinq]")
    for (k, r) in cas:
        t0 = time.time()
        n = 2 * k + 1
        G = Graphe(n, r)
        K, U, v = Kprime(G, k)
        T2, _ = certificat(G)
        TK = list(T2)
        for j in range(n):
            TK += echelle(termes_E1(v[j], v[j + 1]), -1)
        for i in range(1, k + 1):
            TK += echelle(termes_Ch(v[2 * i - 1], v[2 * i], v[2 * i + 1]), -1)
        R = []
        for m, cf in K.items():
            R += echelle(fois(TK, [(x // 3, x % 3) for x in m]), Fraction(cf, 9))
        f = padd(pmul(K, K), {(): -9})
        R += echelle(cert_local(f, U, adjacence(G.E, set(U))), Fraction(-1, 9))
        tot = {}
        for tt in R:
            acc_add(tot, poly_t(tt))
        dmax = max(deg_terme(tt) for tt in R)
        dens = sorted({Fraction(tt[0]).denominator for tt in R})
        print(f"  G_{{{k},{r}}} : réfutation (1/9)K'K' - (1/9)(K'^2-9) développée = 1 : {tot == {(): 1}} ; "
              f"degré max = {dmax} ; dénominateurs {dens} ; {len(R)} termes [{time.time()-t0:.1f} s]")
        assert tot == {(): 1} and dmax <= 5


if __name__ == '__main__':
    parts = sys.argv[1:] or ['surface', 'face', 'local', 'tseitin', 'contraction', 'cinq']
    if 'cinq' in parts:
        partie_cinq([(1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (3, 3)])
    t0 = time.time()
    if 'surface' in parts:
        partie_surface(6, 6)
    if 'face' in parts:
        partie_face()
    if 'local' in parts:
        partie_local()
    if 'tseitin' in parts:
        partie_tseitin([(1, 1), (2, 1), (2, 2), (3, 3)])
    if 'contraction' in parts:
        partie_contraction([(2, 1), (3, 1), (2, 2), (4, 1)])
    print(f"tout vrai [{time.time()-t0:.1f} s]")
