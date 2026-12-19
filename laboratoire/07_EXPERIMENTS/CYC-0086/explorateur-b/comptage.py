"""CYC-0086, explorateur B : comptage exact de R(F) et statistiques de recâblage.

Usage : python3 -B comptage.py n kmin kmax [verif] [procs]

Pour chaque k, chaque orbite O (sous G) de fonctions normales de complexité k :
  |O|, r'(F) (classes normalisées ; r = 2^(k-1) r'), somme des e(Gamma)
  (r_ord = 2^k * 2^(k-1) * somme e), et, pour le tirage de référence
  (Gamma uniforme dans R(F), v uniforme parmi les portes ET, theta uniforme
  non nul), les parts de deplacements non nuls et les dimensions de D(Gamma).
Les quantités non invariantes par translation (profil) sont sommées sur les
2^n translatées de chaque classe (voir le rapport, « Approche »).
Sortie : resultats_n{n}_k{k}.json
"""
import json
import sys
import time
import multiprocessing as mp
from moteur import Moteur, Profil, bfs_etats, rang, nb_essentielles, OPS_ABC, BASE
SUFFIXE = '' if BASE == 'B2' else '_ET'

LCM = 60  # rem <= 6

G_M = None
G_P = None
G_ELESS = None
G_K = None
G_VERIF = False


def init_worker(n, k, eless, verif):
    global G_M, G_P, G_ELESS, G_K, G_VERIF
    G_M = Moteur(n)
    G_P = Profil(n)
    G_ELESS = eless
    G_K = k
    G_VERIF = verif


def ext_contient(M, h, W):
    L = len(W)
    for i in range(L):
        u = W[i]
        for j in range(i + 1, L):
            if h in M.ops(u, W[j]):
                return True
    return False


def calculable(M, U):
    avail = list(M.X)
    reste = set(U)
    progres = True
    while reste and progres:
        progres = False
        for h in list(reste):
            if ext_contient(M, h, avail):
                avail.append(h)
                reste.discard(h)
                progres = True
    return not reste


def calc_rem(M, S):
    r = 0
    for h in S:
        Sm = [x for x in S if x != h]
        if ext_contient(M, h, list(M.X) + Sm) and calculable(M, Sm):
            r += 1
    return r


def dfact_impair(m):  # (2m-1)!! pour m >= 1 ; 1 pour m = 0
    r = 1
    for i in range(1, 2 * m, 2):
        r *= i
    return r


def nouv_acc():
    # 0 R, 1 RE, 2 R_noET, 3 Sq, 4 M_out, 5 Sq_out, 6 M_int, 7 Sq_int,
    # 8 Hdim, 9 Hdim_out, 10 Hdim_int, 11 nonRO, 12 T_all, 13 T_nz,
    # 14 T_all_out, 15 T_nz_out, 16 NT, 17 NW, 18 blocprod, 19 sumET, 20 nbXORgates
    # 21 rejets (v, theta) dont la fonction descend sous k, 22 rejets à la sortie,
    # 23 sortie ET (poids x 7), 24 part de rejet au tirage de référence
    # 25 dist -> [somme W8.cn, somme W8.7] ; 26 dist -> [somme W.densite(dF), somme W]
    return [0, 0, 0, 0.0, 0, 0.0, 0, 0.0, {}, {}, {}, 0, 0, 0, 0, 0, 0, 0, None, 0, 0, 0, 0, 0, 0.0, {}, {}]


def descend(f):
    """C(f) < k ? (f quelconque ; G_ELESS = normales de coût <= k-1)."""
    if f & 1:
        f ^= G_M.FULL
    if isinstance(G_ELESS, bytearray):
        q = f >> 1
        return (G_ELESS[q >> 3] >> (q & 7)) & 1 == 1
    return f in G_ELESS


