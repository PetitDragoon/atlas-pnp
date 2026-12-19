#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sondage du cadrage du 11 décembre 2026 (route « Accélérer 3-SAT »).

Question. Le plancher du cycle 95 vient d'un argument de Bézout : si un polynôme G
en les entrées d'une matrice vérifie G(E) != 0 et s'annule à l'ordre >= m_t le long
de la variété V_t (les matrices admises au point t), alors la somme des m_t est
<= R * deg G. Le cycle 95 n'a employé que G = déterminant d'une famille, et ses
produits. Un autre G peut-il donner une somme d'ordres plus grande, à degré égal ?

Miniature. Matrice k x k d'indéterminées, ligne i « propre » à la colonne i, E = I.
Un point t = (partage des colonnes en groupes, groupe alpha(i) de chaque ligne,
dimension d_h de chaque groupe). V_t : pour chaque groupe h, le bloc
(lignes i avec alpha(i) != h) x (colonnes de h) est de rang <= d_h.
Pour un multidegré a (ligne i et colonne i de degré a_i), on compare :
  - meilleur_familles : max, sur les produits de mineurs principaux det X[F, F]
    de multidegré a, de la somme sur les points des ordres d'annulation ;
  - meilleur_tout : max de la somme m_1 + ... + m_N telle qu'il existe G de
    multidegré a, de coefficient non nul sur le monôme diagonal (G(E) != 0),
    d'ordre >= m_i le long de V_{t_i} pour tout i.

Méthode. Ordre le long de V_t : G(x + eps*y) = O(eps^m) pour x dans V_t et y
quelconque (Zariski-Nagata, caractéristique 0). On tire x dans V_t et y au hasard
modulo p = 2^31 - 1 ; chaque tirage et chaque puissance de eps donnent une forme
linéaire sur les coefficients de G. Algèbre linéaire modulo p.

