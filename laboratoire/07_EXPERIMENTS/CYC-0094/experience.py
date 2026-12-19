#!/usr/bin/env python3
"""CYC-0094 · expérience du rédacteur (phase 6).

Contrôle exact, sur de petits n et en caractéristiques 2, 3 et 5, des identités algébriques
qu'emploie la démonstration laboratoire/05_PROOFS/DRAFTS/CYC-0094.md pour un degré formel D > n,
puis la table des marges d'exposant du budget (dichotomie exacte en rationnels).

Bibliothèque standard seulement. Déterministe (graine fixée). Lancer depuis n'importe où :
    python3 -I experience.py [--graine 94] [--tau 1/10000000 1/1000 1/100] [--logR 1/10000000]
La sortie (stdout) est déterministe ; la durée mesurée est écrite sur stderr.

Contrôles :
  K1  lemme B (et B0) pour des polynômes justes sur le cube, de degré <= D ;
  K2  théorème 0 : pliage tronqué par spécialisations à 0 et 1, poids triangulaires ;
      égalité avec la forme Prod(Phi_i - Id) de B ; témoin à k+1 blocs en excès ;
      forme renforcée (degré total libre, au plus k blocs en excès par monôme du motif) ;
  K3  homogénéisation tronquée au degré D avec annulation forcée (degré syntaxique > D >= degré formel),
      et couverture par la palette (expressions des noeuds (g,k) en un même point de F_p) ;
  K4  format par sommes de support : arbres d'analyse filtrés par support = somme de support,
      comptes par histogramme = coefficients symboliques, noeuds = 2k-1, poids scalaires,
      variante rembourrée homogène ; identification de bout en bout sur un circuit juste sur le cube ;
  K5  témoins de l'énoncé : cycle 88 en D = n+1, f_n(Z^2) en D = 2n ;
  K6  table des marges d'exposant pour D = n^(1+eps), dichotomie exacte sur eps.
"""
import argparse
import itertools
import random
import sys
import time
from fractions import Fraction
from math import comb, log

sys.dont_write_bytecode = True

COMPTE = {"controles": 0, "echecs": 0}


def verifie(cond):
    COMPTE["controles"] += 1
    if not cond:
        COMPTE["echecs"] += 1
    return bool(cond)


# ---------------------------------------------------------------- polynômes creux sur F_p
# Un polynôme est un dict {tuple d'exposants: coefficient non nul mod p}.

def padd(A, B, p, s=1):
    R = dict(A)
    for e, c in B.items():
        v = (R.get(e, 0) + s * c) % p
        if v:
            R[e] = v
        else:
            R.pop(e, None)
    return R


def pmul(A, B, p):
    R = {}
    for e1, c1 in A.items():
        for e2, c2 in B.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            R[e] = (R.get(e, 0) + c1 * c2) % p
    return {e: c for e, c in R.items() if c}


def pscal(A, c, p):
    c %= p
    return {e: (v * c) % p for e, v in A.items() if (v * c) % p}


def deg(P):
    return max((sum(e) for e in P), default=-1)


def hom(P, k):
    return {e: c for e, c in P.items() if sum(e) == k}


def var(j, nv):
    e = [0] * nv
    e[j] = 1
    return {tuple(e): 1}


def const(c, nv, p):
    c %= p
    return {tuple([0] * nv): c} if c else {}


def evalp(P, pt, p):
    s = 0
    for e, c in P.items():
        t = c
        for j, a in enumerate(e):
            if a:
                t = t * pow(pt[j], a, p) % p
                if not t:
                    break
        s += t
    return s % p


def mulvar(P, j):
    R = {}
    for e, c in P.items():
        f = list(e)
        f[j] += 1
        R[tuple(f)] = c
    return R


# ---------------------------------------------------------------- la famille et le cube
# Variables Z_(i,b) d'indice 2i+b, i = 0..n-1, b in {0,1}.

def cible(n, p, rng):
    c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
    if not any(c.values()):
        c[tuple([0] * n)] = 1  # au moins une case non nulle, pour que les témoins ne soient pas vides
    f = {}
    for x, cx in c.items():
        if cx:
            e = [0] * (2 * n)
            for i, b in enumerate(x):
                e[2 * i + b] = 1
            f[tuple(e)] = cx
    return c, f


def support_motif(x):
    return frozenset(2 * i + b for i, b in enumerate(x))


def support(e):
    return frozenset(j for j, a in enumerate(e) if a)


def somme_support(P, x):
    S = support_motif(x)
    return sum(c for e, c in P.items() if support(e) == S)


def case_motif(P, x):
    e = [0] * (2 * len(x))
    for i, b in enumerate(x):
        e[2 * i + b] = 1
    return P.get(tuple(e), 0)


def juste_sur_cube(P, f, n, p):
    for a in itertools.product((0, 1), repeat=2 * n):
        if evalp(P, a, p) != evalp(f, a, p):
            return False
    return True


def monome_aleatoire(nv, dmax, rng):
    t = rng.randint(0, max(dmax, 0))
    e = [0] * nv
    for _ in range(t):
        e[rng.randrange(nv)] += 1
    return tuple(e)


