"""Restitution : adaptatif contre non adaptatif (prior symétrique, Z invariant par translation)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from itertools import product, combinations
from semirings import *
from temoins import canon_partition, optimal_error


def nonadaptive_error(parts, V, q):
    N = len(V)
    keys = ['bot'] + V

    def joint(T):
        sig = {k: tuple(next(i for i, B in enumerate(P) if k in B) for P in T) for k in keys}
        g = {}
        for k in keys:
            g.setdefault(sig[k], []).append(k)
        return list(g.values())
    joints = [joint(T) for T in product(parts, repeat=q)]
    # pour chaque partition jointe, la meilleure réponse par bloc donne une ligne a + b p
    lines = set()
    for J in joints:
        a, b = Fr(0), Fr(0)
        for Bk in J:
            if 'bot' in Bk and len(Bk) == 1:
                b += 1
            elif 'bot' in Bk:
                lines_opts = None
            # traité ci-dessous
        # deux variantes : bloc passif répond bot ou un indice
        for choose_bot in (True, False):
            a, b, ok = Fr(0), Fr(0), True
            for Bk in J:
                if 'bot' in Bk:
                    if choose_bot:
                        b += 1
                    elif len(Bk) > 1:
                        a += Fr(1, N); b -= Fr(1, N)
                    else:
                        b += 1
                else:
                    a += Fr(1, N); b -= Fr(1, N)
            lines.add((a, b))
    lines = list(lines)
    cands = {Fr(0), Fr(1)}
    for (a1, b1), (a2, b2) in combinations(lines, 2):
        if b1 != b2:
            p = (a2 - a1) / (b1 - b2)
            if 0 <= p <= 1:
                cands.add(p)
    pstar = min(cands, key=lambda p: max(a + b * p for a, b in lines))
    return 1 - max(a + b * pstar for a, b in lines)


def translate(z, n, t):
    z = list(z)
    for i in range(n):
        if t[i]:
            z[2 * i], z[2 * i + 1] = z[2 * i + 1], z[2 * i]
    return tuple(z)


if __name__ == '__main__':
    for mk in ALL:
        S = mk()
        for n in (1, 2):
            V = indices(n)
            parts = list({canon_partition(partition(S, n, z), V) for z in product(S.E, repeat=2 * n)})
            row = []
            for q in (1, 2, 3):
                ea, _ = optimal_error(parts, V, q, 'res')
                en = nonadaptive_error(parts, V, q)
                row.append((q, ea, en))
            print(S.name, "n=", n, "restitution (q, adaptatif, non adaptatif):", row)
    # Z restreint dans Pi3, n=2 : translatés du point à paire confondue + points cohérents
    S = Pi3(); n = 2; V = indices(n)
    e, z0, o = frozenset(), frozenset([0]), frozenset([1])
    zpair = (e, z0, z0, o)
    print("D(zpair) =", D_of(S, n, zpair), "valeurs:", {k: sorted(v) for k, v in partition(S, n, zpair).items()})
    one, zero = S.one, S.zero
    coh = lambda w: tuple(one if w[i] == c else zero for i in range(n) for c in (0, 1))
    Z = {translate(zpair, n, t) for t in V} | {coh(w) for w in V}
    parts = list({canon_partition(partition(S, n, z), V) for z in Z})
    for q in (1, 2, 3):
        print(f"  Z restreint, q={q}: adaptatif {optimal_error(parts, V, q, 'res')[0]}, non adaptatif {nonadaptive_error(parts, V, q)}")
    Z2 = {translate(zpair, n, t) for t in V}
    parts2 = list({canon_partition(partition(S, n, z), V) for z in Z2})
    for q in (1, 2, 3):
        print(f"  Z = translatés de zpair seuls, q={q}: adaptatif {optimal_error(parts2, V, q, 'res')[0]}, non adaptatif {nonadaptive_error(parts2, V, q)}, décision {optimal_error(parts2, V, q, 'dec')[0]}")
