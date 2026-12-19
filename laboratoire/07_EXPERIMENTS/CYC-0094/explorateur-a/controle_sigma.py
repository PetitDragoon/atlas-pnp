#!/usr/bin/env python3
"""CYC-0094, explorateur A : contrôles des identités employées pour D > n.

Bibliothèque standard seulement. Lancer : python3 -I controle_sigma.py [graine]

Contrôles :
 (1) Lemme B pour des polynômes fonctionnels de degré <= D : sommes de support justes,
     cases du motif fausses en général.
 (2) Format universel à sommes de support (toy) : le coefficient de X^mu dans Y^Sigma_x
     est égal au nombre d'arbres d'analyse ordonnés à k feuilles (n <= k <= D) validés
     par leur support (chaque groupe touché, variable conforme à x) ; non-homogénéité.
 (3) Spécialisation et identité de rejeu à poids scalaires :
     sum_mu [X^mu] G(Y^Sigma(X)) a^mu = G(Y^Sigma(a)) si deg_X <= L, et échec possible
     si L < deg G * (2D-1) (troncature).
 (4) Homogénéisation tronquée : un circuit de degré syntaxique > D mais de degré formel
     <= D est restitué par ses composantes de degré <= D calculées porte à porte.
 (5) Budget : exposants de n dans les contraintes des l. 1072-1078, 1088, 1216, 1271,
     1292, pour D = n^(1+eps), en lecture log2 (l. 213) et, pour comparaison, ln.
"""
import itertools
import random
import sys
from math import log

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 94
rng = random.Random(SEED)

# ---------- polynômes : dict {exposant (tuple) : coeff mod p} ----------

def padd(P, Q, p):
    R = dict(P)
    for e, c in Q.items():
        R[e] = (R.get(e, 0) + c) % p
        if R[e] == 0:
            del R[e]
    return R

def pmul(P, Q, p):
    R = {}
    for e1, c1 in P.items():
        for e2, c2 in Q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            R[e] = (R.get(e, 0) + c1 * c2) % p
    return {e: c for e, c in R.items() if c}

def pscal(P, s, p):
    return {e: (c * s) % p for e, c in P.items() if (c * s) % p}

def deg(P):
    return max((sum(e) for e in P), default=-1)

def var_index(i, b):          # Z_(i,b), i in [0,n), b in {0,1}
    return 2 * i + b

def support_of_x(x):
    return frozenset(var_index(i, b) for i, b in enumerate(x))

def evaluate(P, pt, p):
    s = 0
    for e, c in P.items():
        t = c
        for j, k in enumerate(e):
            if k:
                t = t * pow(pt[j], k, p) % p
        s = (s + t) % p
    return s

# ---------- (1) Lemme B ----------

def controle_lemme_B(n, D, p, essais):
    nv = 2 * n
    viol_support, cases_fausses, total = 0, 0, 0
    for _ in range(essais):
        c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
        f = {}
        for x, cx in c.items():
            if cx:
                e = [0] * nv
                for i, b in enumerate(x):
                    e[var_index(i, b)] = 1
                f[tuple(e)] = cx
        P = dict(f)
        # ajout d'éléments de I : (Z_j^2 - Z_j) * monôme, degré total <= D
        for _ in range(rng.randrange(1, 6)):
            j = rng.randrange(nv)
            dm = rng.randrange(0, D - 1)
            e = [0] * nv
            for _ in range(dm):
                e[rng.randrange(nv)] += 1
            m = {tuple(e): rng.randrange(1, p)}
            ej2 = [0] * nv; ej2[j] = 2
            ej1 = [0] * nv; ej1[j] = 1
            g = {tuple(ej2): 1, tuple(ej1): p - 1}
            P = padd(P, pmul(g, m, p), p)
        assert deg(P) <= D
        # fonctionnel ?
        for a in itertools.product((0, 1), repeat=nv):
            assert evaluate(P, a, p) == evaluate(f, a, p)
        for x, cx in c.items():
            S = support_of_x(x)
            ssum = sum(cP for e, cP in P.items()
                       if frozenset(j for j, k in enumerate(e) if k) == S) % p
            total += 1
            if ssum != cx:
                viol_support += 1
            e = [0] * nv
            for i, b in enumerate(x):
                e[var_index(i, b)] = 1
            if P.get(tuple(e), 0) != cx:
                cases_fausses += 1
    return viol_support, cases_fausses, total