def juste_aleatoire(n, D, p, f, rng, nterm=6):
    """f + élément aléatoire de l'idéal du cube, de degré <= D (avec des monômes du motif en excès)."""
    nv = 2 * n
    P = dict(f)
    for _ in range(nterm):
        j = rng.randrange(nv)
        g = {monome_aleatoire(nv, D - 2, rng): rng.randrange(1, p)}
        zz = padd(mulvar(var(j, nv), j), var(j, nv), p, -1)  # Z_j^2 - Z_j
        P = padd(P, pmul(g, zz, p), p)
    # monômes de support S_x à exposants >= 2 : Prod Z^(e_i) - m_x, nul sur le cube
    for _ in range(2):
        x = tuple(rng.randrange(2) for _ in range(n))
        exc = D - n
        e = [0] * nv
        for i, b in enumerate(x):
            e[2 * i + b] = 1
        m = tuple(e)
        for _ in range(rng.randint(1, max(exc, 1)) if exc > 0 else 0):
            i = rng.randrange(n)
            e[2 * i + x[i]] += 1
        P = padd(P, padd({tuple(e): 1}, {m: 1}, p, -1), p)
    return P


def mobius(P, x, p):
    """(B0) : Somme_T (-1)^(n-|T|) P(e_(x,T))."""
    n = len(x)
    s = 0
    for T in itertools.product((0, 1), repeat=n):
        pt = [0] * (2 * n)
        for i, t in enumerate(T):
            if t:
                pt[2 * i + x[i]] = 1
        s += (-1) ** (n - sum(T)) * evalp(P, pt, p)
    return s % p


# ---------------------------------------------------------------- K1 · lemme B

def k1(rng, out):
    out.append("K1 · lemme B : somme des coefficients de support S_x = c_x pour P juste sur le cube, deg P <= D")
    for p in (2, 3, 5):
        for (n, D) in ((2, 3), (2, 4), (3, 4), (3, 6), (4, 6)):
            essais = 12 if n < 4 else 6
            ok = tot = faux_case = juste = 0
            ok0 = tot0 = 0
            for _ in range(essais):
                c, f = cible(n, p, rng)
                P = juste_aleatoire(n, D, p, f, rng)
                if verifie(deg(P) <= D and juste_sur_cube(P, f, n, p)):
                    juste += 1
                for x in c:
                    tot += 1
                    if verifie(somme_support(P, x) % p == c[x]):
                        ok += 1
                    if case_motif(P, x) % p != c[x]:
                        faux_case += 1
                # (B0) sur un polynôme quelconque (sans hypothèse fonctionnelle)
                A = {monome_aleatoire(2 * n, D, rng): rng.randrange(1, p) for _ in range(8)}
                for x in c:
                    tot0 += 1
                    if verifie(mobius(A, x, p) == somme_support(A, x) % p):
                        ok0 += 1
            out.append(f"  p={p} n={n} D={D} : justes sur le cube {juste}/{essais} ; sommes de support justes "
                       f"{ok}/{tot} ; (B0) {ok0}/{tot0} ; cases du motif fausses (lecture de degré n) {faux_case}/{tot}")


# ---------------------------------------------------------------- K2 · théorème 0

def specialise(P, i, u, v):
    R = {}
    for e, c in P.items():
        a, b = e[2 * i], e[2 * i + 1]
        fac = (u ** a) * (v ** b)
        if fac:
            f = list(e)
            f[2 * i] = f[2 * i + 1] = 0
            f = tuple(f)
            R[f] = R.get(f, 0) + c * fac
    return R


def phi(P, i, p):
    """Phi_i(P) = Z_(i,0)(P|(1,0) - P|(0,0)) + Z_(i,1)(P|(0,1) - P|(0,0))."""
    P00 = specialise(P, i, 0, 0)
    A = {e: c % p for e, c in specialise(P, i, 1, 0).items()}
    B = {e: c % p for e, c in specialise(P, i, 0, 1).items()}
    P00 = {e: c % p for e, c in P00.items()}
    A = padd({e: c for e, c in A.items() if c}, P00, p, -1)
    B = padd({e: c for e, c in B.items() if c}, P00, p, -1)
    return padd(mulvar(A, 2 * i), mulvar(B, 2 * i + 1), p)


def poids(n, k):
    """w_m = Somme_(i=0..k-m) (-1)^i C(n-m, i) : solution du système triangulaire."""
    return [sum((-1) ** i * comb(n - m, i) for i in range(k - m + 1)) for m in range(k + 1)]


def pliage(P, n, k, p):
    """Q = Somme_(|J|<=k) w_|J| Phi_J P (construction de C, sans hom_n)."""
    w = poids(n, k)
    Q = {}

    def dfs(R, debut, taille):
        nonlocal Q
        Q = padd(Q, pscal(R, w[taille], p), p)
        if taille == k:
            return
        for i in range(debut, n):
            dfs(phi(R, i, p), i + 1, taille + 1)

    dfs({e: c % p for e, c in P.items()}, 0, 0)
    return Q


def pliage_B(P, n, k, p):
    """Q_e = Somme_(|E|<=k) Prod_(i in E) (Phi_i - Id) P (forme F2 de B)."""
    Q = {}

    def dfs(R, debut, taille):
        nonlocal Q
        Q = padd(Q, R, p)
        if taille == k:
            return
        for i in range(debut, n):
            dfs(padd(phi(R, i, p), R, p, -1), i + 1, taille + 1)

    dfs({e: c % p for e, c in P.items()}, 0, 0)
    return Q


def blocs_en_exces(e, n):
    return sum(1 for i in range(n) if e[2 * i] >= 2 or e[2 * i + 1] >= 2)


def motif_type(e, n):
    return all((e[2 * i] > 0) != (e[2 * i + 1] > 0) for i in range(n))


