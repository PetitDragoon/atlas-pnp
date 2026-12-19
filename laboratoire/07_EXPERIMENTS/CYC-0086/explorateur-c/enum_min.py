#!/usr/bin/env python3
"""Exploration C, CYC-0086 : énumération exacte des circuits minimaux (base B2,
dix types non dégénérés), comptage de r(F), statistiques de Λ, de log r, du
recâblage des portes « ET » et de dim D(Γ).

Méthode : un circuit minimal a des portes de fonctions deux à deux distinctes,
différentes des entrées, de leurs négations et des constantes, et ne contient
jamais g et ¬g ; c'est un DAG dont chaque nœud est (fonction, paire de fils,
type). On énumère ces DAG par augmentation canonique : le dernier nœud ajouté
doit être le puits de plus grande table de vérité. Chaque classe de circuit
(renumérotation + échange des fils avec transposition du type) est produite
exactement une fois. Élagage : au niveau j d'une cible K, au plus K-j+1 puits.

Usage : python3 enum_min.py n Kmax
"""
import sys, math
from collections import defaultdict
from itertools import combinations

TYPES = [1, 2, 4, 6, 7, 8, 9, 11, 13, 14]   # tables 4 bits, indice 2y+z
XOR_T = {6, 9}
AND_T = [t for t in TYPES if t not in XOR_T]


def setup(n):
    N = 1 << n
    FULL = (1 << N) - 1
    xs = []
    for i in range(n):
        v = 0
        for x in range(N):
            if (x >> i) & 1:
                v |= 1 << x
        xs.append(v)
    return N, FULL, xs


def gate_val(t, u, w, FULL):
    nu, nw = FULL & ~u, FULL & ~w
    f = 0
    if t & 1: f |= nu & nw
    if t & 2: f |= nu & w
    if t & 4: f |= u & nw
    if t & 8: f |= u & w
    return f


def anf(f, n):
    N = 1 << n
    a = [(f >> x) & 1 for x in range(N)]
    for i in range(n):
        b = 1 << i
        for x in range(N):
            if x & b:
                a[x] ^= a[x ^ b]
    return a


def profile_fn(n):
    idx = [S for S in range(1 << n) if bin(S).count('1') in (2, 3)]
    def prof(f):
        a = anf(f, n)
        v = 0
        for k, S in enumerate(idx):
            if a[S]:
                v |= 1 << k
        return v
    return prof, len(idx)