# ---------- (2) format toy à sommes de support ----------
# Palette : un ou deux portes par degré k (1..D). Feuille : sum_j X[('f',g,j)] Z_j.
# Porte de degré k : somme sur les paires ordonnées (u, v) de portes de degrés (i, k-i),
# pondérée par X[('m',g,u,v)]. Sortie désignée : la porte 0 de chaque degré k in [n, D].

def construire_format(n, D, palette):
    nv = 2 * n
    params = []
    gates = {k: [(k, g) for g in range(palette)] for k in range(1, D + 1)}
    for g in gates[1]:
        for j in range(nv):
            params.append(('f', g, j))
    for k in range(2, D + 1):
        for g in gates[k]:
            for i in range(1, k):
                for u in gates[i]:
                    for v in gates[k - i]:
                        params.append(('m', g, u, v))
    idx = {pr: t for t, pr in enumerate(params)}
    return gates, params, idx

def polys_format(n, D, palette, p):
    """Polynômes en (Z, X) : exposant = (eZ tuple, eX frozenset-multiset tuple)."""
    nv = 2 * n
    gates, params, idx = construire_format(n, D, palette)
    h = len(params)
    val = {}
    def mono(z, x):
        return (tuple(z), tuple(x))
    for g in gates[1]:
        P = {}
        for j in range(nv):
            z = [0] * nv; z[j] = 1
            x = [0] * h; x[idx[('f', g, j)]] = 1
            P[mono(z, x)] = 1
        val[g] = P
    for k in range(2, D + 1):
        for g in gates[k]:
            P = {}
            for i in range(1, k):
                for u in gates[i]:
                    for v in gates[k - i]:
                        x = [0] * h; x[idx[('m', g, u, v)]] = 1
                        w = {mono([0] * nv, x): 1}
                        prod = pmul2(pmul2(w, val[u], p), val[v], p)
                        P = padd(P, prod, p)
            val[g] = P
    return gates, params, idx, val

def pmul2(P, Q, p):
    R = {}
    for (z1, x1), c1 in P.items():
        for (z2, x2), c2 in Q.items():
            e = (tuple(a + b for a, b in zip(z1, z2)), tuple(a + b for a, b in zip(x1, x2)))
            R[e] = (R.get(e, 0) + c1 * c2) % p
    return {e: c for e, c in R.items() if c}

def Ysigma(n, D, gates, val, p):
    """Y^Sigma_x(X) : dict {eX : coeff}, pour chaque x."""
    out = {}
    for x in itertools.product((0, 1), repeat=n):
        S = support_of_x(x)
        acc = {}
        for k in range(n, D + 1):
            g = gates[k][0]
            for (z, xe), c in val[g].items():
                if frozenset(j for j, e in enumerate(z) if e) == S:
                    acc[xe] = (acc.get(xe, 0) + c) % p
        out[x] = {e: c for e, c in acc.items() if c}
    return out

def arbres(g, gates, idx, h):
    """Énumère les arbres d'analyse ordonnés de la porte g : (feuilles, histogramme, noeuds)."""
    k = g[0]
    if k == 1:
        for j in range(len([pr for pr in idx if pr[0] == 'f' and pr[1] == g])):
            hist = [0] * h; hist[idx[('f', g, j)]] = 1
            yield [j], hist, 1
        return
    for i in range(1, k):
        for u in gates[i]:
            for v in gates[k - i]:
                t = idx[('m', g, u, v)]
                for fu, hu, nu in arbres(u, gates, idx, h):
                    for fv, hv, nv_ in arbres(v, gates, idx, h):
                        hist = [a + b for a, b in zip(hu, hv)]
                        hist[t] += 1
                        yield fu + fv, hist, nu + nv_ + 1

def validateur_support(feuilles, x, n):
    """Validation par le support : chaque feuille Z_(i,b) a b = x_i ; chaque i touché."""
    vu = [False] * n
    for j in feuilles:
        i, b = divmod(j, 2)
        if b != x[i]:
            return False
        vu[i] = True
    return all(vu)

