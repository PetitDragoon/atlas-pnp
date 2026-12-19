"""Analyse : lois exactes, calibration du proxy Q, tables n = 7 à 10, k*, kappa.

Usage : python3 -B analyse.py > ../sorties/analyse.md
"""
import json
import math
import os
from collections import defaultdict
from stats import observables, uniforme

ICI = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(ICI, '..', 'sorties')

PUBLIE = {  # experience.md, § 1 (|E=k|) et § 4 (n = 5 : p_0,25, p_0,1, E|dens - 1/2|)
    (4, 3): 2474, (4, 4): 10624, (4, 5): 24184, (4, 6): 25008, (4, 7): 2720,
    (5, 2): 1140, (5, 3): 11570, (5, 4): 109826, (5, 5): 995240, (5, 6): 8430800, (4, 2): 456,
}
PUB_P025 = {2: 0.3509, 3: 0.2861, 4: 0.2334, 5: 0.2011, 6: 0.1632}
PUB_P01 = {2: 0.737, 3: 0.870, 4: 0.818, 5: 0.800, 6: 0.787}
PUB_ED = {2: 0.170, 3: 0.179, 4: 0.165, 5: 0.152, 6: 0.141}
PUB_RHO_P025 = {2: 0.4800, 3: 0.3745, 4: 0.2903, 5: 0.2423, 6: 0.2234}


def wilson(x, m, z=1.96):
    if m == 0:
        return (float('nan'), float('nan'))
    p = x / m
    den = 1 + z * z / m
    c = (p + z * z / (2 * m)) / den
    h = z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / den
    return (c - h, c + h)


def exact_tables():
    ex = {}
    for n, f in [(4, 'exact2_n4_K7'), (5, 'exact2_n5_K7'), (5, 'exact3_n5_K8'), (6, 'exact2_n6_K7')]:
        if not os.path.exists(os.path.join(S, f + '.json')) or os.path.getsize(os.path.join(S, f + '.json')) == 0:
            continue
        d = json.load(open(os.path.join(S, f + '.json')))
        for lv in d['niveaux']:
            if lv['k'] >= 2:
                o = observables(lv['hist'], d['t'])
                o['card'] = 2 * lv['classes']
                ex[(n, lv['k'])] = o
    return ex


def load_q():
    q = {}
    p = os.path.join(S, 'proxy_q.jsonl')
    if not os.path.exists(p):
        return q
    for line in open(p):
        d = json.loads(line)
        q[(d['n'], d['k'])] = d
    return q


def batch_se(par, idx_n, idx_x):
    """écart type de p par moyennes de lots (un lot = une chaîne = un fil)"""
    ps = [(b[idx_x] / b[idx_n], b[idx_n]) for b in par if b[idx_n] > 0]
    if len(ps) < 2:
        return float('nan')
    tot = sum(w for _, w in ps)
    pm = sum(p * w for p, w in ps) / tot
    var = sum(w * (p - pm) ** 2 for p, w in ps) / tot
    return math.sqrt(var / (len(ps) - 1)) * 1.0


def fmt(x, d=4):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return '—'
    return ('%.' + str(d) + 'f') % x