def k2(rng, out):
    out.append("K2 · théorème 0 : pliage tronqué par spécialisations à 0 et 1, poids triangulaires")
    # système triangulaire sur Z
    okw = totw = 0
    for n in range(1, 31):
        for k in range(0, n + 1):
            w = poids(n, k)
            for j in range(k + 1):
                totw += 1
                if verifie(sum(comb(n - j, m - j) * w[m] for m in range(j, k + 1)) == 1):
                    okw += 1
    out.append(f"  poids : Somme_(m=j..k) C(n-j,m-j) w_m = 1 sur Z, n <= 30, 0 <= j <= k <= n : {okw}/{totw}")
    # action de Phi_i sur un monôme (lemme F1)
    okf = totf = 0
    for p in (2, 3):
        for a in range(4):
            for b in range(4):
                e = (a, b, 1, 0)
                R = phi({e: 1}, 0, p)
                attendu = {}
                if a >= 1 and b == 0:
                    attendu = {(1, 0, 1, 0): 1}
                elif a == 0 and b >= 1:
                    attendu = {(0, 1, 1, 0): 1}
                totf += 1
                if verifie(R == attendu):
                    okf += 1
    out.append(f"  action de Phi_i sur Z_(i,0)^a Z_(i,1)^b (pur -> degré 1, mixte ou vide -> 0) : {okf}/{totf}")
    for p in (2, 3, 5):
        for (n, k) in ((2, 1), (3, 1), (3, 2), (4, 2), (4, 3)):
            essais = 6
            ok = tot = egal = 0
            for _ in range(essais):
                c, f = cible(n, p, rng)
                P = juste_aleatoire(n, n + k, p, f, rng)
                verifie(deg(P) <= n + k)
                Q = pliage(P, n, k, p)
                if verifie(Q == pliage_B(P, n, k, p)):
                    egal += 1
                for x in c:
                    tot += 1
                    if verifie(case_motif(Q, x) % p == c[x]):
                        ok += 1
            # témoin à k+1 blocs en excès : f + Prod_(i<=k) (Z_(i,0)^2 - Z_(i,0)) * Prod_(i>k) Z_(i,0)
            c, f = cible(n, p, rng)
            W = dict(f)
            if k + 1 <= n:
                t = {tuple([0] * (2 * n)): 1}
                for i in range(n):
                    if i <= k:
                        t = pmul(t, padd(mulvar(var(2 * i, 2 * n), 2 * i), var(2 * i, 2 * n), p, -1), p)
                    else:
                        t = pmul(t, var(2 * i, 2 * n), p)
                W = padd(W, t, p)
                x0 = tuple([0] * n)
                QW = pliage(W, n, k, p)
                tem = (juste_sur_cube(W, f, n, p) and deg(W) == n + k + 1
                       and case_motif(QW, x0) % p == (c[x0] - 1) % p and somme_support(W, x0) % p == c[x0])
                verifie(tem)
                ttxt = f"témoin k+1 blocs (deg n+k+1) lu c_0 - 1 : {tem}"
            else:
                ttxt = "témoin k+1 blocs : sans objet (k = n)"
            out.append(f"  p={p} n={n} k={k} : cases justes {ok}/{tot} ; égalité avec la forme Prod(Phi_i - Id) "
                       f"{egal}/{essais} ; {ttxt}")
    # forme renforcée : degré total libre, au plus k blocs en excès par monôme de support du motif
    for p in (2, 3):
        for (n, k) in ((3, 1), (3, 2), (4, 2)):
            ok = tot = haut = 0
            for _ in range(6):
                c, f = cible(n, p, rng)
                P = dict(f)
                for _ in range(4):
                    x = tuple(rng.randrange(2) for _ in range(n))
                    J = rng.sample(range(n), rng.randint(1, k))
                    t = {tuple([0] * (2 * n)): rng.randrange(1, p)}
                    for i in range(n):
                        v = 2 * i + x[i]
                        if i in J:
                            e = rng.randint(2, 6)
                            zi = {tuple(e if j == v else 0 for j in range(2 * n)): 1}
                            t = pmul(t, padd(zi, var(v, 2 * n), p, -1), p)
                        else:
                            t = pmul(t, var(v, 2 * n), p)
                    P = padd(P, t, p)
                # termes de l'idéal à blocs mixtes (jamais de support du motif)
                for _ in range(2):
                    i = rng.randrange(n)
                    g = {monome_aleatoire(2 * n, 5, rng): 1}
                    t = pmul(pmul(g, var(2 * i + 1, 2 * n), p),
                             padd(mulvar(var(2 * i, 2 * n), 2 * i), var(2 * i, 2 * n), p, -1), p)
                    P = padd(P, t, p)
                hyp = all(blocs_en_exces(e, n) <= k for e in P if motif_type(e, n))
                if not verifie(hyp and juste_sur_cube(P, f, n, p)):
                    continue
                if deg(P) > n + k:
                    haut += 1
                Q = pliage(P, n, k, p)
                for x in c:
                    tot += 1
                    if verifie(case_motif(Q, x) % p == c[x]):
                        ok += 1
            out.append(f"  forme renforcée p={p} n={n} k={k} : cases justes {ok}/{tot} ; tirages de degré > n+k : {haut}/6")


# ---------------------------------------------------------------- K3 · homogénéisation tronquée et palette

