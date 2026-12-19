#!/usr/bin/env python3
"""CYC-0086 · rédacteur · expérience exacte, indépendante des programmes des explorateurs.

Usage, depuis la racine du projet :
    python3 -B laboratoire/07_EXPERIMENTS/CYC-0086/experience.py            # tout (n = 3, 4 tout k ; n = 5, k <= 5)
    python3 -B laboratoire/07_EXPERIMENTS/CYC-0086/experience.py rapide     # n = 3 et n = 4 jusqu'à k = 5

Bibliothèque standard seulement ; toutes les probabilités sont des fractions exactes
(les écarts-types, CV et Var ln r sont des flottants calculés à partir de sommes exactes).

Méthode (écrite sans reprendre le code des explorateurs) :
  * classes normalisées : r(F) = 2^(k-1) s(F) (théorème 1 de la démonstration) ; s(F) compte
    les circuits minimaux dont les portes internes calculent des fonctions normales (valeur 0 en 0) ;
  * une classe normalisée = un ensemble T de k-1 fonctions normales + la sortie F, et un câblage
    sans cycle (fils non ordonnés, type) ; la classe est déterminée par ces données (fonctions de
    portes distinctes) ;
  * états : orbites, sous le groupe G des permutations et translations des entrées, des ensembles
    calculables de fonctions normales, niveau par niveau ; forme canonique par le plus petit
    élément d'orbite et son stabilisateur ;
  * pour chaque orbite de fonctions de complexité k, de représentant F0, on collecte TOUS les
    ensembles T de F0 (dédoublonnés comme ensembles, et non pondérés par 1/rem comme chez B), puis on
    énumère explicitement tous leurs câblages sans cycle ;
  * les quantités qui dépendent du profil (déplacements, dim D, densité sur S3) sont moyennées sur
    les 2^n translatées ; elles sont invariantes par permutation des variables.
Contrôles : force brute (16 types et constantes à k <= 2 ; 10 types à k = 3) ; formule de la tranche
de lecture unique par une décomposition canonique propre ; identité de la proposition 5 assertée sur
chaque triplet (Gamma, v, theta) ; séries génératrices propres pour Lambda_RO(N).
"""
import sys
import os
import time
import json
import math
import itertools
from fractions import Fraction
from math import comb

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIES = os.path.join(ICI, 'sorties')
JOURNAL = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    JOURNAL.append(s)


def dfact(b):
    """(2b-3)!! pour b >= 1 (vaut 1 pour b = 1, 2)."""
    r = 1
    for i in range(1, 2 * b - 2, 2):
        r *= i
    return r


# ---------------------------------------------------------------------------
# Cube, profil, translations
# ---------------------------------------------------------------------------
class Cube:
    def __init__(self, n):
        self.n = n
        self.N = N = 1 << n
        self.FULL = FULL = (1 << N) - 1
        self.X = [sum(1 << x for x in range(N) if (x >> i) & 1) for i in range(n)]
        self.M0 = [sum(1 << x for x in range(N) if not (x >> i) & 1) for i in range(n)]
        self.M1 = [FULL ^ m for m in self.M0]
        self.SH = [1 << i for i in range(n)]
        self.MASK23 = sum(1 << x for x in range(N) if bin(x).count('1') in (2, 3))
        self.dimP = comb(n, 2) + comb(n, 3)
        self.SPH3 = [sum(1 << x for x in range(N) if bin(x ^ e).count('1') == 3) for e in range(N)]
        self.t3 = comb(n, 3)

    def tr(self, f, a):
        """f o tau_a : x -> f(x xor a)."""
        M0, M1, SH = self.M0, self.M1, self.SH
        i = 0
        while a:
            if a & 1:
                s = SH[i]
                f = ((f & M0[i]) << s) | ((f & M1[i]) >> s)
            a >>= 1
            i += 1
        return f

    def anf(self, f):
        M0, SH = self.M0, self.SH
        for i in range(self.n):
            f ^= (f & M0[i]) << SH[i]
        return f

    def prof(self, f):
        """pi(f) : coefficients a_S, |S| in {2, 3}, comme masque dans l'espace des indices."""
        return self.anf(f) & self.MASK23

    def norm(self, f):
        return f ^ self.FULL if f & 1 else f

    def ops(self, u, v, base):
        """Fonctions normales calculées par une porte non dégénérée sur deux fils normaux."""
        F = self.FULL
        if base == 'B2':
            return (u & v, u & (v ^ F), (u ^ F) & v, u | v, u ^ v)
        return (u & v, u & (v ^ F), (u ^ F) & v, u | v)

    def essentielles(self, f):
        return [i for i in range(self.n) if f ^ self.tr(f, 1 << i)]


def rang(vecs):
    base = []
    for v in vecs:
        for b in base:
            v = min(v, v ^ b)
        if v:
            base.append(v)
    return len(base)