def controle_format(n, D, palette, p):
    gates, params, idx, val = polys_format(n, D, palette, p)
    h = len(params)
    Y = Ysigma(n, D, gates, val, p)
    ecarts, verifs, degres = 0, 0, set()
    max_noeuds = 0
    for x in itertools.product((0, 1), repeat=n):
        compte = {}
        for k in range(n, D + 1):
            for f, hist, nn in arbres(gates[k][0], gates, idx, h):
                if validateur_support(f, x, n):
                    compte[tuple(hist)] = (compte.get(tuple(hist), 0) + 1) % p
                    max_noeuds = max(max_noeuds, nn)
                    assert nn == 2 * len(f) - 1
        compte = {e: c for e, c in compte.items() if c}
        keys = set(compte) | set(Y[x])
        for e in keys:
            verifs += 1
            if compte.get(e, 0) != Y[x].get(e, 0):
                ecarts += 1
            degres.add(sum(e))
    return ecarts, verifs, sorted(degres), max_noeuds, h, (gates, params, idx, val, Y)

# ---------- (3) spécialisation et identité de rejeu à poids scalaires ----------

def controle_rejeu_scalaire(n, D, p, data, essais):
    gates, params, idx, val, Y = data
    h = len(params)
    xs = list(itertools.product((0, 1), repeat=n))
    ok_spec, ok_id, echec_tronque, tot = 0, 0, 0, 0
    for _ in range(essais):
        a = [rng.randrange(p) for _ in range(h)]
        # Y^Sigma(a) direct
        Ya = {x: sum(c * prod_pow(a, e, p) for e, c in Y[x].items()) % p for x in xs}
        # spécialisation du circuit : P_a(Z) = somme des sorties désignées de degré n..D
        Pa = {}
        for k in range(n, D + 1):
            for (z, xe), c in val[gates[k][0]].items():
                Pa[z] = (Pa.get(z, 0) + c * prod_pow(a, xe, p)) % p
        spec_ok = all(Ya[x] == sum(c for z, c in Pa.items()
                                   if frozenset(j for j, e in enumerate(z) if e) == support_of_x(x)) % p
                      for x in xs)
        ok_spec += spec_ok
        # G aléatoire de degré dG en les cases du motif
        dG = 2
        G = []
        for _ in range(3):
            mon = tuple(rng.choice(xs) for _ in range(rng.randrange(1, dG + 1)))
            G.append((mon, rng.randrange(1, p)))
        # G(Y^Sigma(X)) symbolique
        GY = {}
        for mon, cg in G:
            Pm = {tuple([0] * h): cg}
            for x in mon:
                Pm = pmul(Pm, Y[x], p)
            GY = padd(GY, Pm, p)
        Ga = sum(cg * prod_list([Ya[x] for x in mon], p) for mon, cg in G) % p
        lhs = sum(c * prod_pow(a, e, p) for e, c in GY.items()) % p
        ok_id += (lhs == Ga)
        # troncature à L = (2n-1) * dG (budget « homogène ») au lieu de (2D-1) * dG
        Lh = (2 * n - 1) * dG
        lhs_t = sum(c * prod_pow(a, e, p) for e, c in GY.items() if sum(e) <= Lh) % p
        echec_tronque += (lhs_t != Ga)
        tot += 1
    return ok_spec, ok_id, echec_tronque, tot

def prod_pow(a, e, p):
    t = 1
    for ai, k in zip(a, e):
        if k:
            t = t * pow(ai, k, p) % p
    return t

def prod_list(v, p):
    t = 1
    for y in v:
        t = t * y % p
    return t

# ---------- (4) homogénéisation tronquée ----------