def circuit_aleatoire(nv, p, rng, cap, nportes=8, annule=True):
    """Liste de portes ; renvoie (portes, sortie). Porte : ('var', j) | ('cst', c) | (op, a, b)."""
    portes = [("var", j) for j in range(nv)] + [("cst", rng.randrange(p)), ("cst", 1)]
    sdeg = [1] * nv + [0, 0]
    for _ in range(nportes):
        op = rng.choice(("add", "sub", "mul", "mul"))
        a, b = rng.randrange(len(portes)), rng.randrange(len(portes))
        d = max(sdeg[a], sdeg[b]) if op != "mul" else sdeg[a] + sdeg[b]
        if d > cap:
            op, d = "add", max(sdeg[a], sdeg[b])
        portes.append((op, a, b))
        sdeg.append(d)
    base = len(portes) - 1
    if annule:
        # (u + w)^p - u^p - w^p = 0 en caractéristique p, multiplié par une porte de degré >= 1
        u, w = rng.randrange(nv), rng.randrange(nv)
        portes.append(("mul", u, nv + 1))  # u * 1 (degré 1)
        u2 = len(portes) - 1
        sdeg.append(1)
        portes.append(("add", u2, w))
        s = len(portes) - 1
        sdeg.append(1)

        def puissance(g):
            cur = g
            for _ in range(p - 1):
                portes.append(("mul", cur, g))
                sdeg.append(sdeg[cur] + sdeg[g])
                cur = len(portes) - 1
            return cur
        ps, pu, pw = puissance(s), puissance(u2), puissance(w)
        portes.append(("sub", ps, pu))
        sdeg.append(sdeg[ps])
        portes.append(("sub", len(portes) - 1, pw))
        sdeg.append(sdeg[ps])
        z = len(portes) - 1
        h = rng.randrange(nv)
        while sdeg[z] <= cap + 1:  # porter le degré syntaxique au-delà de D
            portes.append(("mul", z, h))
            sdeg.append(sdeg[z] + 1)
            z = len(portes) - 1
        portes.append(("add", base, z))
        sdeg.append(max(sdeg[base], sdeg[-1]))
    return portes, len(portes) - 1, sdeg


def polynome_formel(portes, nv, p):
    vals = []
    for g in portes:
        if g[0] == "var":
            vals.append(var(g[1], nv))
        elif g[0] == "cst":
            vals.append(const(g[1], nv, p))
        elif g[0] == "add":
            vals.append(padd(vals[g[1]], vals[g[2]], p))
        elif g[0] == "sub":
            vals.append(padd(vals[g[1]], vals[g[2]], p, -1))
        else:
            vals.append(pmul(vals[g[1]], vals[g[2]], p))
    return vals


def homogeneise_tronque(portes, nv, p, D):
    """Composantes 0..D de chaque porte, calculées à partir des seules composantes <= D (coût O(s D^2))."""
    comps = []
    zero = {}
    for g in portes:
        if g[0] == "var":
            comps.append([zero, var(g[1], nv)] + [zero] * (D - 1))
        elif g[0] == "cst":
            comps.append([const(g[1], nv, p)] + [zero] * D)
        elif g[0] in ("add", "sub"):
            s = 1 if g[0] == "add" else -1
            comps.append([padd(comps[g[1]][k], comps[g[2]][k], p, s) for k in range(D + 1)])
        else:
            A, B = comps[g[1]], comps[g[2]]
            comps.append([_somme([pmul(A[i], B[k - i], p) for i in range(k + 1)], p) for k in range(D + 1)])
    return comps


def _somme(L, p):
    R = {}
    for X in L:
        R = padd(R, X, p)
    return R


def h0(comps, g, nv):
    return comps[g][0].get(tuple([0] * nv), 0)


def expressions_palette(portes, comps, nv, p, D):
    """Pour chaque noeud (g,k), k >= 1 : k = 1 -> forme linéaire {j: coef} ; k >= 2 -> {(u,i,v): coef},
    produit ordonné des noeuds (u,i)(v,k-i), 1 <= i <= k-1. Les coefficients (valeurs des paramètres) sont dans F_p."""
    ex = []
    for gi, g in enumerate(portes):
        e = [None] + [dict() for _ in range(D)]
        if g[0] == "var":
            e[1] = {g[1]: 1}
        elif g[0] in ("add", "sub"):
            s = 1 if g[0] == "add" else -1
            for k in range(1, D + 1):
                d = dict(ex[g[1]][k])
                for key, c in ex[g[2]][k].items():
                    d[key] = (d.get(key, 0) + s * c) % p
                e[k] = {a: c for a, c in d.items() if c}
        elif g[0] == "mul":
            a, b = g[1], g[2]
            ca, cb = h0(comps, a, nv), h0(comps, b, nv)
            for k in range(1, D + 1):
                d = {}
                if k >= 2:
                    for i in range(1, k):
                        d[(a, i, b)] = (d.get((a, i, b), 0) + 1) % p
                for key, c in ex[b][k].items():
                    d[key] = (d.get(key, 0) + ca * c) % p
                for key, c in ex[a][k].items():
                    d[key] = (d.get(key, 0) + cb * c) % p
                e[k] = {q: c for q, c in d.items() if c}
        ex.append(e)
    return ex


def evalue_palette(ex, nv, p, D, nportes):
    val = [[None] * (D + 1) for _ in range(nportes)]
    for k in range(1, D + 1):
        for g in range(nportes):
            if k == 1:
                val[g][1] = {e: c for e, c in ((tuple(1 if t == j else 0 for t in range(nv)), c)
                                               for j, c in ex[g][1].items())}
            else:
                R = {}
                for (u, i, v), c in ex[g][k].items():
                    R = padd(R, pscal(pmul(val[u][i], val[v][k - i], p), c, p), p)
                val[g][k] = R
    return val


