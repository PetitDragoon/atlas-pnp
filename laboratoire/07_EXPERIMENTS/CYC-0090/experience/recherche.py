# -*- coding: utf-8 -*-
"""CYC-0090, expérience indépendante : recherche exhaustive exacte des écritures
f = c_1 g_1 + ... + c_r g_r (g_j termes élémentaires, c_j complexes), r = 1..4.

Méthode (toutes décisions en arithmétique exacte sur Z[i] / Q(i)) :

r = 1 : f est proportionnelle à g ssi formes canoniques projectives égales.

r = 2 : soit p avec f_p != 0 et Q(g) = f_p g - g_p f (entiers de Gauss, noyau = span(f)).
        f = a g1 + b g2 (a, b != 0, g1, g2 non proportionnels, f non proportionnelle à un
        terme) ssi Q(g1) et Q(g2) sont non nuls et proportionnels : on regroupe tous les
        termes par la forme canonique exacte de Q(g). Complet, aucun filtre.

r = 3 : hypothèse établie avant (par r <= 2) : f n'a aucune écriture à <= 2 termes.
        Alors toute écriture à 3 termes a ses 3 termes libres et ses 3 coefficients non nuls.
        Pour chaque terme g1 (indice a), Q_a(g) = det[[f_p f_q f_x],[g1_p g1_q g1_x],[g_p g_q g_x]]
        (x = 0..2^n-1), où (p, q) donne un mineur D = f_p g1_q - f_q g1_p non nul ; le noyau de
        Q_a est exactement span(f, g1). Si f = a1 g1 + a2 g2 + a3 g3 avec g1 d'indice minimal,
        alors a2 Q_a(g2) + a3 Q_a(g3) = 0 et Q_a(g2), Q_a(g3) sont non nuls (sinon écriture à
        2 termes), donc proportionnels. Clé de regroupement : le point projectif exact
        (lambda(Q_a g) : mu(Q_a g)) pour deux formes linéaires entières lambda, mu fixées ;
        deux vecteurs proportionnels ont la même clé. Si les deux valeurs sont nulles
        ('joker'), on calcule Q_a(g) entier : s'il est nul, g ne peut entrer dans aucune
        écriture avec g1 ; sinon on refait le regroupement de cet a avec les formes
        canoniques complètes (exactes). Toute paire de même clé est tranchée exactement
        par élimination de Gauss sur Q(i) (fonction representer).

r = 4 : hypothèse établie avant : aucune écriture à <= 3 termes. Même schéma avec la paire
        (g1, g2) des deux plus petits indices et Q_{a,b}(g) = déterminant 4x4 sur les colonnes
        (p, q, r, x), de noyau span(f, g1, g2).
"""
import argparse
import os
import random
import sys
import time
from math import gcd
from multiprocessing import Pool

from termes import (UNITE, canon_projectif, cible, gmul, gsub, gadd, lire_termes, representer,
                    texte_q, vecteur, verifier_somme)

# ---------------------------------------------------------------- état des processus
E = None      # termes : tuples d'exposants (-1 hors support)
V = None      # termes : vecteurs d'entiers de Gauss
F = None      # cible
LAMV = None   # forme lambda (entiers)
MUV = None
LAM = None    # lambda(g) pour chaque terme
MU = None
NT = 0
N = 0


def init(n, f, graine, garder=None):
    """garder : sous-liste d'indices de termes (contre-épreuves seulement ; None = tous)."""
    global E, V, F, LAMV, MUV, LAM, MU, NT, N
    E = lire_termes(n)
    if garder is not None:
        E = [E[i] for i in garder]
    V = [vecteur(t) for t in E]
    F = [tuple(z) for z in f]
    N = len(F)
    NT = len(E)
    rnd = random.Random(graine)
    LAMV = [rnd.randint(-(1 << 30), 1 << 30) for _ in range(N)]
    MUV = [rnd.randint(-(1 << 30), 1 << 30) for _ in range(N)]
    LAM = []
    MU = []
    for v in V:
        LAM.append((sum(l * z[0] for l, z in zip(LAMV, v)), sum(l * z[1] for l, z in zip(LAMV, v))))
        MU.append((sum(l * z[0] for l, z in zip(MUV, v)), sum(l * z[1] for l, z in zip(MUV, v))))