def traiter_T(S, Fv, W8, acc_by_F):
    """S : liste de k-1 fonctions normales ; Fv : sortie ; W8 : poids entier
    par translatée (= orb * LCM / rem)."""
    M, P = G_M, G_P
    n, FULL = M.n, M.FULL
    k = len(S) + 1
    funcs = list(M.X) + list(S) + [Fv]
    nw = n + k
    out = nw - 1
    # options par porte
    options = []
    for h in range(n, nw):
        fh = funcs[h]
        allowed = [w for w in range(nw - 1) if w != h]  # jamais la sortie
        opts = []
        for i in range(len(allowed)):
            w1 = allowed[i]
            u = funcs[w1]
            for j in range(i + 1, len(allowed)):
                w2 = allowed[j]
                r = M.ops(u, funcs[w2])
                for op in range(len(r)):
                    if r[op] == fh:
                        opts.append((w1, w2, op))
        if not opts:
            return
        options.append(opts)
    acc = acc_by_F.get(Fv)
    if acc is None:
        acc = nouv_acc()
        acc_by_F[Fv] = acc
    acc[16] += W8 * (1 << n)
    # énumération des câblages sans cycle
    choix = [None] * k
    parents = [()] * nw  # parents (portes) de chaque fil

    def atteint(src, cible):
        # cible est-il un ancêtre de src (via parents déjà fixés) ?
        pile = [src]
        vus = set()
        while pile:
            x = pile.pop()
            if x == cible:
                return True
            if x in vus:
                continue
            vus.add(x)
            pile.extend(parents[x])
        return False

    structs = {}

    def rec(i):
        if i == k:
            traiter_classe(funcs, choix, n, k, W8, acc, structs)
            return
        h = n + i
        for (w1, w2, op) in options[i]:
            ps = tuple(w for w in (w1, w2) if w >= n)
            if any(atteint(p, h) for p in ps):
                continue
            choix[i] = (w1, w2, op)
            parents[h] = ps
            rec(i + 1)
            parents[h] = ()
        choix[i] = None

    rec(0)
    acc[17] += W8 * (1 << n) * len(structs)


