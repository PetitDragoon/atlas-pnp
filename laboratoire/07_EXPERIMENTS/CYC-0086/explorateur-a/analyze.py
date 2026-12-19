#!/usr/bin/env python3
"""CYC-0086 A : controles finis sur les tables de enum_min.py.
- divisibilite r(F) par 2^(k-1) (action libre des polarites internes) ;
- Lambda_k = TV(nu=_k, rho_k), Var log r, CV, min, max, et Lambda pour la convention
  des programmes ordonnes (poids sum_Gamma e(Gamma)) ;
- tranche de lecture unique : r(F) = 2^(k-1) prod (2b-3)!! ;
- recablage : P(delta != 0) sous le tirage de reference, sortie / internes,
  theta = (0,0,1) aux portes internes ; loi de dim D(Gamma) ; part des recablages qui
  restent minimaux.
"""
import sys, pickle, math, itertools
from fractions import Fraction
from collections import Counter, defaultdict
sys.path.insert(0, '.')
from enum_min import setup, apply, TYPES

def profile_fn(n):
    N = 1 << n
    Ss = [S for S in range(N) if bin(S).count('1') in (2, 3)]
    subs = {S: [T for T in range(N) if T & S == T] for S in Ss}
    def pi(F):
        v = 0
        for idx, S in enumerate(Ss):
            b = 0
            for T in subs[S]:
                b ^= (F >> T) & 1
            if b:
                v |= 1 << idx
        return v
    return pi, len(Ss)

def rank_gf2(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)

def essential(F, n, xs):
    N = 1 << n
    ess = []
    for i in range(n):
        # F depend de x_i ?
        sh = 1 << i
        dep = False
        for p in range(N):
            if not (p >> i) & 1:
                if ((F >> p) & 1) != ((F >> (p | sh)) & 1):
                    dep = True; break
        if dep: ess.append(i)
    return ess

def dfact(b):  # (2b-3)!!
    r = 1
    for j in range(2 * b - 3, 0, -2):
        r *= j
    return r

def restrict_table(F, n, vars_, assign):
    """table de F en fonction des variables vars_ (liste), autres variables fixees par assign (dict)."""
    out = 0
    for idx in range(1 << len(vars_)):
        p = 0
        for j, v in enumerate(vars_):
            if (idx >> j) & 1: p |= 1 << v
        for v, b in assign.items():
            if b: p |= 1 << v
        if (F >> p) & 1: out |= 1 << idx
    return out

def top_splits(F, n, V):
    """bipartitions {A,B} de V telles que F = phi(g(x_A), h(x_B)), phi binaire non degeneree."""
    res = []
    V = list(V)
    first = V[0]
    rest = V[1:]
    for mask in range(0, 1 << len(rest)):
        A = [first] + [rest[j] for j in range(len(rest)) if (mask >> j) & 1]
        B = [v for v in V if v not in A]
        if not B: continue
        # sous-fonctions en x_A pour chaque valeur de x_B
        subsA = set()
        for bidx in range(1 << len(B)):
            assign = {B[j]: (bidx >> j) & 1 for j in range(len(B))}
            subsA.add(restrict_table(F, n, A, assign))
        fullA = (1 << (1 << len(A))) - 1
        nonconst = {s for s in subsA if s not in (0, fullA)}
        # decomposable ssi les sous-fonctions non constantes sont dans {g, non g}
        if len(nonconst) == 0: continue
        g = min(nonconst)
        if not nonconst <= {g, g ^ fullA}: continue
        subsB = set()
        for aidx in range(1 << len(A)):
            assign = {A[j]: (aidx >> j) & 1 for j in range(len(A))}
            subsB.add(restrict_table(F, n, B, assign))
        fullB = (1 << (1 << len(B))) - 1
        nonconstB = {s for s in subsB if s not in (0, fullB)}
        if not nonconstB: continue
        h = min(nonconstB)
        if not nonconstB <= {h, h ^ fullB}: continue
        res.append((A, B))
    return res

def s_recursive(F, n, V, memo):
    key = (F, tuple(V))
    if key in memo: return memo[key]
    if len(V) == 1:
        return 1
    tot = 0
    for A, B in top_splits(F, n, V):
        # g_A : une sous-fonction non constante en x_A, plongee comme fonction de n variables
        gA = subfn(F, n, A, B); gB = subfn(F, n, B, A)
        tot += s_recursive(gA, n, A, memo) * s_recursive(gB, n, B, memo)
    memo[key] = tot
    return tot