def k3(rng, out):
    out.append("K3 · homogénéisation tronquée au degré D (annulation forcée) et couverture par la palette")
    for p in (2, 3, 5):
        for D in (3, 4, 5):
            nv = 4
            essais = 10
            ok_tr = ok_sum = ok_pal = ann = 0
            for _ in range(essais):
                portes, s, sdeg = circuit_aleatoire(nv, p, rng, cap=D)
                vals = polynome_formel(portes, nv, p)
                full = vals[s]
                comps = homogeneise_tronque(portes, nv, p, D)
                if sdeg[s] > D >= deg(full):
                    ann += 1
                if verifie(all(comps[s][k] == hom(full, k) for k in range(D + 1))):
                    ok_tr += 1
                if verifie(deg(full) <= D and _somme(comps[s], p) == full):
                    ok_sum += 1
                ex = expressions_palette(portes, comps, nv, p, D)
                val = evalue_palette(ex, nv, p, D, len(portes))
                if verifie(all(val[s][k] == comps[s][k] for k in range(1, D + 1))):
                    ok_pal += 1
            out.append(f"  p={p} D={D} : composantes <= D exactes {ok_tr}/{essais} ; somme = [C] {ok_sum}/{essais} ; "
                       f"palette en un même point de F_p {ok_pal}/{essais} ; degré syntaxique > D >= degré formel : {ann}/{essais}")
    # cas où le degré formel dépasse D : les composantes <= D restent exactes
    okg = 0
    for t in range(12):
        p = (2, 3, 5)[t % 3]
        portes, s, _ = circuit_aleatoire(4, p, rng, cap=7, nportes=9, annule=False)
        full = polynome_formel(portes, 4, p)[s]
        comps = homogeneise_tronque(portes, 4, p, 3)
        if verifie(all(comps[s][k] == hom(full, k) for k in range(4))):
            okg += 1
    out.append(f"  degré formel quelconque, troncature à D = 3 : composantes <= 3 exactes {okg}/12")


# ---------------------------------------------------------------- K4 · format par sommes de support

class Palette:
    """Palette universelle : g gates par degré 1..D ; feuilles = formes linéaires à paramètres neufs ;
    porte de degré k = somme des produits ordonnés de deux portes de degrés i et k-i, chacun pondéré
    par un paramètre neuf ; sortie désignée de degré k = première porte de degré k."""

    def __init__(self, nv, D, g):
        self.nv, self.D, self.g = nv, D, g
        self.h = 0
        self.feuille = {}  # (a, v) -> paramètre
        self.prod = {}  # (k, a) -> liste de (i, u, w, paramètre)
        for a in range(g):
            for v in range(nv):
                self.feuille[(a, v)] = self.h
                self.h += 1
        for k in range(2, D + 1):
            for a in range(g):
                L = []
                for i in range(1, k):
                    for u in range(g):
                        for w in range(g):
                            L.append((i, u, w, self.h))
                            self.h += 1
                self.prod[(k, a)] = L

    def arbres(self):
        """Pour chaque porte (k, a) : liste des arbres d'analyse ordonnés (histogramme trié, exposants en Z, noeuds)."""
        A = {}
        for a in range(self.g):
            A[(1, a)] = [((self.feuille[(a, v)],), tuple(1 if t == v else 0 for t in range(self.nv)), 1)
                         for v in range(self.nv)]
        for k in range(2, self.D + 1):
            for a in range(self.g):
                L = []
                for (i, u, w, q) in self.prod[(k, a)]:
                    for (m1, b1, n1) in A[(i, u)]:
                        for (m2, b2, n2) in A[(k - i, w)]:
                            L.append((tuple(sorted(m1 + m2 + (q,))),
                                      tuple(x + y for x, y in zip(b1, b2)), n1 + n2 + 1))
                A[(k, a)] = L
        return A

    def symbolique(self, p):
        """Polynômes des portes en (X, Z), exposants denses de longueur h + nv, coefficients mod p."""
        hv = self.h + self.nv
        S = {}

        def mono(q=None, v=None):
            e = [0] * hv
            if q is not None:
                e[q] += 1
            if v is not None:
                e[self.h + v] += 1
            return tuple(e)
        for a in range(self.g):
            S[(1, a)] = {mono(self.feuille[(a, v)], v): 1 for v in range(self.nv)}
        for k in range(2, self.D + 1):
            for a in range(self.g):
                R = {}
                for (i, u, w, q) in self.prod[(k, a)]:
                    R = padd(R, pmul({mono(q): 1}, pmul(S[(i, u)], S[(k - i, w)], p), p), p)
                S[(k, a)] = R
        return S

    def evalue(self, pt, p):
        """Polynômes des portes en Z au point de paramètres pt (dans F_p)."""
        nv = self.nv
        E = {}
        for a in range(self.g):
            E[(1, a)] = {tuple(1 if t == v else 0 for t in range(nv)): pt[self.feuille[(a, v)]] % p
                         for v in range(nv) if pt[self.feuille[(a, v)]] % p}
        for k in range(2, self.D + 1):
            for a in range(self.g):
                R = {}
                for (i, u, w, q) in self.prod[(k, a)]:
                    if pt[q] % p:
                        R = padd(R, pscal(pmul(E[(i, u)], E[(k - i, w)], p), pt[q], p), p)
                E[(k, a)] = R
        return E


def poids_scalaire(mu, pt, p):
    t = 1
    for q in mu:
        t = t * pt[q] % p
    return t