def traiter_classe(funcs, choix, n, k, W8, acc, structs):
    M, P = G_M, G_P
    FULL = M.FULL
    nw = n + k
    out = nw - 1
    structs[tuple((c[0], c[1]) for c in choix)] = 1
    # ordre topologique et extensions linéaires (sortie en dernier)
    par = [[w - n for w in (c[0], c[1]) if w >= n] for c in choix]
    pm = [0] * k
    for i in range(k):
        for p in par[i]:
            pm[i] |= 1 << p
    # sanity : toutes les portes sont ancêtres de la sortie
    anc = 0
    pile = [k - 1]
    while pile:
        x = pile.pop()
        if (anc >> x) & 1:
            continue
        anc |= 1 << x
        pile.extend(par[x])
    assert anc == (1 << k) - 1, "porte inutile dans un circuit de taille C(F)"
    dp = [0] * (1 << k)
    dp[0] = 1
    for mask in range(1 << k):
        if not dp[mask]:
            continue
        for i in range(k):
            if not (mask >> i) & 1 and (pm[i] & mask) == pm[i]:
                dp[mask | (1 << i)] += dp[mask]
    elin = dp[(1 << k) - 1]
    # ordre topologique
    topo = []
    fait = 0
    while len(topo) < k:
        for i in range(k):
            if not (fait >> i) & 1 and (pm[i] & fait) == pm[i]:
                topo.append(i)
                fait |= 1 << i
    # lecture unique ?
    lus = {}
    for c in choix:
        for w in (c[0], c[1]):
            lus[w] = lus.get(w, 0) + 1
    ro = all(v == 1 for v in lus.values())

    def evaluer(ov, val):
        vals = funcs[:]
        for i in topo:
            g = n + i
            if g == ov:
                vals[g] = val
                continue
            w1, w2, op = choix[i]
            u = vals[w1]
            v = vals[w2]
            if op == 0:
                vals[g] = u & v
            elif op == 1:
                vals[g] = u & (v ^ FULL)
            elif op == 2:
                vals[g] = (u ^ FULL) & v
            elif op == 3:
                vals[g] = u | v
            else:
                vals[g] = u ^ v
        return vals[out]

    Fv = funcs[out]
    ET = [i for i in range(k) if choix[i][2] != 4]
    lecteurs = [[] for _ in range(k)]
    for i in range(k):
        for p in par[i]:
            lecteurs[p].append(i)
    dist = [None] * k
    dist[k - 1] = 0
    file_ = [k - 1]
    while file_:
        x = file_.pop(0)
        for p in par[x]:
            if dist[p] is None:
                dist[p] = dist[x] + 1
                file_.append(p)
    W = W8 * (1 << n)  # poids total sur les translatées
    acc[0] += W
    acc[1] += W * elin
    if not ET:
        acc[2] += W
    acc[19] += W * len(ET)
    acc[20] += W * (k - len(ET))
    if not ro:
        acc[11] += W
    elif acc[18] is None:
        # produit (2b-3)!! sur les blocs associatifs
        racine = list(range(k))

        def trouver(x):
            while racine[x] != x:
                racine[x] = racine[racine[x]]
                x = racine[x]
            return x
        for i in range(k):
            w1, w2, op = choix[i]
            for cote, w in ((0, w1), (1, w2)):
                if w < n:
                    continue
                j = w - n
                opj = choix[j][2]
                if op == 4 and opj == 4:
                    racine[trouver(j)] = trouver(i)
                elif op != 4 and opj != 4:
                    a, b, c = OPS_ABC[op]
                    cj = OPS_ABC[opj][2]
                    if (a if cote == 0 else b) == cj:
                        racine[trouver(j)] = trouver(i)
        tailles = {}
        for i in range(k):
            r = trouver(i)
            tailles[r] = tailles.get(r, 0) + 1
        prod = 1
        for t in tailles.values():
            prod *= dfact_impair(t)
        acc[18] = prod
    # données par porte ET : A = anf(dF.Z'), B = anf(dF.Y'), C = anf(dF)
    donnees = []
    for i in ET:
        g = n + i
        w1, w2, op = choix[i]
        y = funcs[w1]
        z = funcs[w2]
        a, b, c = OPS_ABC[op]
        Yp = y ^ (FULL if a else 0)
        Zp = z ^ (FULL if b else 0)
        if g == out:
            d = FULL
        else:
            d = evaluer(g, 0) ^ evaluer(g, FULL)
        nrej = 0
        for th in range(1, 8):
            al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
            nv = ((y ^ (FULL if a ^ al else 0)) & (z ^ (FULL if b ^ be else 0))) ^ (FULL if c ^ ga else 0)
            if descend(evaluer(g, nv)):
                nrej += 1
        if G_VERIF:
            old = funcs[g]
            for th in range(1, 8):
                al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
                nv = ((y ^ (FULL if a ^ al else 0)) & (z ^ (FULL if b ^ be else 0))) ^ (FULL if c ^ ga else 0)
                Fp = evaluer(g, nv)
                e = Fv ^ Fp
                ch = (Zp if al else 0) ^ (Yp if be else 0) ^ (FULL if (al & be) ^ ga else 0)
                assert old ^ nv == ch, "variation locale"
                assert e == d & ch, "identite F + F_{v,theta} = dF.(...)"
        dv = dist[i]
        dd_ = acc[26].setdefault(dv, [0, 0])
        dd_[0] += W * bin(d).count('1') / M.N
        dd_[1] += W
        donnees.append((g == out, P.anf(d & Zp), P.anf(d & Yp), P.anf(d), nrej, dv))
    if not ET:
        for a in range(1 << n):
            for H in (acc[8], acc[9], acc[10]):
                H[0] = H.get(0, 0) + W8
        return
    nET = len(ET)
    rj = sum(dd[4] for dd in donnees)
    acc[21] += W * rj
    acc[24] += W * rj / (7 * nET)
    for dd in donnees:
        if dd[0]:
            acc[22] += W * dd[4]
            acc[23] += W * 7
    dists_et = [dd[5] for dd in donnees]
    donnees = [dd[:4] for dd in donnees]
    nint = sum(1 for dd in donnees if not dd[0])
    out_et = any(dd[0] for dd in donnees)
    for a in range(1 << n):
        vec_all = []
        vec_out = []
        vec_int = []
        cnt_tot = 0
        cnt_out = 0
        cnt_int = 0
        for idx_d, (est_out, A, B, C) in enumerate(donnees):
            pa = P.pi_a(a, A)
            pb = P.pi_a(a, B)
            pc = P.pi_a(a, C)
            cn = 0
            # theta = (al, be, ga) non nul
            for th in range(1, 8):
                al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
                dl = (pa if al else 0) ^ (pb if be else 0) ^ (pc if (al & be) ^ ga else 0)
                if dl:
                    cn += 1
            cnt_tot += cn
            st = acc[25].setdefault(dists_et[idx_d], [0, 0])
            st[0] += W8 * cn
            st[1] += W8 * 7
            trio = (pa, pb, pc)
            vec_all.extend(trio)
            if est_out:
                cnt_out += cn
                vec_out.extend(trio)
            else:
                cnt_int += cn
                vec_int.extend(trio)
        acc[3] += W8 * cnt_tot / (7 * nET)
        acc[12] += W8 * 7 * nET
        acc[13] += W8 * cnt_tot
        if out_et:
            acc[4] += W8
            acc[5] += W8 * cnt_out / 7
            acc[14] += W8 * 7
            acc[15] += W8 * cnt_out
        if nint:
            acc[6] += W8
            acc[7] += W8 * cnt_int / (7 * nint)
        for H, vv in ((acc[8], vec_all), (acc[9], vec_out), (acc[10], vec_int)):
            d = rang(vv)
            H[d] = H.get(d, 0) + W8