def main():
    ex = exact_tables()
    q = load_q()
    out = []
    w = out.append
    w('## Loi exacte\n')
    for n in (4, 5, 6):
        u = uniforme({4: 4, 5: 10, 6: 20}[n])
        w('\n### n = %d (uniforme : p_0,1 = %s, p_0,25 = %s, p_z = %s, E[D] = %s)\n' % (
            n, fmt(u['p01']), fmt(u['p025']), fmt(u['pz']), fmt(u['ED'])))
        w('| k | \\|E⁼ₖ\\| | publié | p_0,1 | p_0,25 | p_z | E[D] |')
        w('|---|---|---|---|---|---|---|')
        for k in range(2, 9):
            if (n, k) not in ex:
                continue
            o = ex[(n, k)]
            pub = PUBLIE.get((n, k))
            w('| %d | %d | %s | %s | %s | %s | %s |' % (k, o['card'], ('%d' % pub + (' ✓' if pub == o['card'] else ' ✗')) if pub else '—',
                                                    fmt(o['p01']), fmt(o['p025']), fmt(o['pz']), fmt(o['ED'])))
    w('\nComparaison avec le § 4 publié (n = 5) :\n')
    w('| k | p_0,25 calculé | publié | p_0,1 calculé | publié | E[D] calculé | publié |')
    w('|---|---|---|---|---|---|---|')
    for k in range(2, 7):
        o = ex[(5, k)]
        w('| %d | %s | %s | %s | %s | %s | %s |' % (k, fmt(o['p025']), PUB_P025[k], fmt(o['p01'], 3), PUB_P01[k], fmt(o['ED'], 3), PUB_ED[k]))

    # calibration
    w('\n## Calibration du proxy Q (n = 5 et 6)\n')
    w('| n | k | gardés | p_0,1 Q [IC 95 %] | p_0,1 exact | écart | p_0,25 Q | exact | p_z Q | exact | E[D] Q | exact | ρ̂ p_0,1 | ρ̂ p_0,25 | part C = k parmi gardés |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    maxgap = {}
    for n in (5, 6):
        for k in range(2, 13):
            if (n, k) not in q:
                continue
            d = q[(n, k)]
            o = observables(d['hist_irr'], d['t'])
            m = d['n_irr']
            x = round(o['p01'] * m)
            lo, hi = wilson(x, m)
            rho = observables(d['hist_exact'], d['t']) if d['n_exact'] else None
            Cg = d['C_exact_gardes']
            part = Cg.get(str(k), 0) / max(1, sum(Cg.values()))
            e = ex.get((n, k))
            if e:
                gap = o['p01'] - e['p01']
                maxgap[n] = max(maxgap.get(n, 0), abs(gap))
            w('| %d | %d | %d | %s [%s ; %s] | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                n, k, m, fmt(o['p01']), fmt(lo, 3), fmt(hi, 3), fmt(e['p01']) if e else '—', ('%+.4f' % gap) if e else '—',
                fmt(o['p025']), fmt(e['p025']) if e else '—', fmt(o['pz']), fmt(e['pz']) if e else '—',
                fmt(o['ED']), fmt(e['ED']) if e else '—',
                fmt(rho['p01']) if rho else '—', fmt(rho['p025']) if rho else '—', fmt(part, 3)))
    w('\nÉcart maximal |p_Q − p_exact| sur p_0,1 aux niveaux communs : ' + ', '.join('n = %d : %.4f' % (n, g) for n, g in sorted(maxgap.items())))

    # point de rupture 1 : rho - nu sur p_0,25
    w('\n## ρ − ν sur p_0,25 (point de rupture 1 de C)\n')
    w('| n | k | ν⁼ₖ exact | ρ̂ₖ (chaîne, filtre exact) | échantillons ρ̂ | ρ − ν | publié (n = 5) |')
    w('|---|---|---|---|---|---|---|')
    for n in (4, 5, 6):
        for k in range(2, 9):
            d = q.get((n, k))
            if not d or not d['n_exact']:
                continue
            r = observables(d['hist_exact'], d['t'])
            e = ex[(n, k)]
            pub = ('%+.3f' % (PUB_RHO_P025[k] - PUB_P025[k])) if n == 5 and k in PUB_RHO_P025 else '—'
            w('| %d | %d | %s | %s | %d | %+.4f | %s |' % (n, k, fmt(e['p025']), fmt(r['p025']), d['n_exact'], r['p025'] - e['p025'], pub))

    # n = 7 à 10
    w('\n## Proxy Q, n = 7 à 10\n')
    kstar, kstar_z = {}, {}
    for n in (7, 8, 9, 10):
        ks = sorted(k for (nn, k) in q if nn == n)
        if not ks:
            continue
        u = uniforme(n * (n - 1) * (n - 2) // 6)
        w('\n### n = %d (uniforme : p_0,1 = %s, p_z = %s)\n' % (n, fmt(u['p01']), fmt(u['pz'])))
        w('| k | tirages | gardés | p_0,1 [IC 95 %] | é.-t. lots | p_0,25 | p_z [IC 95 %] | E[D] | p_0,1 tous circuits irredondants | s |')
        w('|---|---|---|---|---|---|---|---|---|---|')
        for k in ks:
            d = q[(n, k)]
            o = observables(d['hist_irr'], d['t']) if d['n_irr'] else None
            a = observables(d['hist_tous'], d['t'])
            m = d['n_irr']
            if not o:
                w('| %d | %d | 0 | — | — | — | — | — | %s | %.1f |' % (k, d['n_tous'], fmt(a['p01']), d['secondes']))
                continue
            lo, hi = wilson(round(o['p01'] * m), m)
            zl, zh = wilson(round(o['pz'] * m), m)
            se = batch_se(d['par_fil'], 0, 1)
            w('| %d | %d | %d | %s [%s ; %s] | %s | %s | %s [%s ; %s] | %s | %s | %.1f |' % (
                k, d['n_tous'], m, fmt(o['p01']), fmt(lo, 3), fmt(hi, 3), fmt(se, 3), fmt(o['p025']),
                fmt(o['pz']), fmt(zl, 3), fmt(zh, 3), fmt(o['ED']), fmt(a['p01']), d['secondes']))
            if n not in kstar and o['p01'] <= 0.5:
                kstar[n] = (k, lo, hi)
            if n not in kstar_z and o['pz'] <= 0.5:
                kstar_z[n] = k
        if n not in kstar:
            kstar[n] = None
    w('\n## k*(n)\n')
    for n in (7, 8, 9, 10):
        if n in kstar:
            w('- n = %d : k* = %s ; k*_z = %s' % (n, kstar[n][0] if kstar[n] else 'non atteint (p_0,1 > ½ sur toute la grille)', kstar_z.get(n, 'non atteint')))
    print('\n'.join(out))
    json.dump({'kstar': {n: (v[0] if v else None) for n, v in kstar.items()}, 'kstar_z': kstar_z},
              open(os.path.join(S, 'kstar.json'), 'w'))


if __name__ == '__main__':
    main()