# ---------------------------------------------------------------------------
# Groupe des permutations et translations des entrées
# ---------------------------------------------------------------------------
class Groupe:
    def __init__(self, cube):
        n, N = cube.n, cube.N
        self.cube = cube
        elems = []
        for p in itertools.permutations(range(n)):
            base = []
            for x in range(N):
                y = 0
                for i in range(n):
                    if (x >> i) & 1:
                        y |= 1 << p[i]
                base.append(y)
            for a in range(N):
                elems.append(tuple(y ^ a for y in base))
        self.elems = elems
        self.size = len(elems)
        idx = {pm: i for i, pm in enumerate(elems)}
        inv = []
        for pm in elems:
            q = [0] * N
            for x in range(N):
                q[pm[x]] = x
            inv.append(idx[tuple(q)])
        self.inv = inv
        nb = max(1, N // 8)
        larg = min(8, N)
        tabs = []
        for pm in elems:
            ts = []
            for j in range(nb):
                T = [0] * (1 << larg)
                for byte in range(1, 1 << larg):
                    low = (byte & -byte).bit_length() - 1
                    T[byte] = T[byte & (byte - 1)] | (1 << pm[8 * j + low])
                ts.append(T)
            tabs.append(ts)
        self.tabs = tabs
        FULL = cube.FULL
        if nb == 1:
            def app(g, f):
                r = tabs[g][0][f]
                return r ^ FULL if r & 1 else r
        elif nb == 2:
            def app(g, f):
                t = tabs[g]
                r = t[0][f & 255] | t[1][f >> 8]
                return r ^ FULL if r & 1 else r
        else:
            def app(g, f):
                t = tabs[g]
                r = t[0][f & 255] | t[1][(f >> 8) & 255] | t[2][(f >> 16) & 255] | t[3][f >> 24]
                return r ^ FULL if r & 1 else r
        self.app = app


class Orbites:
    """Orbites de fonctions normales sous G ; info[f] = (oid, h) avec h . rep = f (stocké en un entier)."""

    def __init__(self, G):
        self.G = G
        self.info = {}
        self.reps = []   # (rep, stab, taille, elements)

    def get(self, f):
        r = self.info.get(f)
        if r is None:
            self._nouvelle(f)
            r = self.info[f]
        return r >> 16, r & 0xFFFF

    def _nouvelle(self, f):
        app, G = self.G.app, self.G
        rep = min(app(g, f) for g in range(G.size))
        oid = len(self.reps)
        stab = []
        elems = []
        info = self.info
        for h in range(G.size):
            y = app(h, rep)
            if y == rep:
                stab.append(h)
            if y not in info:
                info[y] = (oid << 16) | h
                elems.append(y)
        self.reps.append((rep, stab, len(elems), elems))
        assert len(elems) * len(stab) == G.size

    def canon(self, S):
        """Forme canonique d'un ensemble de fonctions normales, et |Stab(S)|."""
        app, inv = self.G.app, self.G.inv
        infos = [self.get(f) for f in S]
        c0 = min(self.reps[o][0] for o, h in infos)
        best = None
        cnt = 0
        for f, (o, h) in zip(S, infos):
            rep, stab, _, _ = self.reps[o]
            if rep != c0:
                continue
            hi = inv[h]
            S1 = [app(hi, x) for x in S]
            for st in stab:
                img = tuple(sorted(app(st, x) for x in S1))
                if best is None or img < best:
                    best = img
                    cnt = 1
                elif img == best:
                    cnt += 1
        return best, cnt


# ---------------------------------------------------------------------------
# Types de portes
# ---------------------------------------------------------------------------
def types_pour(cube, y, z, w, base):
    """Liste des types (orientation (y, z)) tels que phi(y, z) = w.
    ('E', a, b, c) : (y^a)(z^b)^c ; ('X', c) : y^z^c."""
    F = cube.FULL
    pats = ((0, 0, ~(y | z) & F), (0, 1, ~y & z & F), (1, 0, y & ~z & F), (1, 1, y & z))
    fixe = {}
    libres = []
    for py, pz, P in pats:
        if not P:
            libres.append((py, pz))
            continue
        q = w & P
        if q == 0:
            fixe[(py, pz)] = 0
        elif q == P:
            fixe[(py, pz)] = 1
        else:
            return []
    res = []
    for comp in itertools.product((0, 1), repeat=len(libres)):
        tab = dict(fixe)
        for (pt, v) in zip(libres, comp):
            tab[pt] = v
        poids = sum(tab.values())
        if poids % 2 == 1:
            c = 0 if poids == 1 else 1
            cible = 1 if poids == 1 else 0
            (py, pz) = [pt for pt, v in tab.items() if v == cible][0]
            res.append(('E', 1 ^ py, 1 ^ pz, c))
        else:
            if tab[(0, 0)] == tab[(1, 1)] and tab[(0, 1)] == tab[(1, 0)] and tab[(0, 0)] != tab[(0, 1)]:
                if base == 'B2':
                    res.append(('X', tab[(0, 0)]))
            else:
                raise AssertionError('type dégénéré : la porte calculerait une fonction d un seul fil')
    return res


def porte(cube, ty, y, z):
    F = cube.FULL
    if ty[0] == 'E':
        _, a, b, c = ty
        return ((y ^ (F if a else 0)) & (z ^ (F if b else 0))) ^ (F if c else 0)
    return y ^ z ^ (F if ty[1] else 0)


# ---------------------------------------------------------------------------
# Énumération exacte
# ---------------------------------------------------------------------------
class Enumeration:
    def __init__(self, n, K, base='B2'):
        self.n, self.K, self.base = n, K, base
        self.cube = Cube(n)
        self.G = Groupe(self.cube)
        self.orb = Orbites(self.G)
        self.cout = {0: 0}
        for x in self.cube.X:
            self.cout[x] = 0
        self.niveaux = []

    def marquer(self, g, c):
        o, h = self.orb.get(g)
        for y in self.orb.reps[o][3]:
            if y not in self.cout:
                self.cout[y] = c

    def extensions(self, S):
        cube, base = self.cube, self.base
        Wl = cube.X + list(S)
        present = set(Wl)
        present.add(0)
        ex = set()
        L = len(Wl)
        for i in range(L):
            u = Wl[i]
            for j in range(i + 1, L):
                for g in cube.ops(u, Wl[j], base):
                    if g not in present:
                        ex.add(g)
        return Wl, present, ex

    def construire(self):
        t0 = time.time()
        niveaux = [{(): 1}]
        for j in range(0, max(self.K - 1, 1)):
            suiv = {}
            stocker = j + 1 <= self.K - 2
            for S in niveaux[j]:
                Wl, present, ex = self.extensions(S)
                for g in ex:
                    if g not in self.cout:
                        self.marquer(g, j + 1)
                if stocker:
                    for g in ex:
                        c, st = self.orb.canon(S + (g,))
                        suiv[c] = self.G.size // st
            log(f'  [{self.base} n={self.n}] niveau {j}: {len(niveaux[j])} orbites d états ; '
                f'coûts connus jusqu à {j + 1} ({len(self.cout)} normales) ; {time.time() - t0:.1f} s')
            if stocker:
                niveaux.append(suiv)
        self.niveaux = niveaux

    def classes_de_niveau(self, k):
        """dict oid -> ensemble des T (frozenset) des circuits minimaux normalisés de rep."""
        cube, base, orb, app, inv = self.cube, self.base, self.orb, self.G.app, self.G.inv
        cout = self.cout
        hits = {}
        for S in self.niveaux[k - 2]:
            Wl, present, ex = self.extensions(S)
            for g in ex:
                Fs = set()
                for u in Wl:
                    for F in cube.ops(g, u, base):
                        if F in present or F == g:
                            continue
                        if cout.get(F, k) == k:
                            Fs.add(F)
                if not Fs:
                    continue
                T0 = S + (g,)
                for F in Fs:
                    o, h = orb.get(F)
                    rep, stab, _, _ = orb.reps[o]
                    hi = inv[h]
                    T1 = [app(hi, x) for x in T0]
                    b = hits.get(o)
                    if b is None:
                        b = hits[o] = set()
                    for st in stab:
                        b.add(frozenset(app(st, x) for x in T1))
        return hits

    def circuits(self, T, F0):
        """Tous les câblages sans cycle de T + {F0} : listes de (i, j, type) par porte ;
        fils 0..n-1 = variables, n.. = éléments de T dans l'ordre de Tl."""
        cube, n, base = self.cube, self.n, self.base
        Tl = sorted(T)
        fils = cube.X + Tl
        portes = Tl + [F0]
        k = len(portes)
        opts = []
        for gi, w in enumerate(portes):
            o = []
            cand = [i for i in range(len(fils)) if i != n + gi]
            for a in range(len(cand)):
                i = cand[a]
                for b in range(a + 1, len(cand)):
                    j = cand[b]
                    for ty in types_pour(cube, fils[i], fils[j], w, base):
                        o.append((i, j, ty))
            if not o:
                return Tl, []
            opts.append(o)
        res = []
        par = [0] * k   # masques des parents (portes)

        def acyclique():
            fait = 0
            tout = (1 << k) - 1
            prog = True
            while fait != tout and prog:
                prog = False
                for i in range(k):
                    if not (fait >> i) & 1 and (par[i] & fait) == par[i]:
                        fait |= 1 << i
                        prog = True
            return fait == tout

        choix = [None] * k

        def rec(i):
            if i == k:
                if acyclique():
                    res.append(list(choix))
                return
            for (a, b, ty) in opts[i]:
                m = 0
                if a >= n:
                    m |= 1 << (a - n)
                if b >= n:
                    m |= 1 << (b - n)
                par[i] = m
                choix[i] = (a, b, ty)
                rec(i + 1)
            par[i] = 0
        rec(0)
        return Tl, res


# ---------------------------------------------------------------------------
# Statistiques par circuit
# ---------------------------------------------------------------------------
LCMD = 2940   # 7 * ppcm(1..7)


class Accu:
    def __init__(self):
        self.s = 0
        self.avecET = 0          # circuits (x 2^n translatées) ayant une porte ET
        self.Pnz = 0             # somme sur (Gamma, a) de LCMD * P(delta != 0 | Gamma_a), si ET
        self.outET = 0           # (Gamma, a) avec sortie ET
        self.Pout = 0            # LCMD * P(delta != 0 | sortie) sommé sur sortie ET
        self.zeroYZ = 0          # sortie ET et pi(Y) = pi(Z) = 0
        self.avecInt = 0
        self.Pint = 0            # LCMD * moyenne sur portes ET internes
        self.ref_out_num = 0     # tirage de référence : LCMD * P(v = sortie, delta != 0)
        self.ref_out_den = 0     # LCMD * P(v = sortie)
        self.ref_int_num = 0
        self.ref_int_den = 0
        self.rej = 0             # LCMD * P(rejet | Gamma) sommé (x 2^n)
        self.rej_tot = 0         # nombre de (v, theta) rejetés, sommé sur Gamma (x 2^n)
        self.trip_tot = 0        # nombre de (v, theta), sommé sur Gamma (x 2^n)
        self.dims = {}
        self.ro = 0              # circuits qui sont des formules de lecture unique
        self.verif_identite = 0


def stats_circuit(E, Tl, F0, ch, acc, k):
    cube, n = E.cube, E.n
    FULL = cube.FULL
    fils = cube.X + Tl
    portes = Tl + [F0]
    kk = len(portes)
    # ordre topologique
    par = [[w - n for w in (c[0], c[1]) if w >= n] for c in ch]
    topo = []
    fait = set()
    while len(topo) < kk:
        for i in range(kk):
            if i not in fait and all(p in fait for p in par[i]):
                topo.append(i)
                fait.add(i)
    # sortie : toutes les portes ancêtres de la sortie
    anc = set()
    pile = [kk - 1]
    while pile:
        x = pile.pop()
        if x in anc:
            continue
        anc.add(x)
        pile.extend(par[x])
    assert len(anc) == kk, 'porte inutile dans un circuit de taille C(F)'
    lus = {}
    for c in ch:
        for w in (c[0], c[1]):
            lus[w] = lus.get(w, 0) + 1
    if all(v == 1 for v in lus.values()):
        acc.ro += 1

    def evaluer(force=None, val=None, nouv=None):
        vals = list(fils) + [None]
        vals[n + kk - 1] = None
        for i in topo:
            a, b, ty = ch[i]
            if i == force:
                v = val
            else:
                t = nouv if (nouv is not None and i == nouv[0]) else None
                v = porte(cube, t[1] if t else ty, vals[a], vals[b])
            vals[n + i] = v
        return vals[n + kk - 1]

    # vérification : chaque porte calcule sa fonction
    vals = list(fils) + [None]
    for i in topo:
        a, b, ty = ch[i]
        v = porte(cube, ty, vals[a], vals[b])
        assert v == portes[i], 'type incohérent'
        vals[n + i] = v
    ET = [i for i in range(kk) if ch[i][2][0] == 'E']
    nET = len(ET)
    out = kk - 1
    donnees = []    # (est_sortie, d, Y, Z)
    nrej_tot = 0
    for i in ET:
        a, b, ty = ch[i]
        Y, Z = vals[a], vals[b]
        _, pa, pb, pc = ty
        if i == out:
            d = FULL
        else:
            d = evaluer(force=i, val=0) ^ evaluer(force=i, val=FULL)
        for th in range(1, 8):
            al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
            ty2 = ('E', pa ^ al, pb ^ be, pc ^ ga)
            Fth = evaluer(nouv=(i, ty2))
            e = F0 ^ Fth
            cth = ga ^ (pa & be) ^ (pb & al) ^ (al & be)
            attendu = d & ((Z if al else 0) ^ (Y if be else 0) ^ (FULL if cth else 0))
            assert e == attendu, 'identité de la proposition 5'
            acc.verif_identite += 1
            if E.cout.get(cube.norm(Fth), k) < k:
                nrej_tot += 1
        donnees.append((i == out, d, Y, Z))
    NT = 1 << n
    acc.s += 1
    nint = sum(1 for (o, _, _, _) in donnees if not o)
    for a in range(NT):
        vecs = []
        sommeNZ = 0
        sommeINT = 0
        outv = None
        for (o, d, Y, Z) in donnees:
            dt = cube.tr(d, a)
            u3 = cube.prof(dt)
            u2 = cube.prof(dt & cube.tr(Y, a))
            u1 = cube.prof(dt & cube.tr(Z, a))
            rv = rang((u1, u2, u3))
            nz = 8 - (1 << (3 - rv))
            vecs.extend((u1, u2, u3))
            sommeNZ += nz
            if o:
                outv = (nz, rv)
            else:
                sommeINT += nz
        dimD = rang(vecs)
        acc.dims[dimD] = acc.dims.get(dimD, 0) + 1
        if nET:
            acc.avecET += 1
            acc.Pnz += (LCMD // (7 * nET)) * sommeNZ
            acc.rej += (LCMD // (7 * nET)) * nrej_tot
            if outv is not None:
                acc.ref_out_num += (LCMD // (7 * nET)) * outv[0]
                acc.ref_out_den += (LCMD // nET)
            if nint:
                acc.ref_int_num += (LCMD // (7 * nET)) * sommeINT
                acc.ref_int_den += (LCMD // nET) * nint
        acc.rej_tot += nrej_tot
        acc.trip_tot += 7 * nET
        if outv is not None:
            acc.outET += 1
            acc.Pout += (LCMD // 7) * outv[0]
            if outv[1] == 0:
                acc.zeroYZ += 1
        if nint:
            acc.avecInt += 1
            acc.Pint += (LCMD // (7 * nint)) * sommeINT


# ---------------------------------------------------------------------------
# Tranche de lecture unique : décomposition canonique (propre au rédacteur)
# ---------------------------------------------------------------------------
def restreindre(cube, f, garder_mask_bits):
    """g(x) = f(x avec les variables hors de 'garder' mises à 0)."""
    N = cube.N
    g = 0
    for x in range(N):
        if (f >> (x & garder_mask_bits)) & 1:
            g |= 1 << x
    return g


def s_lecture_unique(cube, f, V):
    """prod (2b-3)!! sur l'arbre canonique ; None si f (essentielle sur V) n'est pas de lecture unique."""
    if len(V) == 1:
        return 1
    tr = cube.tr
    # graphe d'interaction
    adj = {i: set() for i in V}
    for x in range(len(V)):
        for y in range(x + 1, len(V)):
            i, j = V[x], V[y]
            ei, ej = 1 << i, 1 << j
            if f ^ tr(f, ei) ^ tr(f, ej) ^ tr(f, ei | ej):
                adj[i].add(j)
                adj[j].add(i)
    comps = []
    vus = set()
    for i in V:
        if i in vus:
            continue
        c = []
        pile = [i]
        while pile:
            x = pile.pop()
            if x in vus:
                continue
            vus.add(x)
            c.append(x)
            pile.extend(adj[x])
        comps.append(sorted(c))
    if len(comps) >= 2:
        prod = dfact(len(comps))
        for C in comps:
            mb = sum(1 << i for i in C)
            g = restreindre(cube, f, mb)
            sub = s_lecture_unique(cube, g, C)
            if sub is None:
                return None
            prod *= sub
        return prod
    mV = sum(1 << i for i in V)
    for c in (0, 1):
        h = f ^ (cube.FULL if c else 0)
        pts = [x for x in range(cube.N) if (h >> x) & 1 and not (x & ~mV)]
        if not pts:
            continue
        facteurs = []
        for r in range(1, len(V) + 1):
            for A in itertools.combinations(V, r):
                mA = sum(1 << i for i in A)
                mB = mV ^ mA
                pa = set(x & mA for x in pts)
                pb = set(x & mB for x in pts)
                if len(pa) * len(pb) == len(pts):
                    facteurs.append(frozenset(A))
        atomes = [A for A in facteurs if not any(B < A for B in facteurs)]
        if len(atomes) >= 2:
            assert sum(len(A) for A in atomes) == len(V)
            prod = dfact(len(atomes))
            for A in atomes:
                mA = sum(1 << i for i in A)
                pa = set(x & mA for x in pts)
                g = 0
                for x in range(cube.N):
                    if (x & mA) in pa:
                        g |= 1 << x
                sub = s_lecture_unique(cube, g, sorted(A))
                if sub is None:
                    return None
                prod *= sub
            return prod
    return None


# ---------------------------------------------------------------------------
# Séries génératrices : Lambda_RO(N)
# ---------------------------------------------------------------------------
def conv(d1, d2):
    r = {}
    for v1, c1 in d1.items():
        for v2, c2 in d2.items():
            v = v1 * v2
            r[v] = r.get(v, 0) + c1 * c2
    return r


def ajoute(d, e, m=1):
    for v, c in e.items():
        d[v] = d.get(v, 0) + m * c


def lois_ro(Nmax, base='B2'):
    """dist[N] : {s : nombre de fonctions normales de lecture unique sur N variables (toutes essentielles)}."""
    Xd = {}
    Ad = {}
    enfX = {1: {1: 1}}           # enfants d'un noeud XOR
    enfA = {1: {1: 2}}           # enfants d'un noeud ET
    QX = {1: {}}
    QA = {1: {}}
    res = {}
    for N in range(1, Nmax + 1):
        if N >= 2:
            for b in range(2, N + 1):
                for (Q, enf) in ((QX, enfX), (QA, enfA)):
                    if base == 'ET' and Q is QX:
                        continue
                    Q.setdefault(b, {})
                    acc = {}
                    for j in range(1, N - b + 2):
                        prev = Q[b - 1].get(N - j)
                        if not prev:
                            continue
                        ajoute(acc, conv(enf[j], prev), comb(N - 1, j - 1))
                    Q[b][N] = acc
            X = {}
            A = {}
            for b in range(2, N + 1):
                w = dfact(b)
                if base == 'B2':
                    for v, c in QX[b][N].items():
                        X[v * w] = X.get(v * w, 0) + c
                for v, c in QA[b][N].items():
                    A[v * w] = A.get(v * w, 0) + c
            Xd[N], Ad[N] = X, A
            eX = dict(A)
            eA = {}
            ajoute(eA, A)
            if base == 'B2':
                ajoute(eA, X, 2)
            enfX[N] = eX
            enfA[N] = eA
            tot = {}
            ajoute(tot, X)
            ajoute(tot, A)
            res[N] = tot
        QX[1][N] = enfX[N]
        QA[1][N] = enfA[N]
    return res


def stats_loi(d):
    """d : {valeur : multiplicité}. Lambda = TV(uniforme, pondérée par la valeur) exact ; Var ln."""
    M = sum(d.values())
    S = sum(v * c for v, c in d.items())
    lam = Fraction(0)
    for v, c in d.items():
        lam += c * abs(Fraction(1, M) - Fraction(v, S))
    lam /= 2
    m1 = sum(c * math.log(v) for v, c in d.items()) / M
    m2 = sum(c * math.log(v) ** 2 for v, c in d.items()) / M
    return M, S, lam, m2 - m1 * m1, math.log(S / M) - m1


# ---------------------------------------------------------------------------
# Force brute (contrôle indépendant du théorème 1 et de la normalisation)
# ---------------------------------------------------------------------------
def transpose4(phi):
    # phi : 4 bits, bit (2y+z) = phi(y, z)
    b00, b01, b10, b11 = phi & 1, (phi >> 1) & 1, (phi >> 2) & 1, (phi >> 3) & 1
    return b00 | (b10 << 1) | (b01 << 2) | (b11 << 3)


def appliquer4(cube, phi, y, z):
    F = cube.FULL
    r = 0
    if phi & 1:
        r |= ~y & ~z & F
    if phi & 2:
        r |= ~y & z & F
    if phi & 4:
        r |= y & ~z & F
    if phi & 8:
        r |= y & z
    return r


def force_brute(n, kmax):
    """r(F) par énumération des programmes. k <= 2 : 16 types, constantes, fils ordonnés quelconques.
    k = 3 : 10 types non dégénérés, fils distincts non constants (remarque de l'énoncé)."""
    cube = Cube(n)
    F = cube.FULL
    sources = [0, F] + cube.X
    cout = {s: 0 for s in sources}
    classes = {}   # k -> {F: set(cles)}
    nondeg = [p for p in range(16) if p not in (0, 15, 3, 12, 5, 10)]   # 10 types
    for k in range(1, kmax + 1):
        trouve = {}
        complet = k <= 2

        def rec(wires, prog, reste):
            if reste == 0:
                out = prog[-1][0]
                if out in cout and cout[out] < k:
                    return
                cle = frozenset(prog)
                trouve.setdefault(out, set()).add(cle)
                return
            L = len(wires)
            for i in range(L):
                for j in range(i if complet else i + 1, L):
                    if not complet and (wires[i] in (0, F) or wires[j] in (0, F)):
                        continue
                    y, z = wires[i], wires[j]
                    for phi in (range(16) if complet else nondeg):
                        g = appliquer4(cube, phi, y, z)
                        if y < z:
                            t = (g, (y, z), phi)
                        elif y > z:
                            t = (g, (z, y), transpose4(phi))
                        else:
                            t = (g, (y, z), min(phi, transpose4(phi)))
                        rec(wires + [g], prog + [t], reste - 1)
        rec(list(sources), [], k)
        for f in trouve:
            if f not in cout:
                cout[f] = k
        classes[k] = {f: len(c) for f, c in trouve.items() if cout[f] == k}
    return cube, classes


# ---------------------------------------------------------------------------
# Statistiques d'une loi de r
# ---------------------------------------------------------------------------
def stats_r(paires):
    """paires : liste (multiplicité, r). Retourne dict."""
    N = sum(m for m, r in paires)
    R = sum(m * r for m, r in paires)
    moy = Fraction(R, N)
    m2 = Fraction(sum(m * r * r for m, r in paires), N)
    var = m2 - moy * moy
    lam = sum(m * abs(Fraction(1, N) - Fraction(r, R)) for m, r in paires) / 2
    l1 = sum(m * math.log(r) for m, r in paires) / N
    l2 = sum(m * math.log(r) ** 2 for m, r in paires) / N
    return {'N': N, 'min': min(r for m, r in paires), 'max': max(r for m, r in paires),
            'moyenne': float(moy), 'CV': math.sqrt(float(var)) / float(moy), 'Lambda': lam,
            'Var_ln_r': l2 - l1 * l1}


def queue_binomiale(t, eps):
    return Fraction(sum(comb(t, c) for c in range(t + 1) if abs(2 * c - t) >= 2 * eps * t), 2 ** t)


EPS = [Fraction(1, 10), Fraction(1, 5), Fraction(1, 4), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2)]


# ---------------------------------------------------------------------------
# Valeurs des explorateurs (tables de leurs rapports), pour comparaison
# ---------------------------------------------------------------------------
REF_B = {  # (n, k): (|E=k|, rmin, rmax, moyenne, CV, Lambda, Var ln r, P(d!=0), P sortie, P interne,
           #          P(piY=piZ=0|sortie ET), E dim D, dim max, rejet)
    (4, 2): (456, 2, 6, 2.63, .554, Fraction(96, 475), .160, .408, .416, .623, .273, 1.68, 3, .000),
    (4, 3): (2474, 4, 60, 8.39, .967, Fraction(70616, 214001), .436, .645, .575, .757, .048, 3.28, 6, .063),
    (4, 4): (10624, 8, 408, 31.27, 1.281, Fraction(21867, 57436), .748, .753, .732, .800, .008, 4.37, 7, .286),
    (4, 5): (24184, 16, 1728, 237.32, 1.243, Fraction(2953548, 7530293), 1.396, .818, .797, .847, .000, 5.23, 9, .459),
    (4, 6): (25008, 64, 48384, 2881.60, 1.210, Fraction(7485884, 18332427), 1.498, .841, .831, .860, .000, 5.77, 10, .592),
    (4, 7): (2720, 24320, 473664, 57981.74, 1.039, Fraction(15002, 62339), .258, .805, .853, .813, .000, 5.65, 10, .754),
    (5, 2): (1140, 2, 6, 2.63, .554, Fraction(96, 475), .160, .408, .416, .623, .273, 1.68, 3, .000),
    (5, 3): (11570, 4, 60, 7.73, 1.022, Fraction(4312, 13261), .388, .654, .578, .766, .041, 3.35, 6, .034),
    (5, 4): (109826, 8, 840, 23.90, 1.441, Fraction(217616192, 600473655), .640, .765, .669, .828, .007, 4.68, 8, .137),
    (5, 5): (995240, 16, 1728, 80.64, 1.736, Fraction(479877652, 1040050681), 1.024, .830, .746, .868, .001, 6.09, 11, .221),
    (5, 6): (8430800, 32, 48384, 328.10, 2.308, Fraction(5410404218, 10844854195), 1.415, .872, .810, .896, .000, 7.34, 13, .313),
}
REF_A = {  # (n, k): (|E=k|, rmin, rmax, moyenne, CV, Lambda, Var ln r) ; brassage (P, sortie, interne)
    (3, 2): (114, 2, 6, 2.63, .554, .202, .160), (3, 3): (80, 12, 24, 18.0, .228, .100, .049),
    (3, 4): (24, 336, 408, 360, .094, .044, .008),
    (4, 3): (2474, 4, 60, 8.39, .967, .330, .436), (4, 4): (10624, 8, 408, 31.27, 1.281, .381, .748),
    (5, 3): (11570, 4, 60, 7.73, 1.022, .325, .388),
}
REF_A_BRASSAGE = {(4, 2): (.401, .327, .490), (4, 3): (.644, .533, .699), (4, 4): (.753, .702, .766),
                  (5, 3): (.653, .540, .709)}
REF_A_DIM_N4K4 = {0: 31872, 3: 121344, 4: 16128, 5: 94848, 6: 45696, 7: 22272}
REF_A_ACCEPT = {(4, 3): .865, (4, 4): .617, (3, 4): .338}
REF_C_BRASSAGE = {(4, 2): (.408, .416, .623), (4, 3): (.645, .584, .757), (4, 4): (.753, .746, .800),
                  (4, 5): (.818, .810, .847), (5, 3): (.654, .583, .766), (5, 4): (.765, .682, .828)}
REF_C_DENSITE_GLOBALE = {(4, 3): (.320, .375), (5, 3): (.335, .424)}   # seuil 1/4 : (nu, rho)
REF_C_DENSITE_NU = {(4, 2): .351, (4, 3): .320, (4, 4): .137}         # seuil 1/4, densité globale
REF_RO = {3: .2021, 4: .3082, 5: .3519, 6: .3654, 8: .5044, 10: .5471, 12: .6196, 15: .6816, 16: .7024, 20: .7646,
          24: .8124, 28: .8494, 30: .8648, 32: .8783, 40: .9193}
REF_RO_ET = {3: .25, 4: .3269, 10: .6487, 16: .7921, 24: .8921, 28: .921}


# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------
def traiter(n, K, base='B2', stats_completes=True):
    t0 = time.time()
    E = Enumeration(n, K, base)
    E.construire()
    cube = E.cube
    NT = cube.N
    lignes = {}
    for k in range(2, K + 1):
        t1 = time.time()
        hits = E.classes_de_niveau(k)
        reps = []
        for o, Ts in sorted(hits.items(), key=lambda kv: E.orb.reps[kv[0]][0]):
            rep, stab, taille, _ = E.orb.reps[o]
            acc = Accu()
            for T in Ts:
                Tl, chs = E.circuits(T, rep)
                for ch in chs:
                    if stats_completes:
                        stats_circuit(E, Tl, rep, ch, acc, k)
                    else:
                        acc.s += 1
            assert acc.s > 0
            ess = cube.essentielles(rep)
            sform = None
            if len(ess) == k + 1 and k <= n - 1:
                sform = s_lecture_unique(cube, rep, ess)
            dens = [bin(rep & cube.SPH3[e]).count('1') for e in range(NT)]
            reps.append({'rep': rep, 'taille': taille, 's': acc.s, 'acc': acc, 'ess': len(ess),
                         'sform': sform, 'nT': len(Ts), 'dens': dens, 'poids': bin(rep).count('1')})
        lignes[k] = reps
        nb = 2 * sum(x['taille'] for x in reps)
        log(f'  [{base} n={n}] k={k}: {len(reps)} orbites, |E=_k| = {nb}, '
            f'circuits normalisés énumérés {sum(x["s"] for x in reps)} ({time.time() - t1:.1f} s)')
    log(f'  [{base} n={n}] durée {time.time() - t0:.1f} s')
    return E, lignes


def resumer(n, k, reps, cube, base):
    """Toutes les quantités demandées pour (n, k)."""
    NT = cube.N
    paires = [(x['taille'], (1 << (k - 1)) * x['s']) for x in reps]
    st = stats_r(paires)
    out = {'n': n, 'k': k, 'base': base, 'E': 2 * st['N'], 'orbites': len(reps),
           'r_min': st['min'], 'r_max': st['max'], 'r_moyen': st['moyenne'], 'CV': st['CV'],
           'Lambda': str(st['Lambda']), 'Lambda_f': float(st['Lambda']), 'Var_ln_r': st['Var_ln_r']}
    # divisibilité (tautologique ici : r = 2^(k-1) s ; contrôlée par la force brute)
    # tranche de lecture unique
    tr = [x for x in reps if x['sform'] is not None or (x['ess'] == k + 1 and k <= n - 1)]
    if k <= n - 1:
        ok = all(x['sform'] == x['s'] and x['acc'].ro == x['s'] for x in tr)
        nbt = 2 * sum(x['taille'] for x in tr)
        sum_r = 2 * sum(x['taille'] * (1 << (k - 1)) * x['s'] for x in tr)
        attendu = comb(n, k + 1) * (10 if base == 'B2' else 8) ** k * dfact(k + 1) if base == 'B2' else None
        out['tranche'] = {'fonctions': nbt, 'part_nu': str(Fraction(nbt, out['E'])),
                          'part_nu_f': nbt / out['E'], 'formule_exacte': ok,
                          'somme_r': sum_r, 'somme_r_attendue': attendu}
    # brassage sous le tirage de référence (F ~ nu=_k, Gamma uniforme dans R(F), translatées)
    W = sum(x['taille'] for x in reps)
    def moy_nu(fn_num, fn_den):
        num = sum(Fraction(x['taille'] * fn_num(x['acc']), x['s']) for x in reps)
        den = sum(Fraction(x['taille'] * fn_den(x['acc']), x['s']) for x in reps)
        return num / den if den else None
    def moy_rho(fn_num, fn_den):
        num = sum(x['taille'] * fn_num(x['acc']) for x in reps)
        den = sum(x['taille'] * fn_den(x['acc']) for x in reps)
        return Fraction(num, den) if den else None
    acc0 = reps[0]['acc']
    if acc0.verif_identite or any(x['acc'].avecET for x in reps):
        P = moy_nu(lambda a: a.Pnz, lambda a: LCMD * a.avecET)
        Pzero = moy_nu(lambda a: a.Pnz, lambda a: LCMD * a.s * NT)
        Pout = moy_nu(lambda a: a.Pout, lambda a: LCMD * a.outET)
        Pint = moy_nu(lambda a: a.Pint, lambda a: LCMD * a.avecInt)
        Pref_out = moy_nu(lambda a: a.ref_out_num, lambda a: a.ref_out_den)
        Pref_int = moy_nu(lambda a: a.ref_int_num, lambda a: a.ref_int_den)
        zyz = moy_nu(lambda a: a.zeroYZ, lambda a: a.outET)
        # variante : F uniforme parmi les fonctions ayant un circuit de sortie ET, puis Gamma uniforme parmi ceux-là
        num = sum(Fraction(x['taille'] * x['acc'].Pout, LCMD * x['acc'].outET) for x in reps if x['acc'].outET)
        den = sum(x['taille'] for x in reps if x['acc'].outET)
        Pout_parF = num / den if den else None
        sortieET = moy_nu(lambda a: a.outET, lambda a: a.s * NT)
        sansET = 1 - moy_nu(lambda a: a.avecET, lambda a: a.s * NT)
        rej = moy_nu(lambda a: a.rej, lambda a: LCMD * a.avecET)
        P_rho = moy_rho(lambda a: a.Pnz, lambda a: LCMD * a.avecET)
        Pout_rho = moy_rho(lambda a: a.Pout, lambda a: LCMD * a.outET)
        Pint_rho = moy_rho(lambda a: a.Pint, lambda a: LCMD * a.avecInt)
        rej_rho = moy_rho(lambda a: a.rej, lambda a: LCMD * a.avecET)
        rej_trip = moy_rho(lambda a: a.rej_tot, lambda a: a.trip_tot)
        dims = {}
        for x in reps:
            for d, c in x['acc'].dims.items():
                dims[d] = dims.get(d, Fraction(0)) + Fraction(x['taille'] * c, x['s'] * NT)
        dims = {d: v / W for d, v in sorted(dims.items())}
        dim_classes = {}
        for x in reps:
            for d, c in x['acc'].dims.items():
                dim_classes[d] = dim_classes.get(d, Fraction(0)) + Fraction(2 * x['taille'] * (1 << (k - 1)) * c, NT)
        Edim = sum(d * v for d, v in dims.items())
        out['brassage'] = {
            'P_delta_non_nul_sachant_ET': str(P), 'P_f': float(P),
            'P_delta_non_nul_sans_ET_compte_zero': float(Pzero),
            'P_sortie_sachant_sortie_ET': float(Pout) if Pout is not None else None,
            'P_internes_moyenne_portes_internes': float(Pint) if Pint is not None else None,
            'P_sortie_conditionnel_tirage_ref': float(Pref_out) if Pref_out is not None else None,
            'P_interne_conditionnel_tirage_ref': float(Pref_int) if Pref_int is not None else None,
            'P_sortie_par_fonction': float(Pout_parF) if Pout_parF is not None else None,
            'P_piY_piZ_nuls_sachant_sortie_ET': float(zyz) if zyz is not None else None,
            'P_sortie_ET': float(sortieET), 'P_sans_porte_ET': float(sansET),
            'rejet_tirage_ref': float(rej) if rej is not None else None,
            'sous_rho': {'P': float(P_rho) if P_rho is not None else None,
                         'P_sortie': float(Pout_rho) if Pout_rho is not None else None,
                         'P_internes': float(Pint_rho) if Pint_rho is not None else None,
                         'rejet_chaine_stationnaire': float(rej_rho) if rej_rho is not None else None,
                         'rejet_par_triplet': float(rej_trip) if rej_trip is not None else None},
            'loi_dimD': {d: float(v) for d, v in dims.items()}, 'E_dimD': float(Edim),
            'P_dimD_plein': float(dims.get(cube.dimP, 0)), 'dimD_max': max(dims), 'p_plus_t': cube.dimP,
            'classes_par_dimD': {d: (int(v) if v.denominator == 1 else str(v)) for d, v in sorted(dim_classes.items())},
        }
    # test préalable de la conjecture H : densité sur S3(e), e uniforme
    t = cube.t3
    dens = {}
    if t >= 1:
        Rtot = sum(x['taille'] * x['s'] for x in reps)
        for eps in EPS:
            mnu = Fraction(0)
            mrho = Fraction(0)
            for x in reps:
                m = sum(1 for c in x['dens'] if abs(2 * c - t) >= 2 * eps * t)
                mnu += Fraction(x['taille'] * m, NT)
                mrho += Fraction(x['taille'] * x['s'] * m, NT)
            pn = mnu / W
            pr = mrho / Rtot
            dens[str(eps)] = {'nu': float(pn), 'rho': float(pr), 'ecart': float(pr - pn),
                              'uniforme': float(queue_binomiale(t, eps)), 'nu_exact': str(pn), 'rho_exact': str(pr)}
        # écart moyen
        en = sum(Fraction(x['taille'] * sum(abs(2 * c - t) for c in x['dens']), 2 * t * NT) for x in reps) / W
        er = sum(Fraction(x['taille'] * x['s'] * sum(abs(2 * c - t) for c in x['dens']), 2 * t * NT) for x in reps) / Rtot
        eu = Fraction(sum(comb(t, c) * abs(2 * c - t) for c in range(t + 1)), 2 * t * 2 ** t)
        out['densite_S3'] = {'seuils': dens, 'E_ecart_nu': float(en), 'E_ecart_rho': float(er),
                             'E_ecart_uniforme': float(eu), 't': t}
        # densité globale (ce que mesurait density_small.py de C)
        N = cube.N
        glob = {}
        for eps in (Fraction(1, 4), Fraction(3, 8)):
            mnu = sum(x['taille'] for x in reps if abs(2 * x['poids'] - N) >= 2 * eps * N)
            mrho = sum(x['taille'] * x['s'] for x in reps if abs(2 * x['poids'] - N) >= 2 * eps * N)
            glob[str(eps)] = {'nu': mnu / W, 'rho': mrho / Rtot, 'uniforme': float(queue_binomiale(N, eps))}
        out['densite_globale'] = glob
    return out


def table_ro(Nmax, base):
    d = lois_ro(Nmax, base)
    lignes = []
    for N in range(2, Nmax + 1):
        M, S, lam, var, ecart = stats_loi(d[N])
        if base == 'B2':
            assert S == 5 ** (N - 1) * dfact(N), 'identité sum s'
        lignes.append({'N': N, 'fonctions': 2 * M, 'Lambda': str(lam) if N <= 6 else None,
                       'Lambda_f': float(lam), 'Var_ln_s': var, 'log_sbar_moins_E_log_s': ecart})
    return lignes


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'complet'
    rapide = mode == 'rapide'
    if mode == 'n5k6':
        return main_n5k6()
    os.makedirs(SORTIES, exist_ok=True)
    T0 = time.time()
    resultat = {'cas': [], 'force_brute': [], 'ro': {}, 'k1': []}
    log('# CYC-0086 · expérience du rédacteur')
    log(f'Python {sys.version.split()[0]} ; début {time.strftime("%Y-%m-%d %H:%M:%S")}')

    # 1. Force brute et k = 1
    log('## Force brute')
    for (n, kmax) in ((3, 3), (4, 3)) if not rapide else ((3, 3),):
        t1 = time.time()
        cube_b, cl = force_brute(n, kmax)
        log(f'  n={n} : force brute k <= {kmax} en {time.time() - t1:.1f} s ; '
            + ', '.join(f'k={k}: {len(v)} fonctions' for k, v in cl.items()))
        resultat['force_brute'].append({'n': n, 'classes': {k: {str(f): r for f, r in v.items()} for k, v in cl.items()}})
        paires = [(1, r) for f, r in cl[1].items()]
        st = stats_r(paires)
        st['Lambda'] = str(st['Lambda'])
        st['n'] = n
        st['r_non_xi'] = sorted(set(r for f, r in cl[1].items()))
        resultat['k1'].append(st)
        log(f'  n={n}, k=1 : |E=_1| = {st["N"]}, r de {st["min"]} à {st["max"]}, moyenne {st["moyenne"]:.3f}, '
            f'CV {st["CV"]:.3f}, Lambda {float(Fraction(st["Lambda"])):.4f}, Var ln r {st["Var_ln_r"]:.3f}')
    if not rapide:
        cube5 = Cube(5)
        t1 = time.time()
        _, cl5 = force_brute(5, 1)
        paires = [(1, r) for f, r in cl5[1].items()]
        st = stats_r(paires)
        log(f'  n=5, k=1 : |E=_1| = {st["N"]}, r de {st["min"]} à {st["max"]}, moyenne {st["moyenne"]:.3f}, '
            f'CV {st["CV"]:.3f}, Lambda {float(st["Lambda"]):.4f}, Var ln r {st["Var_ln_r"]:.3f} ({time.time() - t1:.1f} s)')
        st['Lambda'] = str(st['Lambda'])
        st['n'] = 5
        resultat['k1'].append(st)

    # 2. Énumération exacte
    plan = [(3, 4, 'B2'), (4, 7, 'B2'), (5, 5, 'B2')] if not rapide else [(3, 4, 'B2'), (4, 5, 'B2')]
    enums = {}
    for (n, K, base) in plan:
        log(f'## Énumération exacte, base {base}, n = {n}, k <= {K}')
        E, lignes = traiter(n, K, base)
        enums[(n, base)] = (E, lignes)
        for k, reps in lignes.items():
            out = resumer(n, k, reps, E.cube, base)
            resultat['cas'].append(out)

    # 3. Contrôle croisé force brute / énumération
    log('## Contrôle croisé : r(F) par force brute contre 2^(k-1) s(F)')
    for fb in resultat['force_brute']:
        n = fb['n']
        E, lignes = enums[(n, 'B2')]
        smap = {}
        for k, reps in lignes.items():
            for x in reps:
                smap[(k, x['rep'])] = x['s']
        acc, des = 0, 0
        for k, v in fb['classes'].items():
            if k < 2:
                continue
            for fs, r in v.items():
                f = int(fs)
                o, h = E.orb.get(E.cube.norm(f))
                rep = E.orb.reps[o][0]
                s = smap.get((k, rep))
                if s is not None and r == (1 << (k - 1)) * s:
                    acc += 1
                else:
                    des += 1
        log(f'  n={n} : {acc} accords, {des} désaccords (k = 2 et 3, toutes les fonctions)')
        fb['accords'] = acc
        fb['desaccords'] = des

    # 4. Séries génératrices de la tranche
    log('## Lambda_RO(N) par séries génératrices')
    for base, Nmax in (('B2', 40 if not rapide else 12), ('ET', 40 if not rapide else 12)):
        t1 = time.time()
        resultat['ro'][base] = table_ro(Nmax, base)
        log(f'  base {base} : N <= {Nmax} en {time.time() - t1:.1f} s')

    duree = time.time() - T0
    resultat['duree_s'] = duree
    log(f'## Durée totale {duree:.1f} s')
    ecrire(resultat, rapide)


def main_n5k6():
    """Complément facultatif : n = 5, k = 6 (énumération exacte et statistiques)."""
    os.makedirs(SORTIES, exist_ok=True)
    T0 = time.time()
    log('# CYC-0086 · expérience du rédacteur · complément n = 5, k = 6')
    E, lignes = traiter(5, 6, 'B2')
    res = {'cas': [resumer(5, 6, lignes[6], E.cube, 'B2')], 'force_brute': [], 'ro': {}, 'k1': []}
    res['duree_s'] = time.time() - T0
    log(f'## Durée totale {res["duree_s"]:.1f} s')
    with open(os.path.join(SORTIES, 'resultats_n5k6.json'), 'w') as fh:
        json.dump(res, fh, indent=1, default=str)
    global JOURNAL
    j = JOURNAL
    ecrire(res, False, suff='_n5k6')
    JOURNAL = j


def f3(x):
    return '—' if x is None else f'{x:.3f}'


def f4(x):
    return '—' if x is None else f'{x:.4f}'


def ecrire(res, rapide, suff=None):
    if suff is None:
        suff = '_rapide' if rapide else ''
    with open(os.path.join(SORTIES, f'resultats{suff}.json'), 'w') as fh:
        json.dump(res, fh, indent=1, default=str)
    L = []
    L.append('# CYC-0086 · tables du rédacteur (calcul exact)\n')
    L.append('## Loi de r sous ν⁼ₖ (base B₂)\n')
    L.append('| n | k | \\|E⁼ₖ\\| | orbites | r min | r max | r moyen | CV | Λ (exact) | Λ | Var ln r | accord B | accord A |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for c in res['cas']:
        key = (c['n'], c['k'])
        accB = accA = '—'
        if key in REF_B:
            b = REF_B[key]
            okB = (b[0] == c['E'] and b[1] == c['r_min'] and b[2] == c['r_max'] and abs(b[3] - c['r_moyen']) < 0.006
                   and abs(b[4] - c['CV']) < 0.0006 and Fraction(c['Lambda']) == b[5] and abs(b[6] - c['Var_ln_r']) < 0.0006)
            accB = 'oui' if okB else 'NON'
        if key in REF_A:
            a = REF_A[key]
            okA = (a[0] == c['E'] and a[1] == c['r_min'] and a[2] == c['r_max'] and abs(a[3] - c['r_moyen']) < 0.006
                   and abs(a[4] - c['CV']) < 0.0006 and abs(a[5] - c['Lambda_f']) < 0.0006 and abs(a[6] - c['Var_ln_r']) < 0.0006)
            accA = 'oui' if okA else 'NON'
        lam = c['Lambda'] if len(c['Lambda']) < 28 else '—'
        L.append(f"| {c['n']} | {c['k']} | {c['E']} | {c['orbites']} | {c['r_min']} | {c['r_max']} | {c['r_moyen']:.2f} | "
                 f"{c['CV']:.3f} | {lam} | {c['Lambda_f']:.4f} | {c['Var_ln_r']:.3f} | {accB} | {accA} |")
    L.append('\nk = 1 (force brute, 16 types et constantes) :\n')
    for st in res['k1']:
        L.append(f"- n = {st['n']} : |E⁼₁| = {st['N']}, r de {st['min']} à {st['max']}, moyenne {st['moyenne']:.3f}, "
                 f"CV {st['CV']:.3f}, Λ = {float(Fraction(st['Lambda'])):.4f}, Var ln r = {st['Var_ln_r']:.3f}")
    L.append('\n## Tranche de lecture unique (k ≤ n − 1, k + 1 variables essentielles)\n')
    L.append('| n | k | fonctions de la tranche | part sous ν⁼ₖ | formule r = 2^(k−1)∏(2b−3)!! exacte | Σ r | binom(n,k+1)·10^k·(2k−1)!! |')
    L.append('|---|---|---|---|---|---|---|')
    for c in res['cas']:
        if 'tranche' in c:
            t = c['tranche']
            L.append(f"| {c['n']} | {c['k']} | {t['fonctions']} | {t['part_nu_f']:.4f} | {'oui' if t['formule_exacte'] else 'NON'} | "
                     f"{t['somme_r']} | {t['somme_r_attendue']} |")
    L.append('\n## Brassage sous le tirage de référence (F ~ ν⁼ₖ, Γ uniforme dans R(F), v uniforme parmi les portes ET, θ ≠ 0)\n')
    L.append('Colonnes : P = P(δ ≠ 0) sachant que Γ a une porte ET ; P₀ = même chose en comptant δ = 0 quand Γ n’a pas de porte ET ; '
             'Ps = P(δ ≠ 0 | v = sortie) parmi les Γ de sortie ET ; Pi = moyenne sur les portes ET internes ; '
             'Ps|réf et Pi|réf = probabilités conditionnelles dans le tirage de référence lui-même.\n')
    L.append('| n | k | P | P₀ | Ps | Pi | Ps\\|réf | Pi\\|réf | P(πY=πZ=0 \\| sortie ET) | P(sortie ET) | E dim D | P(dim D = p+t) | dim D max | p+t | rejet (réf.) | rejet (chaîne, ρ) | accord B | accord C |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for c in res['cas']:
        if 'brassage' not in c:
            continue
        b = c['brassage']
        key = (c['n'], c['k'])
        accB = accC = '—'
        if key in REF_B:
            r = REF_B[key]
            okB = (abs(r[7] - b['P_f']) < 0.0006 and abs(r[8] - b['P_sortie_sachant_sortie_ET']) < 0.0006
                   and abs(r[9] - b['P_internes_moyenne_portes_internes']) < 0.0006
                   and abs(r[10] - b['P_piY_piZ_nuls_sachant_sortie_ET']) < 0.0006
                   and abs(r[11] - b['E_dimD']) < 0.006 and r[12] == b['dimD_max'] and abs(r[13] - b['rejet_tirage_ref']) < 0.0006)
            accB = 'oui' if okB else 'NON'
        if key in REF_C_BRASSAGE:
            r = REF_C_BRASSAGE[key]
            okC = abs(r[0] - b['P_f']) < 0.0006 and abs(r[2] - b['P_internes_moyenne_portes_internes']) < 0.0006
            okCs = abs(r[1] - b['P_sortie_sachant_sortie_ET']) < 0.0006 or abs(r[1] - b['P_sortie_par_fonction']) < 0.0006
            accC = ('oui' if okC else 'NON') + (' (sortie : oui)' if okCs else ' (sortie : NON)')
        L.append(f"| {c['n']} | {c['k']} | {b['P_f']:.4f} | {b['P_delta_non_nul_sans_ET_compte_zero']:.4f} | "
                 f"{f4(b['P_sortie_sachant_sortie_ET'])} | {f4(b['P_internes_moyenne_portes_internes'])} | "
                 f"{f4(b['P_sortie_conditionnel_tirage_ref'])} | {f4(b['P_interne_conditionnel_tirage_ref'])} | "
                 f"{f4(b['P_piY_piZ_nuls_sachant_sortie_ET'])} | {b['P_sortie_ET']:.4f} | {b['E_dimD']:.3f} | "
                 f"{b['P_dimD_plein']:.4f} | {b['dimD_max']} | {b['p_plus_t']} | {f4(b['rejet_tirage_ref'])} | "
                 f"{f4(b['sous_rho']['rejet_chaine_stationnaire'])} | {accB} | {accC} |")
    L.append('\nSous ρₖ (Γ uniforme parmi tous les circuits minimaux de niveau k) :\n')
    L.append('| n | k | P | Ps | Pi | rejet par triplet | acceptation (A) | Ps par fonction (sous ν⁼) | Ps de C |')
    L.append('|---|---|---|---|---|---|---|---|---|')
    for c in res['cas']:
        if 'brassage' not in c:
            continue
        r = c['brassage']['sous_rho']
        key = (c['n'], c['k'])
        A = REF_A_ACCEPT.get(key)
        L.append(f"| {c['n']} | {c['k']} | {f4(r['P'])} | {f4(r['P_sortie'])} | {f4(r['P_internes'])} | {f4(r['rejet_par_triplet'])} | "
                 f"{'—' if A is None else f'{A:.3f} (rejet {1 - A:.3f})'} | {f4(c['brassage']['P_sortie_par_fonction'])} | "
                 f"{'—' if key not in REF_C_BRASSAGE else REF_C_BRASSAGE[key][1]} |")
    L.append('\nLoi de dim D(Γ) (tirage de référence, translatées comprises) :\n')
    for c in res['cas']:
        if 'brassage' not in c:
            continue
        b = c['brassage']
        L.append(f"- n = {c['n']}, k = {c['k']} (p + t = {b['p_plus_t']}) : "
                 + ' ; '.join(f'{d} : {v:.4f}' for d, v in b['loi_dimD'].items()))
        if (c['n'], c['k']) == (4, 4):
            L.append(f"  - nombre de classes (non normalisées, toutes fonctions) par dimension : {b['classes_par_dimD']} ; "
                     f"table de A : {REF_A_DIM_N4K4}")
    L.append('\n## Test préalable de la conjecture H : densité sur S₃(e), e uniforme\n')
    L.append('P(|dens_{S₃(e)}(F) − ½| ≥ ε) sous ν⁼ₖ et sous ρₖ, écart ρ − ν, et la même probabilité pour une fonction uniforme '
             '(binomiale de paramètre t = binom(n,3)). À n = 3, S₃ a un seul point : le test est trivial.\n')
    L.append('| n | k | ε | ν⁼ₖ | ρₖ | ρ − ν | uniforme |')
    L.append('|---|---|---|---|---|---|---|')
    for c in res['cas']:
        if 'densite_S3' not in c or c['n'] < 4:
            continue
        for eps, v in c['densite_S3']['seuils'].items():
            if c['n'] == 4 and Fraction(eps) not in (Fraction(1, 4), Fraction(1, 2)):
                continue
            L.append(f"| {c['n']} | {c['k']} | {eps} | {v['nu']:.4f} | {v['rho']:.4f} | {v['ecart']:+.4f} | {v['uniforme']:.4f} |")
    L.append('\nÉcart moyen E|dens − ½| :\n')
    L.append('| n | k | ν⁼ₖ | ρₖ | uniforme |')
    L.append('|---|---|---|---|---|')
    for c in res['cas']:
        if 'densite_S3' in c and c['n'] >= 4:
            d = c['densite_S3']
            L.append(f"| {c['n']} | {c['k']} | {d['E_ecart_nu']:.4f} | {d['E_ecart_rho']:.4f} | {d['E_ecart_uniforme']:.4f} |")
    L.append('\nDensité globale sur tout le cube (ce que mesurait `density_small.py` de C, seuil 1/4) :\n')
    L.append('| n | k | ν⁼ₖ | ρₖ | uniforme | C (ν, ρ) |')
    L.append('|---|---|---|---|---|---|')
    for c in res['cas']:
        if 'densite_globale' in c and c['n'] >= 4:
            g = c['densite_globale']['1/4']
            key = (c['n'], c['k'])
            ref = REF_C_DENSITE_GLOBALE.get(key)
            refnu = REF_C_DENSITE_NU.get(key)
            txt = '—'
            if ref:
                txt = f'{ref[0]:.3f}, {ref[1]:.3f}'
            elif refnu is not None:
                txt = f'{refnu:.3f}, —'
            L.append(f"| {c['n']} | {c['k']} | {g['nu']:.4f} | {g['rho']:.4f} | {g['uniforme']:.4f} | {txt} |")
    L.append('\n## Λ_RO(N) par séries génératrices (fonctions de lecture unique à N variables)\n')
    for base in res['ro']:
        L.append(f'\nBase {base} :\n')
        L.append('| N | fonctions | Λ_RO | Var ln s | ln s̄ − E ln s | valeur des explorateurs |')
        L.append('|---|---|---|---|---|---|')
        ref = REF_RO if base == 'B2' else REF_RO_ET
        for l in res['ro'][base]:
            r = ref.get(l['N'])
            # accord à la précision publiée par l'explorateur (3 ou 4 décimales)
            dec = 0 if r is None else len(repr(r).split('.')[1])
            txt = '—' if r is None else (f'{r:.{dec}f} ' + ('(accord)' if round(l['Lambda_f'], dec) == r else '(DÉSACCORD)'))
            lam = l['Lambda'] if l['Lambda'] else f"{l['Lambda_f']:.4f}"
            L.append(f"| {l['N']} | {l['fonctions']} | {lam} ({l['Lambda_f']:.4f}) | {l['Var_ln_s']:.4f} | "
                     f"{l['log_sbar_moins_E_log_s']:.4f} | {txt} |")
    L.append('\n## Contrôles\n')
    for fb in res['force_brute']:
        L.append(f"- force brute n = {fb['n']} : {fb.get('accords')} fonctions en accord avec r = 2^(k−1)·s, "
                 f"{fb.get('desaccords')} désaccords (k = 2, 3)")
    L.append(f"\nDurée mesurée : {res['duree_s']:.1f} s.\n")
    with open(os.path.join(SORTIES, f'tables{suff}.md'), 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    with open(os.path.join(SORTIES, f'journal{suff}.txt'), 'w') as fh:
        fh.write('\n'.join(JOURNAL) + '\n')


if __name__ == '__main__':
    main()