def subfn(F, n, A, B):
    """une restriction non constante de F en x_A (x_B fixe), vue comme fonction de n variables."""
    N = 1 << n
    for bidx in range(1 << len(B)):
        assign = {B[j]: (bidx >> j) & 1 for j in range(len(B))}
        G = 0
        for p in range(N):
            q = p
            for v, b in assign.items():
                q = (q | (1 << v)) if b else (q & ~(1 << v))
            if (F >> q) & 1: G |= 1 << p
        # G ne depend que de A
        if G != 0 and G != (1 << N) - 1:
            return G
    raise ValueError

def blocks_product(F, n, V):
    """prod (2b-3)!! sur la decomposition canonique en blocs (composantes XOR / facteurs ET)."""
    if len(V) == 1: return 1, []
    N = 1 << n
    sp = top_splits(F, n, V)
    # nature : XOR si F = g + h le long d'une coupure
    # blocs = classes d'equivalence les plus fines compatibles avec toutes les coupures
    # (les coupures sont exactement les bipartitions des blocs)
    Vs = list(V)
    # deux variables sont dans le meme bloc ssi aucune coupure ne les separe
    parent = {v: v for v in Vs}
    def find(v):
        while parent[v] != v: v = parent[v]
        return v
    for i in Vs:
        for j in Vs:
            if i < j and all((i in A) == (j in A) for A, B in sp):
                parent[find(i)] = find(j)
    groups = defaultdict(list)
    for v in Vs: groups[find(v)].append(v)
    blocks = list(groups.values())
    b = len(blocks)
    # controle : nombre de coupures = 2^(b-1) - 1
    assert len(sp) == 2 ** (b - 1) - 1, (len(sp), b)
    val = dfact(b)
    arities = [b]
    for Bk in blocks:
        if len(Bk) > 1:
            rest = [v for v in Vs if v not in Bk]
            g = subfn(F, n, Bk, rest)
            v2, ar2 = blocks_product(g, n, Bk)
            val *= v2; arities += ar2
    return val, arities

def lambda_stats(rs):
    N = len(rs)
    rbar = Fraction(sum(rs), N)
    lam = sum(max(Fraction(0), 1 - Fraction(r) / rbar) for r in rs) / N
    logs = [math.log(r) for r in rs]
    mu = sum(logs) / N
    var = sum((l - mu) ** 2 for l in logs) / N
    m1 = sum(rs) / N
    sd = math.sqrt(sum((r - m1) ** 2 for r in rs) / N)
    return dict(N=N, min=min(rs), max=max(rs), mean=float(rbar), cv=sd / m1, Lambda=float(lam), varlog=var)

def linext(prog, n):
    """nombre d'extensions lineaires du DAG des portes."""
    k = len(prog)
    preds = [set() for _ in range(k)]
    for i, (t, u, w) in enumerate(prog):
        for x in (u, w):
            if x >= n: preds[i].add(x - n)
    from functools import lru_cache
    @lru_cache(None)
    def cnt(mask):
        if mask == (1 << k) - 1: return 1
        tot = 0
        for i in range(k):
            if not (mask >> i) & 1 and all((mask >> p) & 1 for p in preds[i]):
                tot += cnt(mask | (1 << i))
        return tot
    return cnt(0)

