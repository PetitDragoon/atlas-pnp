"""CYC-0086, test H, expérimentateur 1 — lecture des sorties (cellules des
proxys, tables exactes) et estimateurs avec intervalles de confiance à 95 %.
Bibliothèque standard seule."""
import math, os, collections, gzip

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIES = os.path.join(ICI, 'sorties')
OBS = ['y01', 'y025', 'yz', 'Dm', 'and1', 'dyz1', 'and0', 'dyz0']
Z = 1.959964


def lire_cellules(chemin):
    """{(k, kp): dict} avec cnt, sw, sw2, slr, slr2 et, par observable o,
    so, so2, swo, sw2o, sw2o2."""
    cel = {}
    entete = None
    if not os.path.exists(chemin) and os.path.exists(chemin + '.gz'):
        chemin = chemin + '.gz'
    flux = gzip.open(chemin, 'rt') if chemin.endswith('.gz') else open(chemin)
    for L in flux:
        if L.startswith('#'):
            if entete is None:
                entete = L
            continue
        a = L.split()
        k, kp = int(a[0]), int(a[1])
        v = list(map(float, a[2:]))
        d = {'cnt': v[0], 'sw': v[1], 'sw2': v[2], 'slr': v[3], 'slr2': v[4]}
        for j, o in enumerate(OBS):
            b = 5 + 5 * j
            d[o] = v[b:b + 5]
        cel[(k, kp)] = d
    return cel, entete


def cumuler(cellules):
    tot = None
    for d in cellules:
        if tot is None:
            tot = {'cnt': 0, 'sw': 0, 'sw2': 0, 'slr': 0, 'slr2': 0}
            for o in OBS:
                tot[o] = [0.0] * 5
        for c in ('cnt', 'sw', 'sw2', 'slr', 'slr2'):
            tot[c] += d[c]
        for o in OBS:
            for i in range(5):
                tot[o][i] += d[o][i]
    return tot


def moyenne(tot, o, pondere=False, cond=None):
    """Moyenne (et demi-largeur de l'IC à 95 %) de l'observable o.
    cond : observable indicatrice par laquelle on conditionne (ratio
    Σ o·cond / Σ cond, o étant déjà multiplié par cond dans les cellules)."""
    if tot is None:
        return float('nan'), float('nan')
    if not pondere:
        nb = tot['cnt']
        if cond is None:
            s, s2 = tot[o][0], tot[o][1]
            m = s / nb
            var = max(s2 / nb - m * m, 0.0)
            return m, Z * math.sqrt(var / nb) if nb > 1 else float('nan')
        # ratio Σx / Σc, x = o·c, c ∈ {0,1} ; variance par la méthode delta
        sx, sx2 = tot[o][0], tot[o][1]
        sc = tot[cond][0]
        if sc == 0:
            return float('nan'), float('nan')
        m = sx / sc
        # Σ (x − m c)² = Σx² − 2m Σx c + m² Σc² ; x c = x, c² = c
        ss = sx2 - 2 * m * sx + m * m * sc
        return m, Z * math.sqrt(max(ss, 0.0)) / sc
    sw = tot['sw']
    if cond is None:
        swo, sw2o, sw2o2 = tot[o][2], tot[o][3], tot[o][4]
        m = swo / sw
        ss = sw2o2 - 2 * m * sw2o + m * m * tot['sw2']
        return m, Z * math.sqrt(max(ss, 0.0)) / sw
    swx, sw2x, sw2x2 = tot[o][2], tot[o][3], tot[o][4]
    swc, sw2c = tot[cond][2], tot[cond][3]
    if swc == 0:
        return float('nan'), float('nan')
    m = swx / swc
    ss = sw2x2 - 2 * m * sw2x + m * m * sw2c
    return m, Z * math.sqrt(max(ss, 0.0)) / swc


def ess(tot):
    return tot['sw'] ** 2 / tot['sw2'] if tot and tot['sw2'] > 0 else 0.0


def par_k(cel):
    g = collections.defaultdict(list)
    for (k, kp), d in cel.items():
        g[k].append(d)
    return {k: cumuler(v) for k, v in g.items()}


def par_kp(cel, kmin=None, kmax=None):
    g = collections.defaultdict(list)
    for (k, kp), d in cel.items():
        if kmin is not None and k < kmin:
            continue
        if kmax is not None and k > kmax:
            continue
        g[kp].append(d)
    return {kp: cumuler(v) for kp, v in g.items()}


def kp_moyen(cel):
    s = collections.defaultdict(lambda: [0.0, 0.0, 0.0])
    for (k, kp), d in cel.items():
        s[k][0] += d['cnt']
        s[k][1] += d['cnt'] * kp
        s[k][2] += d['cnt'] * kp * kp
    out = {}
    for k, (c, a, b) in s.items():
        m = a / c
        out[k] = (m, Z * math.sqrt(max(b / c - m * m, 0) / c))
    return out


def lire_exact(chemin):
    """Lignes de exact.c : {(n, k): dict}."""
    res = {}
    for L in open(chemin):
        if L.startswith('#') or '|' not in L:
            continue
        a, b, c, _ = L.split('|')
        x = a.split()
        n, k = int(x[0]), int(x[1])
        d = {'E': int(x[2]), 'rmin': float(x[5]), 'rmax': float(x[6]), 'rmoy': float(x[7]),
             'CV': float(x[8]), 'Lambda': float(x[9]), 'varlnr': float(x[10])}
        for nom, part in (('nu', b), ('rho', c)):
            y = list(map(float, part.split()))
            d[nom] = dict(zip(['y01', 'y025', 'yz', 'Dm', 'and', 'dyz'], y))
        res[(n, k)] = d
    return res


def binom_ref(n):
    """Uniforme sur toutes les fonctions : P(D ≥ 0,1), P(D ≥ 0,25), P(z ≥ 3), E[D]."""
    t = math.comb(n, 3)
    p1 = p2 = pz = ed = 0.0
    for c in range(t + 1):
        pr = math.comb(t, c) / 2 ** t
        d = abs(2 * c - t)
        p1 += pr * (5 * d >= t)
        p2 += pr * (2 * d >= t)
        pz += pr * (d * d >= 9 * t)
        ed += pr * d / (2 * t)
    return p1, p2, pz, ed


def f(x, nd=3):
    if x != x:
        return '—'
    return f"{x:.{nd}f}".replace('.', ',')


def fic(m, h, nd=3):
    if m != m:
        return '—'
    return f"{f(m, nd)} ± {f(h, nd)}"
