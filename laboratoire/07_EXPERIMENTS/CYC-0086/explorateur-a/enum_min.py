#!/usr/bin/env python3
"""CYC-0086 explorateur A : enumeration exacte des circuits minimaux (classes) pour n petit.

Modele de l'enonce : portes de B2 ; par la remarque de l'enonce, les portes d'un circuit
minimal (F non constante, non litterale, F != non x_i) sont de l'un des 10 types
non degeneres et lisent deux fils distincts non constants. Elagage par conditions
necessaires de minimalite : fonctions de portes distinctes, ni litterales ni constantes,
deux a deux non complementaires ; toute porte non sortie est lue.
Une classe est identifiee par l'ensemble des triplets (fonction de la porte, fils, type
oriente) : valable car les portes d'un circuit minimal calculent des fonctions distinctes.
Usage : enum_min.py n kmax  -> ecrit un pickle avec, pour chaque k, {F: [classes]}.
"""
import sys, pickle, itertools

def types():
    T = []
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                T.append(('E', a, b, c))
    T.append(('X', 0, 0, 0)); T.append(('X', 0, 0, 1))
    return T
TYPES = types()

def apply(t, y, z, FULL):
    kind, a, b, c = t
    if kind == 'E':
        r = (y ^ (FULL if a else 0)) & (z ^ (FULL if b else 0))
    else:
        r = y ^ z
    return r ^ (FULL if c else 0)

def transpose(t):
    kind, a, b, c = t
    return (kind, b, a, c) if kind == 'E' else t

def setup(n):
    N = 1 << n
    FULL = (1 << N) - 1
    xs = []
    for i in range(n):
        m = 0
        for p in range(N):
            if (p >> i) & 1:
                m |= 1 << p
        xs.append(m)
    return N, FULL, xs

def enumerate_min(n, kmax):
    N, FULL, xs = setup(n)
    base_forbid = {0, FULL} | set(xs) | {x ^ FULL for x in xs}
    Eprev = {0, FULL} | set(xs)          # C = 0
    Eprev |= {x ^ FULL for x in xs}      # C(non x_i) = 1 (traite a part)
    results = {}
    for k in range(1, kmax + 1):
        classes = {}   # F -> set of keys
        reps = {}      # key -> program (liste de (type, u, w)) ; fils en indices
        wires = list(xs)
        used = []
        prog = []
        forbid = set(base_forbid)
        def rec(i):
            # i = nombre de portes deja posees
            nw = len(wires)
            last = (i == k - 1)
            for u in range(nw):
                fu = wires[u]
                for w in range(u + 1, nw):
                    fw = wires[w]
                    for t in TYPES:
                        g = apply(t, fu, fw, FULL)
                        if g in forbid:
                            continue
                        # marquer lus
                        bu = u - n; bw = w - n
                        old_u = used[bu] if bu >= 0 else None
                        old_w = used[bw] if bw >= 0 else None
                        if bu >= 0: used[bu] = True
                        if bw >= 0: used[bw] = True
                        unused = used.count(False)
                        ok = True
                        if last:
                            ok = (unused == 0)
                        else:
                            # portes restantes apres celle-ci : k - i - 1, dont la derniere ;
                            # la nouvelle porte g n'est pas encore lue
                            ok = (unused + 1 <= 2 * (k - i - 1))
                        if ok:
                            prog.append((t, u, w))
                            if last:
                                if g not in Eprev:
                                    key = []
                                    for (tt, uu, ww), gg in zip(prog, wires[n:] + [g]):
                                        a1, a2 = wires[uu], wires[ww]
                                        if a1 > a2:
                                            a1, a2, tt = a2, a1, transpose(tt)
                                        key.append((gg, a1, a2, tt))
                                    key = frozenset(key)
                                    s = classes.setdefault(g, set())
                                    if key not in s:
                                        s.add(key)
                                        reps[key] = list(prog)
                            else:
                                wires.append(g); used.append(False)
                                forbid.add(g); forbid.add(g ^ FULL)
                                rec(i + 1)
                                forbid.discard(g); forbid.discard(g ^ FULL)
                                wires.pop(); used.pop()
                            prog.pop()
                        if bu >= 0: used[bu] = old_u
                        if bw >= 0: used[bw] = old_w
        rec(0)
        results[k] = {F: [reps[key] for key in keys] for F, keys in classes.items()}
        Eprev |= set(classes.keys())
        print(f"n={n} k={k}: |E=k|={len(classes)}  sum r={sum(len(v) for v in classes.values())}  |E<=k|={len(Eprev)}", flush=True)
    return results

if __name__ == '__main__':
    n = int(sys.argv[1]); kmax = int(sys.argv[2])
    res = enumerate_min(n, kmax)
    with open(sys.argv[3] if len(sys.argv) > 3 else f'min_n{n}_k{kmax}.pkl', 'wb') as f:
        pickle.dump({'n': n, 'kmax': kmax, 'res': res}, f)