Portée. Calcul modulo p sur des points tirés au hasard : c'est une indication,
pas une preuve. Une réponse « aucun G ne fait mieux » repose sur des conditions
nécessaires (elle est fiable à l'aléa du modulo près) ; une réponse « un G fait
mieux » doit être redémontrée sur Q. Aucune donnée extérieure, aucun code tiers.
"""
import itertools
import random
import sys
import time

P = 2147483647


# ---------- algèbre linéaire modulo P ----------

def insere(base, v):
    """base : liste de (pivot, ligne), pivots croissants, ligne nulle avant son pivot."""
    for c, row in base:
        f = v[c]
        if f:
            v = [(x - f * y) % P for x, y in zip(v, row)]
    for c, x in enumerate(v):
        if x:
            inv = pow(x, P - 2, P)
            v = [(z * inv) % P for z in v]
            i = 0
            while i < len(base) and base[i][0] < c:
                i += 1
            base.insert(i, (c, v))
            return True
    return False


def noyau(base, n):
    rows = [list(r) for _, r in base]
    piv = [c for c, _ in base]
    for idx in range(len(rows) - 1, -1, -1):
        c = piv[idx]
        r = rows[idx]
        for j in range(idx):
            f = rows[j][c]
            if f:
                rows[j] = [(x - f * y) % P for x, y in zip(rows[j], r)]
    pivset = set(piv)
    ker = []
    for f in range(n):
        if f in pivset:
            continue
        v = [0] * n
        v[f] = 1
        for c, r in zip(piv, rows):
            v[c] = (-r[f]) % P
        ker.append(v)
    return ker


def restreint(K, base):
    """Sous-espace de vect(K) annulé par les lignes de base."""
    if not K or not base:
        return K
    D = len(K)
    b2 = []
    for _, r in base:
        insere(b2, [sum(x * y for x, y in zip(r, kv)) % P for kv in K])
    out = []
    for coef in noyau(b2, D):
        v = [0] * len(K[0])
        for c, kv in zip(coef, K):
            if c:
                v = [(x + c * y) % P for x, y in zip(v, kv)]
        out.append(v)
    return out


# ---------- monômes d'un multidegré ----------

def monomes(a):
    k = len(a)
    res = []

    def ligne(i, colrem, acc):
        if i == k:
            if not any(colrem):
                res.append(tuple(acc))
            return

        def comp(j, rem, row):
            if j == k:
                if rem == 0:
                    ligne(i + 1, [colrem[c] - row[c] for c in range(k)], acc + row)
                return
            for v in range(min(rem, colrem[j]) + 1):
                comp(j + 1, rem - v, row + [v])

        comp(0, a[i], [])

    ligne(0, list(a), [])
    return res


# ---------- points, tirages ----------

def tire_point(k, rng, groupes_max=3):
    while True:
        g = rng.randint(2, min(groupes_max, k))
        lab = [rng.randrange(g) for _ in range(k)]
        groupes = tuple(tuple(j for j in range(k) if lab[j] == h) for h in range(g))
        if all(groupes) and max(len(S) for S in groupes) >= 2:
            break
    alpha = tuple(rng.randrange(g) for _ in range(k))
    d = tuple(rng.randint(0, max(0, len(S) - 1)) for S in groupes)
    return (groupes, alpha, d)


def tire_xy(pt, k, rng):
    groupes, alpha, d = pt
    x = [[rng.randrange(1, P) for _ in range(k)] for _ in range(k)]
    for h, S in enumerate(groupes):
        C = [i for i in range(k) if alpha[i] != h]
        dh = d[h]
        if dh < min(len(C), len(S)):
            U = [[rng.randrange(1, P) for _ in range(dh)] for _ in C]
            W = [[rng.randrange(1, P) for _ in S] for _ in range(dh)]
            for ii, i in enumerate(C):
                for jj, j in enumerate(S):
                    x[i][j] = sum(U[ii][l] * W[l][jj] for l in range(dh)) % P
    y = [[rng.randrange(1, P) for _ in range(k)] for _ in range(k)]
    return x, y


def chute(F, pt):
    groupes, alpha, d = pt
    tot = 0
    for h, S in enumerate(groupes):
        m = sum(1 for j in F if j in S)
        b = sum(1 for i in F if alpha[i] == h)
        tot += max(0, m - d[h] - b)
    return tot


def ordre_mineur(F, pt, k, rng):
    """Ordre de det (X+eps Y)[F,F] en eps, en un point tiré de V_t (deux tirages)."""
    best = None
    F = list(F)
    n = len(F)
    for _ in range(2):
        x, y = tire_xy(pt, k, rng)
        tot = [0] * (n + 1)
        for perm in itertools.permutations(range(n)):
            sg = 1
            for i in range(n):
                for j in range(i + 1, n):
                    if perm[i] > perm[j]:
                        sg = -sg
            pol = [1]
            for i in range(n):
                a0, a1 = x[F[i]][F[perm[i]]], y[F[i]][F[perm[i]]]
                new = [0] * (len(pol) + 1)
                for e, c in enumerate(pol):
                    new[e] = (new[e] + c * a0) % P
                    new[e + 1] = (new[e + 1] + c * a1) % P
                pol = new
            for e, c in enumerate(pol):
                tot[e] = (tot[e] + sg * c) % P
        o = next(e for e, c in enumerate(tot) if c)
        best = o if best is None else min(best, o)
    return best


# ---------- conditions d'ordre pour un point ----------

class Conditions:
    """Bases échelonnées cumulées : ordre >= m <=> annulé par les niveaux 0..m-1."""

    def __init__(self, pt, k, mons, rng, marge=10):
        self.pt, self.k, self.mons, self.rng = pt, k, mons, rng
        self.n = len(mons)
        self.deg = sum(mons[0])
        self.tirages = []
        self.bases = [[]]
        self.noyaux = {}
        self.marge = marge

    def _polys(self, idx):
        while len(self.tirages) <= idx:
            x, y = tire_xy(self.pt, self.k, self.rng)
            xf = [v for row in x for v in row]
            yf = [v for row in y for v in row]
            L = self.deg
            rows = [[0] * self.n for _ in range(L)]
            for mi, mon in enumerate(self.mons):
                pol = [1] + [0] * (L - 1)
                for c, e in enumerate(mon):
                    for _ in range(e):
                        a0, a1 = xf[c], yf[c]
                        prev = 0
                        for j in range(L):
                            cur = pol[j]
                            pol[j] = (cur * a0 + prev * a1) % P
                            prev = cur
                for j in range(L):
                    rows[j][mi] = pol[j]
            self.tirages.append(rows)
        return self.tirages[idx]

    def base(self, m):
        while len(self.bases) <= m:
            niveau = len(self.bases) - 1
            b = list(self.bases[-1])
            echecs = 0
            idx = 0
            while echecs < self.marge and idx < self.n + self.marge:
                if insere(b, list(self._polys(idx)[niveau])):
                    echecs = 0
                else:
                    echecs += 1
                idx += 1
            self.bases.append(b)
        return self.bases[m]

    def noyau(self, m):
        if m not in self.noyaux:
            self.noyaux[m] = noyau(self.base(m), self.n)
        return self.noyaux[m]


def etude(points, a, rng, verbeux=False):
    k = len(a)
    mons = monomes(a)
    diag = tuple(a[i] if i == j else 0 for i in range(k) for j in range(k))
    idiag = mons.index(diag)
    conds = [Conditions(pt, k, mons, rng) for pt in points]
    deg = sum(a)

    # familles : ordres des mineurs principaux, puis meilleur produit (programmation dynamique)
    supp = [i for i in range(k) if a[i] > 0]
    ordres = {}
    egal_chute = True
    for r in range(1, len(supp) + 1):
        for F in itertools.combinations(supp, r):
            ordres[F] = tuple(ordre_mineur(F, pt, k, rng) for pt in points)
            for o, pt in zip(ordres[F], points):
                assert o >= chute(F, pt), (F, pt, o)
                if o != chute(F, pt):
                    egal_chute = False
    memo = {}

    def dp(b):
        if not any(b):
            return (0, tuple(0 for _ in points), ())
        if b in memo:
            return memo[b]
        best = None
        for F, o in ordres.items():
            if all(b[i] > 0 for i in F):
                nb = tuple(b[i] - (1 if i in F else 0) for i in range(k))
                v, vec, dec = dp(nb)
                cand = (v + sum(o), tuple(p + q for p, q in zip(vec, o)), dec + (F,))
                if best is None or cand[0] > best[0]:
                    best = cand
        memo[b] = best
        return best

    mf, vecf, decf = dp(tuple(a))

    def faisable(vec):
        ordre_pts = sorted((i for i in range(len(points)) if vec[i] > 0),
                           key=lambda i: len(conds[i].noyau(vec[i])))
        if not ordre_pts:
            return True
        K = conds[ordre_pts[0]].noyau(vec[ordre_pts[0]])
        for i in ordre_pts[1:]:
            if not K:
                return False
            K = restreint(K, conds[i].base(vec[i]))
        return any(v[idiag] for v in K)

    assert faisable(vecf), ("le produit de mineurs n'est pas retrouvé", points, a, vecf)
    maxs = []
    for i in range(len(points)):
        m = 0
        while m < deg and faisable(tuple((m + 1) if j == i else 0 for j in range(len(points)))):
            m += 1
        maxs.append(m)
    mt, vect = mf, vecf
    trouve = False
    for T in range(sum(maxs), mf, -1):
        for vec in itertools.product(*[range(mx + 1) for mx in maxs]):
            if sum(vec) == T and faisable(vec):
                mt, vect, trouve = T, vec, True
                break
        if trouve:
            break
    return dict(a=a, monomes=len(mons), familles=mf, vec_familles=vecf, decomposition=decf,
                tout=mt, vec_tout=vect, maxs=tuple(maxs), egal_chute=egal_chute)


def decrit(pt):
    groupes, alpha, d = pt
    return "groupes %s, alpha %s, d %s" % (
        "|".join("".join(str(j + 1) for j in S) for S in groupes),
        "".join(str(h + 1) for h in alpha), "".join(str(x) for x in d))


def serie(titre, k, multidegres, n_configs, rng, n_points=(2, 3), budget=None, fixes=None):
    print("\n== %s ==" % titre)
    t0 = time.time()
    faits = 0
    mieux = []
    ecarts_chute = 0
    marge = 0
    configs = list(fixes or [])
    while len(configs) < n_configs:
        configs.append(tuple(tire_point(k, rng) for _ in range(rng.choice(n_points))))
    for points in configs:
        if budget and time.time() - t0 > budget:
            break
        for a in multidegres:
            r = etude(points, a, rng)
            faits += 1
            if not r["egal_chute"]:
                ecarts_chute += 1
            if sum(r["maxs"]) > r["familles"]:
                marge += 1
            if r["tout"] > r["familles"]:
                mieux.append((points, r))
    print("études faites : %d (configurations x multidegrés) en %.0f s" % (faits, time.time() - t0))
    print("études où un mineur s'annule plus que sa chute garantie : %d" % ecarts_chute)
    print("études où la somme des maxima par point dépasse le meilleur produit de familles "
          "(le test n'y est pas vide) : %d" % marge)
    print("études où un G bat tous les produits de mineurs de familles : %d" % len(mieux))
    for points, r in mieux[:6]:
        print("  multidegré %s (%d monômes) : familles %d %s par %s ; tout %d %s ; maxima par point %s"
              % (r["a"], r["monomes"], r["familles"], r["vec_familles"],
                 "·".join("".join(str(i + 1) for i in F) for F in r["decomposition"]),
                 r["tout"], r["vec_tout"], r["maxs"]))
        for pt in points:
            print("     " + decrit(pt))
    return faits, mieux


def main():
    rng = random.Random(20261211)
    print("Sondage : Bézout au-delà des mineurs — modulo p = %d, graine 20261211" % P)

    # contrôle de la machinerie : un seul groupe, toutes les lignes contraintes, rang <= d
    for k, d in ((3, 1), (4, 1), (4, 2)):
        pt = ((tuple(range(k)), ()), tuple(1 for _ in range(k)), (d, 0))
        r = etude((pt,), tuple(1 for _ in range(k)), rng)
        assert r["familles"] == k - d == r["tout"], r
    print("contrôle : un groupe, rang <= d, multilinéaire : ordre maximal k - d, atteint par le déterminant "
          "(k, d) = (3,1), (4,1), (4,2) — conforme à De Concini, Eisenbud et Procesi")

    tot = 0
    tous = []
    f, m = serie("A · k = 4, multilinéaire, 2 ou 3 points tirés", 4, [(1, 1, 1, 1)], 1500, rng)
    tot += f; tous += m
    f, m = serie("B · k = 5, multilinéaire, 2 à 4 points tirés", 5, [(1, 1, 1, 1, 1)], 200, rng,
                 n_points=(2, 3, 4))
    tot += f; tous += m
    md = [a for a in itertools.product((1, 2), repeat=4) if 2 in a and sum(a) <= 6]
    f, m = serie("C · k = 4, multidegrés avec répétition (somme <= 6), 2 ou 3 points tirés", 4, md, 40, rng,
                 budget=420)
    tot += f; tous += m
    f, m = serie("D · k = 4, multidegré (2,2,2,2), 2 points tirés", 4, [(2, 2, 2, 2)], 6, rng,
                 n_points=(2,), budget=420)
    tot += f; tous += m
    f, m = serie("E · k = 6, multilinéaire, 2 ou 3 points tirés", 6, [(1,) * 6], 12, rng, budget=400)
    tot += f; tous += m
    print("\nTOTAL : %d études ; %d où un G bat les produits de mineurs de familles." % (tot, len(tous)))


if __name__ == "__main__":
    main()