def travail(lot):
    """lot : liste de (etat, stab). Renvoie dict F -> accumulateurs."""
    M = G_M
    k = G_K
    acc_by_F = {}
    nG = len(M.G)
    for etat, stab in lot:
        orb = nG // stab
        Wl = list(M.X) + list(etat)
        present = set(Wl)
        present.add(0)
        gs = set()
        L = len(Wl)
        for i in range(L):
            u = Wl[i]
            for j in range(i + 1, L):
                for g in M.ops(u, Wl[j]):
                    if g not in present:
                        gs.add(g)
        bm = G_ELESS if isinstance(G_ELESS, bytearray) else None
        for g in gs:
            Fs = set()
            for w in Wl:
                for Fv in M.ops(g, w):
                    if bm is not None:
                        q = Fv >> 1
                        if not (bm[q >> 3] >> (q & 7)) & 1:
                            Fs.add(Fv)
                    elif Fv not in G_ELESS:
                        Fs.add(Fv)
            if not Fs:
                continue
            S = list(etat) + [g]
            rem = calc_rem(M, S)
            assert rem >= 1 and LCM % rem == 0
            W8 = orb * (LCM // rem)
            for Fv in Fs:
                traiter_T(S, Fv, W8, acc_by_F)
    return acc_by_F


def fusionner(dst, src):
    for F, a in src.items():
        b = dst.get(F)
        if b is None:
            dst[F] = a
            continue
        for i in range(len(a)):
            if i in (8, 9, 10, 25, 26):
                for d, v in a[i].items():
                    if isinstance(v, list):
                        cur = b[i].setdefault(d, [0, 0])
                        cur[0] += v[0]
                        cur[1] += v[1]
                    else:
                        b[i][d] = b[i].get(d, 0) + v
            elif i == 18:
                if b[18] is None:
                    b[18] = a[18]
            else:
                b[i] += a[i]


def main():
    n = int(sys.argv[1])
    kmin = int(sys.argv[2])
    kmax = int(sys.argv[3])
    verif = len(sys.argv) > 4 and sys.argv[4] == 'verif'
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 10
    t0 = time.time()
    M = Moteur(n)
    # états jusqu'au niveau kmax-2 ; coûts exacts jusqu'à kmax-1
    L = max(kmax - 2, 0)
    niveaux, cout = bfs_etats(M, L)
    print(f"etats : {[len(x) for x in niveaux]}  ({time.time()-t0:.1f}s)", flush=True)
    for k in range(max(kmin, 2), kmax + 1):
        t1 = time.time()
        if len(cout) > 2000000:
            # bitmap des normales de coût <= k-1 (indice F >> 1), partagé par fork
            eless = bytearray(1 << (M.N - 4))
            for f, cf in cout.items():
                if cf <= k - 1:
                    q = f >> 1
                    eless[q >> 3] |= 1 << (q & 7)
        else:
            eless = set(f for f, c in cout.items() if c <= k - 1)
        etats = list(niveaux[k - 2].items())
        lots = [etats[i::procs * 4] for i in range(procs * 4)]
        acc = {}
        ctx = mp.get_context('fork')
        with ctx.Pool(procs, initializer=init_worker, initargs=(n, k, eless, verif)) as pool:
            for res in pool.imap_unordered(travail, lots):
                fusionner(acc, res)
        # regroupement par orbite
        orb = {}
        for F, a in acc.items():
            m = M.orbite_min(F)
            if m not in orb:
                orb[m] = [M.taille_orbite(m), nouv_acc()]
            fusionner({0: orb[m][1]}, {0: a})
        # coûts : les normales trouvées sont de coût k
        nb_norm = sum(v[0] for v in orb.values())
        for m in orb:
            pass
        sortie = []
        denom = LCM * (1 << n)
        for m, (taille, a) in sorted(orb.items()):
            R = a[0]
            assert R % (denom * taille) == 0, ("r' non entier", m, R, denom, taille)
            rp = R // (denom * taille)
            assert a[1] % (denom * taille) == 0
            se = a[1] // (denom * taille)
            sortie.append({
                'rep': m, 'taille': taille, 'ess': nb_essentielles(M, m),
                'rprime': rp, 'sum_elin': se,
                'NT': a[16] / (denom * taille), 'NW': a[17] / (denom * taille),
                'noET': a[2] / R, 'Sq': a[3]/ R,
                'M_out': a[4]/ R, 'Sq_out': a[5]/ R,
                'M_int': a[6]/ R, 'Sq_int': a[7]/ R,
                'Hdim': {d: v/ R for d, v in a[8].items()},
                'Hdim_out': {d: v/ R for d, v in a[9].items()},
                'Hdim_int': {d: v/ R for d, v in a[10].items()},
                'nonRO': a[11] / R, 'T_all': a[12]/ R, 'T_nz': a[13]/ R,
                'T_all_out': a[14]/ R, 'T_nz_out': a[15]/ R,
                'bloc': a[18], 'ET_moy': a[19] / R, 'XOR_moy': a[20] / R,
                'rej_triplets': a[21] / R, 'rej_sortie': a[22] / R, 'trip_sortie': a[23] / R,
                'rej_ref': a[24] / R,
                'prof_delta': {d: [v[0] / R, v[1] / R] for d, v in a[25].items()},
                'prof_densite': {d: [v[0] / R, v[1] / R] for d, v in a[26].items()},
            })
        with open(f"resultats{SUFFIXE}_n{n}_k{k}.json", "w") as fh:
            json.dump(sortie, fh)
        print(f"n={n} k={k}: orbites {len(orb)}, normales {nb_norm}, |E=_k| = {2*nb_norm}  "
              f"({time.time()-t1:.1f}s)", flush=True)
        # les normales de coût k (pour le niveau suivant)
        if k == kmax:
            continue
        for m in orb:
            for s in range(len(M.G)):
                h = M.agir(s, m)
                if h not in cout:
                    cout[h] = k
    print(f"total {time.time()-t0:.1f}s")


if __name__ == '__main__':
    main()
