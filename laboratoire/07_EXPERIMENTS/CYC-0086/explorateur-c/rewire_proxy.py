#!/usr/bin/env python3
"""Proxy grand n du brassage : circuits aléatoires (modèle C : toutes les
portes servent autant que possible), dix types. Pour chaque circuit :
part des (v, θ) de type « ET » avec δ ≠ 0 (sortie / internes), dim D(Γ),
et densité de F sur S3(0) avant/après recâblage de la sortie.
Ce n'est pas le tirage de référence (circuits minimaux de F ~ ν=)."""
import sys, random, math
from bias_proxy import setup, gate, TYPES
XOR_T = {6, 9}

def main():
    n = int(sys.argv[1]); reps = int(sys.argv[2]); ks = [int(x) for x in sys.argv[3].split(',')]
    rng = random.Random(8686)
    N, FULL, xs, s2, s3 = setup(n)
    M = []
    for i in range(n):
        m = 0
        for x in range(N):
            if not (x >> i) & 1: m |= 1 << x
        M.append(m)
    m23 = s2 | s3
    def prof(f):
        for i in range(n):
            f ^= (f & M[i]) << (1 << i)
        return f & m23
    def evalc(gs):
        vals = list(xs)
        for (a, b, t) in gs: vals.append(gate(t, vals[a], vals[b], FULL))
        return vals[-1]
    pt = math.comb(n, 2) + math.comb(n, 3)
    print(f"n={n}, p+t={pt}")
    for k in ks:
        dims = []; pout = []; pint = []; outbias_keep = 0; outcases = 0
        for _ in range(reps):
            gs = []; unread = []; W = n
            for i in range(k):
                if len(unread) >= 2: a, b = rng.sample(unread, 2)
                elif len(unread) == 1:
                    a = unread[0]; b = rng.choice([x for x in range(W) if x != a])
                else: a, b = rng.sample(range(W), 2)
                for z in (a, b):
                    if z in unread: unread.remove(z)
                unread.append(W); W += 1
                gs.append((min(a, b), max(a, b), rng.choice(TYPES)))
            F = evalc(gs); pF = prof(F)
            basis = []; 
            for g, (a, b, t) in enumerate(gs):
                if t in XOR_T: continue
                cnt = 0
                for th in range(1, 8):
                    al, be, ga = th >> 2 & 1, th >> 1 & 1, th & 1
                    t2 = 0
                    for y in (0, 1):
                        for z in (0, 1):
                            t2 |= (((t >> (2 * (y ^ al) + (z ^ be))) & 1) ^ ga) << (2 * y + z)
                    g2 = list(gs); g2[g] = (a, b, t2)
                    F2 = evalc(g2); d = pF ^ prof(F2)
                    if d: cnt += 1
                    v = d
                    for bb in basis: v = min(v, v ^ bb)
                    if v: basis.append(v)
                    if g == k - 1:
                        outcases += 1
                        d0 = abs(bin(F & s3).count('1') / math.comb(n, 3) - .5)
                        d1 = abs(bin(F2 & s3).count('1') / math.comb(n, 3) - .5)
                        if (d0 >= .1) == (d1 >= .1): outbias_keep += 1
                (pout if g == k - 1 else pint).append(cnt / 7)
            dims.append(len(basis))
        dims.sort()
        print(f"k={k:4d}  P(δ≠0) sortie {sum(pout)/max(1,len(pout)):.3f}  internes {sum(pint)/max(1,len(pint)):.3f}  "
              f"dim D : min {dims[0]} méd {dims[len(dims)//2]} max {dims[-1]}  P(dim=p+t)={sum(1 for d in dims if d==pt)/reps:.2f}  "
              f"recâblage de sortie qui garde la classe « |S3-1/2|>=0.1 » : {outbias_keep/max(1,outcases):.3f}", flush=True)
main()