def rank_gf2(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def evaluate(gates, xs, FULL):
    """gates: liste (i, j, t) d'indices de fils ; renvoie toutes les valeurs."""
    vals = list(xs)
    for (i, j, t) in gates:
        vals.append(gate_val(t, vals[i], vals[j], FULL))
    return vals


def run(n, Kmax, want_rewire=True, verbose=True):
    N, FULL, xs = setup(n)
    prof, dimP = profile_fn(n)
    forbidden_base = set(xs) | {FULL & ~x for x in xs} | {0, FULL}
    known = {}            # F -> C(F)
    for x in xs:
        known[x] = 0
    known[0] = 0; known[FULL] = 0
    for x in xs:
        known[FULL & ~x] = 1
    results = {}
    for K in range(1, Kmax + 1):
        if len(known) == 1 << N:
            break
        rcount = defaultdict(int)
        # rewiring accumulators per F: sum over Γ of mean_{v,θ} 1[δ≠0] (output / internal)
        rew = defaultdict(lambda: [0.0, 0, 0.0, 0, 0.0])  # [sum_all, nΓ_with_and, sum_out, nΓ_outAND, sum_int]
        rew_int_n = defaultdict(int)
        dimD = defaultdict(lambda: defaultdict(int))  # F -> dim -> count Γ
        vals = list(xs)
        funcs = set()
        reads = []       # read count per gate index (0..j-1)
        gates = []       # (i, j, t)
        sinks = set()    # gate indices that are sinks

        def finish():
            F = vals[-1]
            if F in known and known[F] < K:
                return
            rcount[F] += 1
            if not want_rewire:
                return
            pF = prof(F)
            k = len(gates)
            and_idx = [g for g in range(k) if gates[g][2] not in XOR_T]
            deltas = []
            tot = 0.0; tout = None; tint = []
            for g in and_idx:
                i, j, t = gates[g]
                cnt = 0
                for th in range(1, 8):
                    al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
                    # t'(y,z) = t(y^al, z^be) ^ ga
                    t2 = 0
                    for y in (0, 1):
                        for z in (0, 1):
                            bit = (t >> (2 * (y ^ al) + (z ^ be))) & 1
                            t2 |= (bit ^ ga) << (2 * y + z)
                    g2 = list(gates); g2[g] = (i, j, t2)
                    F2 = evaluate(g2, xs, FULL)[-1]
                    d = pF ^ prof(F2)
                    deltas.append(d)
                    if d:
                        cnt += 1
                frac = cnt / 7.0
                if g == k - 1:
                    tout = frac
                else:
                    tint.append(frac)
            acc = rew[F]
            if and_idx:
                allf = ([tout] if tout is not None else []) + tint
                acc[0] += sum(allf) / len(allf)
                acc[1] += 1
            if tout is not None:
                acc[2] += tout; acc[3] += 1
            if tint:
                acc[4] += sum(tint) / len(tint); rew_int_n[F] += 1
            dimD[F][rank_gf2(deltas)] += 1

        def dfs(j):
            # j = number of gates already placed
            if j == K:
                if len(sinks) == 1:
                    finish()
                return
            nw = n + j
            maxs = K - j  # after adding, sinks must be <= K-(j+1)+1 = K-j
            ns = len(sinks)
            for a in range(nw):
                for b in range(a + 1, nw):
                    # sinks after adding: ns - (#sinks among a,b) + 1
                    read_s = (1 if (a >= n and (a - n) in sinks) else 0) + (1 if (b >= n and (b - n) in sinks) else 0)
                    if ns - read_s + 1 > maxs:
                        continue
                    u, w = vals[a], vals[b]
                    # canonical: new f must exceed every remaining sink
                    rem = [vals[n + s] for s in sinks if s != a - n and s != b - n]
                    mrem = max(rem) if rem else -1
                    seen_t = None
                    for t in TYPES:
                        f = gate_val(t, u, w, FULL)
                        if f <= mrem:
                            continue
                        if f in forbidden_base or f in funcs or (FULL & ~f) in funcs:
                            continue
                        # place
                        gates.append((a, b, t)); vals.append(f); funcs.add(f)
                        removed = []
                        for s in (a - n, b - n):
                            if s >= 0 and s in sinks:
                                sinks.discard(s); removed.append(s)
                        sinks.add(j)
                        dfs(j + 1)
                        sinks.discard(j)
                        for s in removed:
                            sinks.add(s)
                        funcs.discard(f); vals.pop(); gates.pop()

        dfs(0)
        newF = [F for F in rcount if F not in known or known[F] == K]
        for F in rcount:
            if F not in known:
                known[F] = K
        rs = [rcount[F] for F in rcount]
        if not rs:
            results[K] = None
            if verbose:
                print(f"n={n} K={K}: aucune fonction nouvelle", flush=True)
            continue
        M = len(rs)
        mean = sum(rs) / M
        var = sum((r - mean) ** 2 for r in rs) / M
        lam = 0.5 * sum(abs(r / mean - 1) for r in rs) / M
        lr = [math.log(r) for r in rs]
        ml = sum(lr) / M
        vl = sum((x - ml) ** 2 for x in lr) / M
        pow2 = all(r % (1 << (K - 1)) == 0 for r in rs)
        res = dict(n=n, K=K, nF=M, rmin=min(rs), rmax=max(rs), mean=mean,
                   cv=math.sqrt(var) / mean, Lambda=lam, varlog=vl,
                   div2=pow2, nCirc=sum(rs))
        if want_rewire:
            # reference draw: F uniform, Γ uniform in R(F), v uniform AND gate, θ uniform
            pall = 0.0; pout_num = 0.0; pout_den = 0.0; pint_num = 0.0; pint_den = 0.0
            nFand = 0
            for F in rcount:
                acc = rew[F]
                if acc[1]:
                    pall += acc[0] / rcount[F]; nFand += 1
                # for output / internal: average over Γ that have such gates, F uniform
                if acc[3]:
                    pout_num += acc[2] / acc[3]; pout_den += 1
                if rew_int_n[F]:
                    pint_num += acc[4] / rew_int_n[F]; pint_den += 1
            res['P_delta_ne0'] = pall / nFand if nFand else None
            res['P_out'] = pout_num / pout_den if pout_den else None
            res['P_int'] = pint_num / pint_den if pint_den else None
            dd = defaultdict(float)
            for F in rcount:
                for d, c in dimD[F].items():
                    dd[d] += c / rcount[F] / M
            res['dimD'] = dict(sorted(dd.items()))
            res['p_plus_t'] = dimP
        res['r'] = dict(rcount)
        results[K] = res
        if verbose:
            print(res, flush=True)
    return results, known


if __name__ == '__main__':
    n = int(sys.argv[1]); Kmax = int(sys.argv[2])
    rw = (len(sys.argv) < 4 or sys.argv[3] != 'norew')
    run(n, Kmax, want_rewire=rw)