def k4(rng, out):
    out.append("K4 · format par sommes de support Y^Sigma (arbres d'analyse filtrés par support)")
    # Pour n = 3 et une porte par degré, les comptes d'arbres d'un même histogramme sont des multiples de 3! :
    # ils s'annulent modulo 2 et 3 (contrôle vide) ; on prend donc p = 5 et 7, et l'on compare aussi sur Z.
    configs = ((2, 2, 4, 1), (3, 2, 4, 1), (5, 2, 3, 2), (5, 3, 4, 1), (7, 3, 4, 1), (2, 2, 5, 1))
    GRAND = (1 << 61) - 1  # premier de Mersenne : les comptes entiers y sont représentés exactement
    for (p, n, D, g) in configs:
        nv = 2 * n
        pal = Palette(nv, D, g)
        A = pal.arbres()
        motifs = list(itertools.product((0, 1), repeat=n))
        supp = {support_motif(x): x for x in motifs}
        # (a) noeuds = 2k - 1, feuilles = k
        ok_n = all(len(mu) == 2 * k - 1 and nb == 2 * k - 1 and sum(b) == k
                   for k in range(n, D + 1) for (mu, b, nb) in A[(k, 0)])
        verifie(ok_n)
        nmax = max(nb for k in range(n, D + 1) for (_, _, nb) in A[(k, 0)])
        narbres = sum(len(A[(k, 0)]) for k in range(n, D + 1))
        # (b) comptes des arbres validés par support, par (x, histogramme) = coefficient symbolique
        cz = {}
        degres = set()
        for k in range(n, D + 1):
            for (mu, b, _) in A[(k, 0)]:
                S = support(b)
                if S in supp:
                    key = (supp[S], mu)
                    cz[key] = cz.get(key, 0) + 1
                    degres.add(len(mu))
        S = pal.symbolique(GRAND)
        sz = {}
        for k in range(n, D + 1):
            for e, c in S[(k, 0)].items():
                b = e[pal.h:]
                Sb = support(b)
                if Sb in supp:
                    mu = tuple(q for q in range(pal.h) for _ in range(e[q]))
                    key = (supp[Sb], mu)
                    sz[key] = (sz.get(key, 0) + c) % GRAND
        egal_z = verifie(cz == {a: c for a, c in sz.items() if c})
        compte = {a: c % p for a, c in cz.items() if c % p}
        symb = {a: c % p for a, c in sz.items() if c % p}
        verifie(compte == symb and len(compte) > 0)
        ncoef = len(compte)
        # (c) point aléatoire : somme des a^mu des arbres filtrés = somme de support des sorties
        okc = totc = 0
        for _ in range(3):
            pt = [rng.randrange(p) for _ in range(pal.h)]
            E = pal.evalue(pt, p)
            for x in motifs:
                Sx = support_motif(x)
                lhs = sum(poids_scalaire(mu, pt, p) for k in range(n, D + 1)
                          for (mu, b, _) in A[(k, 0)] if support(b) == Sx) % p
                rhs = sum(somme_support(E[(k, 0)], x) for k in range(n, D + 1)) % p
                totc += 1
                if verifie(lhs == rhs):
                    okc += 1
        # (f) variante rembourrée : X_pad^(2(D-k)), homogène de degré 2D-1, même valeur en a_pad = 1
        homog = all(len(mu) + 2 * (D - k) == 2 * D - 1 for k in range(n, D + 1) for (mu, _, _) in A[(k, 0)])
        verifie(homog)
        out.append(f"  p={p} n={n} D={D} palette {g}/degré (h={pal.h}) : {narbres} arbres ; noeuds = 2k-1 : {ok_n} "
                   f"(max {nmax} = 2D-1 : {nmax == 2 * D - 1}) ; comptes par (x, mu) = coefficients symboliques : sur Z "
                   f"{egal_z} ({len(cz)} coefficients), mod p {compte == symb} ({ncoef} non nuls) ; degrés en X présents {sorted(degres)} ; "
                   f"somme des a^mu filtrés = somme de support {okc}/{totc} ; rembourrage homogène 2D-1 : {homog}")
    # (e) poids scalaires : Somme_mu [X^mu] G(Y^Sigma(X)) a^mu = G(Y^Sigma(a)), pour deg G <= 2
    p, n, D = 3, 2, 3
    nv = 2 * n
    pal = Palette(nv, D, 1)
    S = pal.symbolique(p)
    motifs = list(itertools.product((0, 1), repeat=n))
    Ysig = {}
    for x in motifs:
        Sx = support_motif(x)
        R = {}
        for k in range(n, D + 1):
            for e, c in S[(k, 0)].items():
                if support(e[pal.h:]) == Sx:
                    m = e[:pal.h]
                    R[m] = (R.get(m, 0) + c) % p
        Ysig[x] = {m: c for m, c in R.items() if c}
    oke = 0
    for _ in range(6):
        G = [(rng.randrange(1, p), rng.choice(motifs), rng.choice(motifs + [None])) for _ in range(3)]
        GX = {}
        for (c, x1, x2) in G:
            t = pscal(Ysig[x1], c, p)
            if x2 is not None:
                t = pmul(t, Ysig[x2], p)
            GX = padd(GX, t, p)
        pt = [rng.randrange(p) for _ in range(pal.h)]
        lhs = sum(c * poids_scalaire(tuple(q for q in range(pal.h) for _ in range(m[q])), pt, p)
                  for m, c in GX.items()) % p
        ya = {x: sum(c * poids_scalaire(tuple(q for q in range(pal.h) for _ in range(m[q])), pt, p)
                     for m, c in Ysig[x].items()) % p for x in motifs}
        rhs = sum(c * ya[x1] * (ya[x2] if x2 is not None else 1) for (c, x1, x2) in G) % p
        if verifie(lhs == rhs):
            oke += 1
    out.append(f"  poids scalaires (p=3, n=2, D=3, deg G <= 2) : Somme_mu [X^mu]G(Y^Sigma(X)) a^mu = G(Y^Sigma(a)) {oke}/6")
    # identification de bout en bout : circuit juste sur le cube, deg <= D, annulation, palette, lecture
    oki = toti = 0
    for (p, n, D) in ((2, 2, 4), (3, 2, 4), (2, 3, 5), (5, 2, 3)):
        nv = 2 * n
        for _ in range(4):
            c, f = cible(n, p, rng)
            P = juste_aleatoire(n, D, p, f, rng)
            # circuit « somme de monômes » + bloc d'annulation (u+w)^p - u^p - w^p de degré syntaxique > D
            portes = [("var", j) for j in range(nv)] + [("cst", 0), ("cst", 1)]
            acc = nv  # constante 0
            for e, cf in P.items():
                cur = nv + 1
                for j, a in enumerate(e):
                    for _ in range(a):
                        portes.append(("mul", cur, j))
                        cur = len(portes) - 1
                portes.append(("cst", cf))
                portes.append(("mul", cur, len(portes) - 1))
                portes.append(("add", acc, len(portes) - 1))
                acc = len(portes) - 1
            u, w = 0, 1
            portes.append(("add", u, w))
            s1 = len(portes) - 1
            pw = {}
            for g0 in (s1, u, w):
                cur = g0
                for _ in range(p - 1):
                    portes.append(("mul", cur, g0))
                    cur = len(portes) - 1
                pw[g0] = cur
            portes.append(("sub", pw[s1], pw[u]))
            portes.append(("sub", len(portes) - 1, pw[w]))
            z = len(portes) - 1
            for _ in range(D):
                portes.append(("mul", z, 2))
                z = len(portes) - 1
            portes.append(("add", acc, z))
            s = len(portes) - 1
            comps = homogeneise_tronque(portes, nv, p, D)
            ex = expressions_palette(portes, comps, nv, p, D)
            val = evalue_palette(ex, nv, p, D, len(portes))
            for x in c:
                lu = sum(somme_support(val[s][k], x) for k in range(n, D + 1)) % p
                toti += 1
                if verifie(lu == c[x]):
                    oki += 1
    out.append(f"  identification de bout en bout (circuit juste sur le cube, deg <= D, annulation syntaxique) : "
               f"Y^Sigma_x(a) = c_x {oki}/{toti}")