def controle_homogeneisation(p, essais):
    nv = 4
    ok, tot, gain = 0, 0, 0
    for _ in range(essais):
        # programme : portes = entrées, constantes, +, *, avec une annulation forcée
        prog = [('in', j) for j in range(nv)] + [('cst', rng.randrange(p))]
        for _ in range(8):
            op = rng.choice(['+', '*', '*'])
            prog.append((op, rng.randrange(len(prog)), rng.randrange(len(prog))))
        # porte de degré syntaxique élevé dont le degré formel est faible : (u+1)^p - u^p - 1
        u = len(prog) - 1
        prog.append(('cst', 1)); one = len(prog) - 1
        prog.append(('+', u, one)); s1 = len(prog) - 1
        cur_a, cur_b = s1, u
        for _ in range(p - 1):
            prog.append(('*', cur_a, s1)); cur_a = len(prog) - 1
            prog.append(('*', cur_b, u)); cur_b = len(prog) - 1
        prog.append(('cst', p - 1)); m1 = len(prog) - 1
        prog.append(('*', cur_b, m1)); nb = len(prog) - 1
        prog.append(('+', cur_a, nb)); t1 = len(prog) - 1
        prog.append(('*', one, m1)); mo = len(prog) - 1
        prog.append(('+', t1, mo)); t2 = len(prog) - 1     # = 0 en car. p, degré syntaxique grand
        prog.append(('+', t2, 3)); out = len(prog) - 1
        # valeur formelle exacte
        V = []
        for g in prog:
            if g[0] == 'in':
                e = [0] * nv; e[g[1]] = 1; V.append({tuple(e): 1})
            elif g[0] == 'cst':
                V.append({tuple([0] * nv): g[1]} if g[1] else {})
            elif g[0] == '+':
                V.append(padd(V[g[1]], V[g[2]], p))
            else:
                V.append(pmul(V[g[1]], V[g[2]], p))
        P = V[out]
        Dform = max(deg(P), 0)
        # homogénéisation tronquée à D = Dform : H[g][k] = composante de degré k
        H = []
        for g in prog:
            if g[0] == 'in':
                e = [0] * nv; e[g[1]] = 1
                H.append([{}] + [{tuple(e): 1} if k == 1 else {} for k in range(1, Dform + 1)])
            elif g[0] == 'cst':
                H.append([{tuple([0] * nv): g[1]} if g[1] else {}] + [{} for _ in range(Dform)])
            elif g[0] == '+':
                H.append([padd(H[g[1]][k], H[g[2]][k], p) for k in range(Dform + 1)])
            else:
                comp = []
                for k in range(Dform + 1):
                    acc = {}
                    for i in range(k + 1):
                        acc = padd(acc, pmul(H[g[1]][i], H[g[2]][k - i], p), p)
                    comp.append(acc)
                H.append(comp)
        Q = {}
        for k in range(Dform + 1):
            Q = padd(Q, H[out][k], p)
        tot += 1
        ok += (Q == P)
        synt = synt_deg(prog)
        gain += (synt > Dform)
    return ok, tot, gain

def synt_deg(prog):
    d = []
    for g in prog:
        if g[0] == 'in':
            d.append(1)
        elif g[0] == 'cst':
            d.append(0)
        elif g[0] == '+':
            d.append(max(d[g[1]], d[g[2]]))
        else:
            d.append(d[g[1]] + d[g[2]])
    return d[-1]

# ---------- (5) budget ----------

def budget(tau, eps, base='log2'):
    """Exposants de n (marge négative = contrainte satisfaite), polylogs -> n^(xi/100)."""
    xi = tau / 3
    pl = xi / 100
    if base == 'log2':
        twoT = tau            # 2^T >= n^tau / 2 (l. 213, 834)
    else:
        twoT = tau * log(2)   # lecture contrefactuelle T = floor(tau ln n)
    D = 1 + eps
    lignes = []
    # l. 1077 : 2^-T * r * D * polylog  vs  X0 = r n^(1-xi)
    lignes.append(("l.1077 longueur, terme 2^-T W", D - twoT + pl, 1 - xi))
    # l. 1077 : V0 = r D n^-0.2 polylog  vs  X0
    lignes.append(("l.1077 longueur, terme V0", D - 0.2 + pl, 1 - xi))
    # l. 1088 : reconstruction publique ~ R T V0 C*^T polylog vs r n^0.82 (l. 1088) ; plafond r n^0.95 (l. 1271)
    lignes.append(("l.1088 reconstruction vs n^.82", D - 0.2 + 3e-7 + pl, 0.82))
    # l. 1216 : profils dans le grand livre vs r n^0.90
    lignes.append(("l.1216 grand livre vs n^.90", D - 0.2 + 3e-7 + pl, 0.90))
    # l. 1121 : étiquetage, R^128 n^.003 par cellule, V0 cellules vs r n^0.95
    lignes.append(("l.1121 étiquetage vs n^.95", D - 0.2 + 128e-7 + 0.003 + pl, 0.95))
    # l. 1271 : équipe vive vs limite du compilateur r n^(1-xi/2)/2
    lignes.append(("l.1271 équipe vive vs n^(1-xi/2)", max(0.96, D - 0.18), 1 - xi / 2))
    return [(nom, a, b, a - b) for nom, a, b in lignes]