def run(path):
    D = pickle.load(open(path, 'rb'))
    n, res = D['n'], D['res']
    N, FULL, xs = setup(n)
    pi, d = profile_fn(n)
    Eall = set()  # toutes les fonctions de complexite <= k
    Eall |= {0, FULL} | set(xs) | {x ^ FULL for x in xs}
    for k in sorted(res):
        Eall |= set(res[k].keys())
    Cof = {}
    for k in sorted(res):
        for F in res[k]: Cof[F] = k
    for k in sorted(res):
        if k < 2: continue
        R = res[k]
        rs = [len(v) for v in R.values()]
        div = all(r % (2 ** (k - 1)) == 0 for r in rs)
        st = lambda_stats(rs)
        st_s = lambda_stats([r // 2 ** (k - 1) for r in rs])
        # convention programmes ordonnes
        rp = [sum(linext(p, n) for p in R[F]) for F in R]
        st_p = lambda_stats(rp)
        print(f"\n== n={n} k={k} (p+t={d}) ==")
        print(f" r divisible par 2^(k-1) : {div}")
        print(f" loi de r : {st}")
        print(f" loi de s=r/2^(k-1) : min={st_s['min']} max={st_s['max']} Lambda={st_s['Lambda']:.6f}")
        print(f" convention programmes ordonnes : Lambda'={st_p['Lambda']:.6f} varlog={st_p['varlog']:.4f}")
        # tranche de lecture unique
        if k + 1 <= n:
            memo = {}
            nro = 0; bad = 0; badrec = 0
            for F, progs in R.items():
                ess = essential(F, n, xs)
                if len(ess) == k + 1:
                    nro += 1
                    val, ar = blocks_product(F, n, ess)
                    srec = s_recursive(F, n, ess, memo)
                    if len(progs) != 2 ** (k - 1) * val: bad += 1
                    if len(progs) != 2 ** (k - 1) * srec: badrec += 1
            print(f" tranche k+1 variables essentielles : {nro} fonctions ({nro/len(R):.4f} de E=k) ; ecarts a la formule produit : {bad} ; a la recurrence : {badrec}")
        # recablage
        tot = Fraction(0); tot_out = Fraction(0); tot_int = Fraction(0)
        p_out = Fraction(0); p_int = Fraction(0)
        int001_nz = 0; int001_all = 0
        stay = 0; allrw = 0
        dimD = Counter(); dimD_out = Counter()
        wF = Fraction(1, len(R))
        for F, progs in R.items():
            pF = pi(F)
            wG = wF / len(progs)
            for prog in progs:
                # fonctions des portes
                wires = list(xs)
                for (t, u, w) in prog:
                    wires.append(apply(t, wires[u], wires[w], FULL))
                ets = [i for i, (t, u, w) in enumerate(prog) if t[0] == 'E']
                deltas = []; deltas_out = []
                if not ets:
                    dimD[0] += 1; dimD_out[0] += 1
                    continue
                wv = wG / len(ets)
                for i in ets:
                    t, u, w = prog[i]
                    isout = (i == len(prog) - 1)
                    for th in range(1, 8):
                        al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
                        t2 = ('E', t[1] ^ al, t[2] ^ be, t[3] ^ ga)
                        ww = list(wires[:n + i])
                        ww.append(apply(t2, ww[u], ww[w], FULL))
                        for (tt, uu, w3) in prog[i + 1:]:
                            ww.append(apply(tt, ww[uu], ww[w3], FULL))
                        F2 = ww[-1]
                        dl = pF ^ pi(F2)
                        deltas.append(dl)
                        if isout: deltas_out.append(dl)
                        allrw += 1
                        if F2 not in Eall or Cof.get(F2, -1) == k:
                            # F2 de complexite k exactement (ou > kmax : impossible ici, taille k)
                            stay += (F2 not in Eall) or Cof.get(F2) == k
                        nz = dl != 0
                        tot += wv / 7 * nz
                        if isout:
                            tot_out += wv / 7 * nz; p_out += wv / 7
                        else:
                            tot_int += wv / 7 * nz; p_int += wv / 7
                            if th == 1:
                                int001_all += 1; int001_nz += nz
                dimD[rank_gf2(deltas)] += 1
                dimD_out[rank_gf2(deltas_out)] += 1
        print(f" P(delta!=0) tirage de reference : {float(tot):.4f} ; sachant sortie : {float(tot_out/p_out):.4f} ; sachant interne : {float(tot_int/p_int) if p_int else float('nan'):.4f} (poids sortie {float(p_out):.3f})")
        print(f" theta=(0,0,1) aux portes internes : delta!=0 dans {int001_nz}/{int001_all} cas (non ponderes)")
        print(f" recablages restant de complexite k : {stay}/{allrw}")
        print(f" loi de dim D(Gamma) (classes, non ponderee) : {sorted(dimD.items())} ; sortie seule : {sorted(dimD_out.items())}")

if __name__ == '__main__':
    for p in sys.argv[1:]:
        run(p)