# ---------------------------------------------------------------- K5 · témoins de l'énoncé

def k5(rng, out):
    out.append("K5 · témoins de l'énoncé")
    for p in (2, 3, 5):
        for n in (2, 3, 4):
            c, f = cible(n, p, rng)
            nv = 2 * n
            x0 = tuple([0] * n)
            # cycle 88 : T2 = C0 + (Z_(1,0)^2 - Z_(1,0)) Z_(2,0)...Z_(n,0), avec [C0] = f_n
            t = padd(mulvar(var(0, nv), 0), var(0, nv), p, -1)
            for i in range(1, n):
                t = pmul(t, var(2 * i, nv), p)
            T2 = padd(f, t, p)
            a1 = verifie(juste_sur_cube(T2, f, n, p) and deg(T2) == n + 1)
            a2 = verifie(case_motif(T2, x0) % p == (c[x0] - 1) % p)
            a3 = verifie(all(somme_support(T2, x) % p == c[x] for x in c))
            Q1 = pliage(T2, n, 1, p)
            a4 = verifie(all(case_motif(Q1, x) % p == c[x] for x in c))
            # D = 2n : f_n(Z^2)
            F2 = {tuple(2 * a for a in e): cf for e, cf in f.items()}
            b1 = verifie(juste_sur_cube(F2, f, n, p) and deg(F2) == (2 * n if f else -1))
            b2 = verifie(all(case_motif(F2, x) == 0 for x in c))
            b3 = verifie(all(somme_support(F2, x) % p == c[x] for x in c))
            Qn = pliage(F2, n, n, p)
            b4 = verifie(all(case_motif(Qn, x) % p == c[x] for x in c))
            Qm = pliage(F2, n, n - 1, p)
            faux = sum(1 for x in c if case_motif(Qm, x) % p != c[x])
            nz = sum(1 for x in c if c[x])
            b5 = verifie(faux == nz)
            out.append(f"  p={p} n={n} : T2 (deg n+1) juste sur le cube {a1}, case (0..0) lue c_0 - 1 {a2}, "
                       f"sommes de support justes {a3}, Q_1 juste {a4} ; f_n(Z^2) (deg 2n) juste {b1}, motif nul {b2}, "
                       f"sommes de support justes {b3}, Q_n juste {b4}, Q_(n-1) faux sur les {nz} cases non nulles {b5}")


# ---------------------------------------------------------------- K6 · marges d'exposant

def contraintes(tau, xi, kappa, logR, facteur_T=Fraction(1)):
    """Contraintes linéaires en eps (exposants de n, D = n^(1+eps)) : liste (nom, statut, f) avec f(eps) = marge.
    La contrainte tient si marge > 0. kappa = surcoût polylogarithmique (n^kappa)."""
    t = tau * facteur_T  # 2^T = n^(t) à un facteur 2 près
    return [
        ("l. 1074-1078, premier terme : 2^(-T) Õ(rD) = o(X0)", "démontré sous H1★",
         lambda e: (1 - xi) - (1 + e - t + kappa)),
        ("l. 1072-1078, second terme : O(V0) = Õ(r n^(0,8+eps)) = o(X0)", "démontré sous H1★",
         lambda e: (1 - xi) - (Fraction(8, 10) + e + kappa)),
        ("l. 1087-1095, 1225 : reconstruction r n^(0,82+eps) <= r n^0,95", "inférence d'échelle",
         lambda e: Fraction(95, 100) - (Fraction(82, 100) + e + kappa)),
        ("l. 1116-1121 : étiquetage <= r n^0,95", "inférence d'échelle",
         lambda e: Fraction(95, 100) - (Fraction(803, 1000) + e + 128 * logR + kappa)),
        ("l. 1216 : profils r n^(0,82+eps) dans le grand livre r n^0,90", "inférence d'échelle",
         lambda e: Fraction(90, 100) - (Fraction(82, 100) + e + kappa)),
        ("l. 1271 : terme Õ(X0) sous la limite r n^(1-xi/2)/2", "inchangé",
         lambda e: (1 - xi / 2) - (1 - xi + kappa)),
    ]