def eps_max(tau, base='log2'):
    xi = tau / 3
    twoT = tau if base == 'log2' else tau * log(2)
    return twoT - xi - xi / 100

def main():
    print(f"graine = {SEED}")
    print("(1) Lemme B, polynômes fonctionnels de degré <= D")
    for p in (2, 3):
        for n, D in ((2, 3), (2, 4), (3, 4), (3, 6)):
            vs, cf, tot = controle_lemme_B(n, D, p, 40)
            print(f"  p={p} n={n} D={D}: sommes de support fausses {vs}/{tot} ; cases du motif fausses {cf}/{tot}")
    print("(2) Format toy à sommes de support : coefficient de X^mu = arbres validés par support")
    datas = {}
    for p in (2, 3, 10007):   # 10007 : témoin « grand premier », proche du calcul sur Z
        for n, D, pal in ((2, 3, 1), (2, 4, 1), (2, 3, 2), (3, 4, 1), (3, 5, 1)):
            e, v, degs, mx, h, data = controle_format(n, D, pal, p)
            datas[(p, n, D, pal)] = data
            print(f"  p={p} n={n} D={D} palette={pal} h={h}: écarts {e}/{v} ; degrés en X présents {degs} ;"
                  f" noeuds max {mx} (2D-1 = {2*D-1})")
    print("(3) Spécialisation et identité de rejeu à poids scalaires (G de degré 2)")
    for p in (2, 3, 10007):
        for key in ((p, 2, 3, 1), (p, 2, 4, 1), (p, 3, 4, 1)):
            _, n, D, _ = key
            os_, oi, et, tot = controle_rejeu_scalaire(n, D, p, datas[key], 25)
            print(f"  p={p} n={n} D={D}: Y^Sigma(a) = sommes de support de P_a {os_}/{tot} ;"
                  f" identité exacte {oi}/{tot} ; échecs si L tronqué à (2n-1)deg G : {et}/{tot}")
    print("(4) Homogénéisation tronquée au degré formel")
    for p in (2, 3, 5):
        ok, tot, gain = controle_homogeneisation(p, 60)
        print(f"  p={p}: restitution exacte {ok}/{tot} ; degré syntaxique > degré formel dans {gain}/{tot}")
    print("(5) Budget pour D = n^(1+eps) (exposants de n ; marge < 0 : tient)")
    for base in ('log2', 'ln'):
        for tau in (1e-7,):
            em = eps_max(tau, base)
            print(f"  lecture {base}, tau={tau:g} : eps_max (l. 1077) = {em:.4g} = {em/tau:.4f} tau")
            for eps in (0.0, 0.5 * tau, 0.66 * tau, 0.7 * tau):
                lignes = budget(tau, eps, base)
                pire = max(lignes, key=lambda t: t[3])
                print(f"    eps={eps/tau:.2f} tau : contrainte la plus serrée {pire[0]}, marge {pire[3]:+.3g}"
                      f" ; toutes tiennent : {all(t[3] < 0 for t in lignes)}")
    # l. 1292 : Rr(2D-1) <= r^2  <=>  2D-1 <= r/R : log2 r = n^rho ; jamais serré pour D polynomial
    print("  l.1292 : (2D-1) R r <= L = r^2 exige log2(2D) <= n^rho - log2 R : sans effet pour D = poly(n)")
    # D = 2n
    print(f"  D = 2n (eps -> 0) : marge l.1077 = {budget(1e-7, 0.0)[0][3]:+.3g} (+ log_n 2 -> 0)")

if __name__ == '__main__':
    main()