def _rots(z):
    """[z*i^0, z*i^1, z*i^2, z*i^3, 0] : l'indice -1 (hors support) tombe sur 0."""
    a, b = z
    return [(a, b), (-b, a), (-a, -b), (b, -a), (0, 0)]


def _cle(L, M):
    if M[0] == 0 and M[1] == 0:
        if L[0] == 0 and L[1] == 0:
            return None
        return "inf"
    nr = L[0] * M[0] + L[1] * M[1]
    ni = L[1] * M[0] - L[0] * M[1]
    d = M[0] * M[0] + M[1] * M[1]
    g = gcd(nr, ni, d)
    return (nr // g, ni // g, d // g)

# ---------------------------------------------------------------- r = 1 et r = 2 (complets, exacts)

def recherche_1_2(f):
    """Renvoie (ecritures_1, ecritures_2, effectifs). Exact, sans filtre."""
    cf = canon_projectif(f)
    un = [i for i in range(NT) if canon_projectif(V[i]) == cf]
    p = next(x for x in range(N) if f[x] != (0, 0))
    groupes = {}
    for i in range(NT):
        g = V[i]
        w = [gsub(gmul(f[p], g[x]), gmul(g[p], f[x])) for x in range(N)]
        c = canon_projectif(w)
        if c is None:
            continue  # g proportionnel à f : déjà dans 'un'
        groupes.setdefault(c, []).append(i)
    deux = []
    for membres in groupes.values():
        for i in range(len(membres)):
            for j in range(i + 1, len(membres)):
                st, co = representer(f, [V[membres[i]], V[membres[j]]])
                assert st == "ok", "collision exacte sans ecriture : impossible"
                deux.append(((membres[i], membres[j]), co))
    return un, deux, NT

# ---------------------------------------------------------------- r = 3

def travail3(a):
    g1 = E[a]
    p = next(x for x in range(N) if F[x] != (0, 0))
    fp = F[p]
    g1p = UNITE[g1[p]]
    q = None
    for x in range(N):
        D = gsub(gmul(fp, UNITE[g1[x]]), gmul(F[x], g1p))
        if D != (0, 0):
            q = x
            break
    stats = dict(images=0, candidats=0, dependants=0, hors=0, jokers_nuls=0, repli=0)
    if q is None:
        return a, [], stats  # g1 proportionnel à f (exclu par r = 1)
    fq = F[q]
    g1q = UNITE[g1[q]]
    Ax = [gsub(gmul(fq, UNITE[g1[x]]), gmul(F[x], g1q)) for x in range(N)]
    Bx = [gsub(gmul(fp, UNITE[g1[x]]), gmul(F[x], g1p)) for x in range(N)]
    SAl = (sum(l * z[0] for l, z in zip(LAMV, Ax)), sum(l * z[1] for l, z in zip(LAMV, Ax)))
    SBl = (sum(l * z[0] for l, z in zip(LAMV, Bx)), sum(l * z[1] for l, z in zip(LAMV, Bx)))
    SAm = (sum(l * z[0] for l, z in zip(MUV, Ax)), sum(l * z[1] for l, z in zip(MUV, Ax)))
    SBm = (sum(l * z[0] for l, z in zip(MUV, Bx)), sum(l * z[1] for l, z in zip(MUV, Bx)))
    RAl, RBl, RAm, RBm = _rots(SAl), _rots(SBl), _rots(SAm), _rots(SBm)
    Dr, Di = D

    def Qplein(g):
        return [gadd(gsub(gmul(UNITE[g[p]], Ax[x]), gmul(UNITE[g[q]], Bx[x])), gmul(UNITE[g[x]], D))
                for x in range(N)]

    groupes = {}
    jokers = []
    for idx in range(a + 1, NT):
        e = E[idx]
        ep = e[p]
        eq = e[q]
        u = RAl[ep]
        v = RBl[eq]
        lr, li = LAM[idx]
        Lr = u[0] - v[0] + Dr * lr - Di * li
        Li = u[1] - v[1] + Dr * li + Di * lr
        u = RAm[ep]
        v = RBm[eq]
        mr, mi = MU[idx]
        Mr = u[0] - v[0] + Dr * mr - Di * mi
        Mi = u[1] - v[1] + Dr * mi + Di * mr
        if Mr == 0 and Mi == 0:
            if Lr == 0 and Li == 0:
                jokers.append(idx)
                continue
            k = "inf"
        else:
            nr = Lr * Mr + Li * Mi
            ni = Li * Mr - Lr * Mi
            d = Mr * Mr + Mi * Mi
            g = gcd(nr, ni, d)
            k = (nr // g, ni // g, d // g)
        lst = groupes.get(k)
        if lst is None:
            groupes[k] = [idx]
        else:
            lst.append(idx)
    stats["images"] = NT - a - 1
    repli = False
    for w in jokers:
        if canon_projectif(Qplein(E[w])) is None:
            stats["jokers_nuls"] += 1
        else:
            repli = True
    if repli:
        stats["repli"] = 1
        groupes = {}
        for idx in range(a + 1, NT):
            c = canon_projectif(Qplein(E[idx]))
            if c is not None:
                groupes.setdefault(c, []).append(idx)
    # Tri exact d'une paire candidate (b, c) :
    #  1. Q_a(g_b), Q_a(g_c) entiers ; s'ils ne sont pas proportionnels (formes canoniques
    #     exactes différentes), aucune écriture (f, g1, g_b, g_c) n'existe : 'hors'.
    #  2. Sinon h = Qb[x0] g_c - Qc[x0] g_b vérifie Q_a(h) = 0, donc h = alpha f + beta g1 avec
    #     alpha D = h_p g1_q - h_q g1_p (Cramer sur les pivots). alpha = 0 : relation entre
    #     les trois termes ('dependants') ; alpha != 0 : f est dans span(g1, g_b, g_c),
    #     confirmé et résolu par élimination exacte (representer).
    cacheQ = {}

    def Qc_(idx):
        r_ = cacheQ.get(idx)
        if r_ is None:
            w_ = Qplein(E[idx])
            r_ = (w_, canon_projectif(w_))
            cacheQ[idx] = r_
        return r_
    trouves = []
    for membres in groupes.values():
        if len(membres) < 2:
            continue
        for i in range(len(membres)):
            for j in range(i + 1, len(membres)):
                stats["candidats"] += 1
                b, c = membres[i], membres[j]
                Qb, kb = Qc_(b)
                Qcc, kc = Qc_(c)
                if kb != kc:
                    stats["hors"] += 1
                    continue
                x0 = next(x for x in range(N) if Qb[x] != (0, 0))
                vb, vc = V[b], V[c]
                hp = gsub(gmul(Qb[x0], vc[p]), gmul(Qcc[x0], vb[p]))
                hq = gsub(gmul(Qb[x0], vc[q]), gmul(Qcc[x0], vb[q]))
                num = gsub(gmul(hp, g1q), gmul(hq, g1p))
                if num == (0, 0):
                    stats["dependants"] += 1
                    continue
                st, co = representer(F, [V[a], vb, vc])
                assert st == "ok", "alpha != 0 sans ecriture : incoherence"
                trouves.append(((a, b, c), co))
    return a, trouves, stats

# ---------------------------------------------------------------- r = 4

def _det3(u, v, w, i, j, k):
    t1 = gmul(u[i], gsub(gmul(v[j], w[k]), gmul(v[k], w[j])))
    t2 = gmul(u[j], gsub(gmul(v[i], w[k]), gmul(v[k], w[i])))
    t3 = gmul(u[k], gsub(gmul(v[i], w[j]), gmul(v[j], w[i])))
    return gadd(gsub(t1, t2), t3)


def travail4(a):
    """Toutes les paires (a, b), b > a ; images des termes d'indice > b."""
    stats = dict(paires=0, images=0, candidats=0, dependants=0, hors=0, jokers_nuls=0, repli=0)
    trouves = []
    g1 = V[a]
    for b in range(a + 1, NT):
        g2 = V[b]
        stats["paires"] += 1
        piv = None
        for p in range(N):
            for q in range(p + 1, N):
                for r in range(q + 1, N):
                    D = _det3(F, g1, g2, p, q, r)
                    if D != (0, 0):
                        piv = (p, q, r)
                        break
                if piv:
                    break
            if piv:
                break
        if piv is None:
            continue  # f, g1, g2 liés : écriture à <= 2 termes, exclue avant
        p, q, r = piv
        d1 = [_det3(F, g1, g2, q, r, x) for x in range(N)]
        d2 = [_det3(F, g1, g2, p, r, x) for x in range(N)]
        d3 = [_det3(F, g1, g2, p, q, x) for x in range(N)]

        def forme(W, d, s):
            return (s * sum(l * z[0] for l, z in zip(W, d)), s * sum(l * z[1] for l, z in zip(W, d)))
        Ra_l, Rb_l, Rc_l = _rots(forme(LAMV, d1, -1)), _rots(forme(LAMV, d2, 1)), _rots(forme(LAMV, d3, -1))
        Ra_m, Rb_m, Rc_m = _rots(forme(MUV, d1, -1)), _rots(forme(MUV, d2, 1)), _rots(forme(MUV, d3, -1))
        Dr, Di = D

        def Qplein(e):
            # Q(g)_x = -g_p d1(x) + g_q d2(x) - g_r d3(x) + g_x D  (développement de Laplace)
            out = []
            for x in range(N):
                s = gmul(UNITE[e[x]], D)
                s = gsub(s, gmul(UNITE[e[p]], d1[x]))
                s = gadd(s, gmul(UNITE[e[q]], d2[x]))
                s = gsub(s, gmul(UNITE[e[r]], d3[x]))
                out.append(s)
            return out

        groupes = {}
        jokers = []
        for idx in range(b + 1, NT):
            e = E[idx]
            ep, eq, er = e[p], e[q], e[r]
            u, v, w = Ra_l[ep], Rb_l[eq], Rc_l[er]
            lr, li = LAM[idx]
            Lr = u[0] + v[0] + w[0] + Dr * lr - Di * li
            Li = u[1] + v[1] + w[1] + Dr * li + Di * lr
            u, v, w = Ra_m[ep], Rb_m[eq], Rc_m[er]
            mr, mi = MU[idx]
            Mr = u[0] + v[0] + w[0] + Dr * mr - Di * mi
            Mi = u[1] + v[1] + w[1] + Dr * mi + Di * mr
            if Mr == 0 and Mi == 0:
                if Lr == 0 and Li == 0:
                    jokers.append(idx)
                    continue
                k = "inf"
            else:
                nr = Lr * Mr + Li * Mi
                ni = Li * Mr - Lr * Mi
                d = Mr * Mr + Mi * Mi
                g = gcd(nr, ni, d)
                k = (nr // g, ni // g, d // g)
            lst = groupes.get(k)
            if lst is None:
                groupes[k] = [idx]
            else:
                lst.append(idx)
        stats["images"] += NT - b - 1
        repli = False
        for w_ in jokers:
            if canon_projectif(Qplein(E[w_])) is None:
                stats["jokers_nuls"] += 1
            else:
                repli = True
        if repli:
            stats["repli"] += 1
            groupes = {}
            for idx in range(b + 1, NT):
                c = canon_projectif(Qplein(E[idx]))
                if c is not None:
                    groupes.setdefault(c, []).append(idx)
        # Tri exact (même principe qu'en r = 3) : proportionnalité exacte de Q(g_c), Q(g_d),
        # puis h = Qc[x0] g_d - Qd[x0] g_c = alpha f + beta1 g1 + beta2 g2 avec
        # alpha D = det[h; g1; g2] sur les colonnes (p, q, r) (Cramer).
        cacheQ = {}

        def Qc_(idx):
            r_ = cacheQ.get(idx)
            if r_ is None:
                w_ = Qplein(E[idx])
                r_ = (w_, canon_projectif(w_))
                cacheQ[idx] = r_
            return r_
        for membres in groupes.values():
            if len(membres) < 2:
                continue
            for i in range(len(membres)):
                for j in range(i + 1, len(membres)):
                    stats["candidats"] += 1
                    c_, d_ = membres[i], membres[j]
                    Qcv, kc = Qc_(c_)
                    Qdv, kd = Qc_(d_)
                    if kc != kd:
                        stats["hors"] += 1
                        continue
                    x0 = next(x for x in range(N) if Qcv[x] != (0, 0))
                    vc, vd = V[c_], V[d_]
                    h = [gsub(gmul(Qcv[x0], vd[x]), gmul(Qdv[x0], vc[x])) for x in range(N)]
                    if _det3(h, g1, g2, p, q, r) == (0, 0):
                        stats["dependants"] += 1
                        continue
                    st, co = representer(F, [V[a], V[b], vc, vd])
                    assert st == "ok", "alpha != 0 sans ecriture : incoherence"
                    trouves.append(((a, b, c_, d_), co))
    return a, trouves, stats

# ---------------------------------------------------------------- pilote

def lancer(n, f, rmax, procs=12, graine=20261207, journal=print, sans_precondition=False, garder=None):
    """Renvoie dict r -> liste d'écritures (indices, coefficients)."""
    init(n, f, graine, garder)
    res = {}
    t0 = time.time()
    un, deux, eff = recherche_1_2(F)
    res[1], res[2] = [((i,), None) for i in un], deux
    journal("  r=1 : %d termes testes, %d ecriture(s) ; r=2 : %d images Q(g), %d ecriture(s) ; %.1f s"
            % (eff, len(un), eff, len(deux), time.time() - t0))
    if rmax < 3:
        return res
    if (un or deux) and not sans_precondition:
        journal("  r=3 non lance : la cible a une ecriture a <= 2 termes (hypothese de completude)")
        return res
    t0 = time.time()
    tot = {}
    tr = []
    with Pool(procs, initializer=init, initargs=(n, f, graine, garder)) as pool:
        for a, trouves, st in pool.imap_unordered(travail3, range(NT), chunksize=16):
            tr.extend(trouves)
            for k, v in st.items():
                tot[k] = tot.get(k, 0) + v
    res[3] = sorted(tr)
    journal("  r=3 : %d termes g1, %d images, %d paires candidates (%d liees, %d hors du span), "
            "jokers nuls %d, replis exacts %d ; %d ecriture(s) ; %.1f s"
            % (NT, tot.get("images", 0), tot.get("candidats", 0), tot.get("dependants", 0),
               tot.get("hors", 0), tot.get("jokers_nuls", 0), tot.get("repli", 0), len(tr),
               time.time() - t0))
    if rmax < 4:
        return res
    if res[3] and not sans_precondition:
        journal("  r=4 non lance : la cible a une ecriture a 3 termes")
        return res
    t0 = time.time()
    tot = {}
    tr = []
    with Pool(procs, initializer=init, initargs=(n, f, graine, garder)) as pool:
        for a, trouves, st in pool.imap_unordered(travail4, range(NT), chunksize=1):
            tr.extend(trouves)
            for k, v in st.items():
                tot[k] = tot.get(k, 0) + v
    res[4] = sorted(tr)
    journal("  r=4 : %d paires (g1,g2), %d images, %d paires candidates (%d liees, %d hors du span), "
            "jokers nuls %d, replis exacts %d ; %d ecriture(s) ; %.1f s"
            % (tot.get("paires", 0), tot.get("images", 0), tot.get("candidats", 0),
               tot.get("dependants", 0), tot.get("hors", 0), tot.get("jokers_nuls", 0),
               tot.get("repli", 0), len(tr), time.time() - t0))
    return res


def decrire_terme(t):
    return "".join("." if e < 0 else str(e) for e in t)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cible")
    ap.add_argument("rmax", type=int)
    ap.add_argument("--procs", type=int, default=12)
    args = ap.parse_args()
    n, f = cible(args.cible)
    print("Cible %s sur F_2^%d, valeurs (point 0 en tete) : %s" % (args.cible, n, [z[0] if z[1] == 0 else z for z in f]))
    sys.stdout.flush()
    t0 = time.time()
    res = lancer(n, f, args.rmax, procs=args.procs, journal=lambda s: (print(s), sys.stdout.flush()))
    for r in sorted(res):
        for idxs, co in res[r]:
            G = [V[i] for i in idxs]
            if co is None:
                st, co = representer(f, G)
            ok = verifier_somme(f, G, co)
            print("  ecriture r=%d : %s ; verification point par point : %s" % (
                r, " + ".join("%s * [%s]" % (texte_q(c), decrire_terme(E[i])) for c, i in zip(co, idxs)),
                "OK" if ok else "ECHEC"))
    print("Temps total %.1f s" % (time.time() - t0))