def dichotomie(cs, lo=Fraction(0), hi=Fraction(1), iterations=80):
    def tient(e):
        return all(f(e) > 0 for (_, _, f) in cs)
    if not tient(lo):
        return None
    for _ in range(iterations):
        mid = (lo + hi) / 2
        if tient(mid):
            lo = mid
        else:
            hi = mid
    return lo, hi


def k6(taus, logR, out):
    out.append("K6 · marges d'exposant pour D = n^(1+eps) (rationnels exacts ; T = floor(tau log2 n), l. 213, 834)")
    out.append("  contraintes toujours vraies pour D polynomial : l. 1292 (Rr(2D-1) <= L, soit 2D-1 <= r/R, exponentiel) ;"
               " l. 290-296 (c0 s D^2 <= M pour sigma' < sigma) ; l. 803-804 (t polynomial en nr)")
    for tau in taus:
        xi = tau / 3
        for nom_k, kappa in (("polylogs absorbés dans n^(xi/100) (l. 836-838)", xi / 100),
                             ("rho pris après eps (surcoût n^(O(rho)) -> 0)", Fraction(0))):
            cs = contraintes(tau, xi, kappa, logR)
            d = dichotomie(cs)
            # seuil exact de chaque contrainte affine : marge(0) / pente
            exacts = []
            for (nom, st, f) in cs:
                pente = f(Fraction(0)) - f(Fraction(1))
                exacts.append((f(Fraction(0)) / pente if pente else None, nom, st))
            liants = sorted((s, nom, st) for (s, nom, st) in exacts if s is not None)
            smin, nmin, _ = liants[0]
            attendu = tau - xi - kappa
            verifie(smin == attendu)
            verifie(d is not None and d[0] < smin <= d[1])
            # juste au-dessus du seuil, seule la première contrainte casse
            e_haut = smin + (liants[1][0] - smin) / 2
            cassees = [nom for (nom, st, f) in cs if f(e_haut) <= 0]
            verifie(cassees == [nmin])
            verifie(all(f(smin / 2) > 0 for (_, _, f) in cs))
            out.append(f"  tau={tau} ({nom_k}) : eps_max exact = {smin} = {smin / tau} tau ; dichotomie "
                       f"[{float(d[0]):.6g}, {float(d[1]):.6g}] ; première contrainte cassée : {nmin}")
            for (s, nom, st) in liants:
                out.append(f"      seuil {float(s):.6g} ({float(s / tau):.4g} tau) · marge à eps = 0 : n^{float(s):.4g} · {st} · {nom}")
            ind = [nom for (nom, st, f) in cs if (f(Fraction(0)) - f(Fraction(1))) == 0]
            for nom in ind:
                out.append(f"      indépendante de eps (tient) · {nom}")
    # contrefactuel : logarithme naturel (non retenu, l. 213 fixe la base 2)
    tau = taus[0]
    ln2 = Fraction(log(2)).limit_denominator(10 ** 9)
    cs = contraintes(tau, tau / 3, tau / 300, logR, facteur_T=ln2)
    pente = cs[0][2](Fraction(0)) - cs[0][2](Fraction(1))
    s0 = cs[0][2](Fraction(0)) / pente
    out.append(f"  contrefactuel non retenu (T = floor(tau ln n)) : premier terme -> eps < {float(s0 / tau):.4f} tau "
               f"(ln 2 approché à 1e-9)")
    # remarque non démontrée : xi abaissé à tau/100
    cs = contraintes(tau, tau / 100, tau / 10000, logR)
    pente = cs[0][2](Fraction(0)) - cs[0][2](Fraction(1))
    s1 = cs[0][2](Fraction(0)) / pente
    out.append(f"  remarque non démontrée (xi = tau/100, modification des constantes) : premier terme -> eps < "
               f"{float(s1 / tau):.4f} tau")
    # cible D = 2n : marge du premier terme 2^(-T) 2rn n^kappa / X0 <= 4 n^(-(tau - xi - kappa))
    out.append(f"  cible D = 2n : rapport (premier terme)/X0 <= 4 n^(-{tau - tau / 3 - tau / 300}) -> 0 ; "
               f"D = 2n <= n^(1+eps) dès que n^eps >= 2")


# ---------------------------------------------------------------- principal

def main():
    ap = argparse.ArgumentParser(description="CYC-0094 · expérience du rédacteur")
    ap.add_argument("--graine", type=int, default=94)
    ap.add_argument("--tau", nargs="*", default=["1/10000000", "1/1000", "1/100"],
                    help="valeurs de tau (constante non explicite des l. 834-836), en rationnels")
    ap.add_argument("--logR", default="1/10000000", help="log_n R <= 10^-7 (l. 836)")
    args = ap.parse_args()
    t0 = time.perf_counter()
    rng = random.Random(args.graine)
    out = [f"CYC-0094 · expérience du rédacteur · graine {args.graine} · Python stdlib · sortie déterministe"]
    k1(rng, out)
    k2(rng, out)
    k3(rng, out)
    k4(rng, out)
    k5(rng, out)
    k6([Fraction(t) for t in args.tau], Fraction(args.logR), out)
    out.append(f"BILAN : {COMPTE['controles']} contrôles, {COMPTE['echecs']} échecs")
    print("\n".join(out))
    print(f"durée mesurée : {time.perf_counter() - t0:.2f} s", file=sys.stderr)
    return 0 if COMPTE["echecs"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
