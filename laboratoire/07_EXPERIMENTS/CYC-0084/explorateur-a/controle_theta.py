#!/usr/bin/env python3
"""CYC-0084, explorateur A. Bibliotheque standard seulement.

Partie 1 : enumeration exacte des E_j (fonctions distinctes calculables avec au plus j
portes B2, constantes et sortie sur un fil gratuites) pour n = 2, 3 (tous les j) et
n = 4 (j <= 4), puis controles :
  - lemme A   : E_j xor e_x contenu dans E_{j+n} ;
  - lemme I   : e(S) <= (|S|/2) log2 |S| pour S = E_j (aretes internes du cube) ;
  - prop. 1   : N |E_{j-n}| <= |E_j| log2 |E_j| ;
  - comptages : log2 |E_j| <= (2j+1) log2(n+2+j) + 4j  et version divisee par j!.
Partie 2 : table exacte (entiers) des premiers n admissibles et des majorants.
"""
import itertools, math, sys
from fractions import Fraction

# ---------------------------------------------------------------- partie 1
def sources(n):
    N = 1 << n
    full = (1 << N) - 1
    proj = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        proj.append(t)
    return N, full, [0, full] + proj

def gate(k, u, v, full):
    r = 0
    if k & 1: r |= ~u & ~v
    if k & 2: r |= ~u & v
    if k & 4: r |= u & ~v
    if k & 8: r |= u & v
    return r & full

def group_maps(n):
    """Hyperoctaedre : permutations et negations des entrees, agissant sur les adresses."""
    N = 1 << n
    maps = []
    for perm in itertools.permutations(range(n)):
        for neg in range(1 << n):
            m = []
            for x in range(N):
                y = 0
                for i in range(n):
                    if (x >> i) & 1:
                        y |= 1 << perm[i]
                m.append(y ^ neg)
            maps.append(m)
    return maps

def make_actor(n, maps):
    N = 1 << n
    nb = (N + 7) // 8
    tabs = []
    for m in maps:
        tb = []
        for b in range(nb):
            t = []
            for byte in range(256):
                r = 0
                for k in range(8):
                    pos = 8 * b + k
                    if pos < N and (byte >> k) & 1:
                        r |= 1 << m[pos]
                t.append(r)
            tb.append(t)
        tabs.append(tb)
    def act(g, f):
        tb = tabs[g]; r = 0; b = 0
        while f:
            r |= tb[b][f & 255]; f >>= 8; b += 1
        return r
    return act, len(maps)

def enumerate_levels(n, jmax):
    """Renvoie la liste des ensembles E_0..E_jmax (exacts)."""
    N, full, src = sources(n)
    maps = group_maps(n)
    act, G = make_actor(n, maps)
    srcset = set(src)
    def canon(state):
        best = None
        for g in range(G):
            t = tuple(sorted(act(g, f) for f in state))
            if best is None or t < best:
                best = t
        return best
    reached = set(src)              # fonctions de E_j (avant cloture par le groupe)
    E = [set(src)]
    level = {()}
    for j in range(1, jmax + 1):
        newlevel = set()
        last = (j == jmax)
        for st in level:
            nodes = src + list(st)
            have = srcset | set(st)
            for u, v in itertools.combinations(nodes, 2):
                for k in range(16):
                    f = gate(k, u, v, full)
                    if f in have:
                        continue
                    reached.add(f)
                    if not last:
                        newlevel.add(canon(st + (f,)))
        level = newlevel
        # cloture par le groupe (les etats sont pris a un representant pres)
        clos = set()
        for f in reached:
            for g in range(G):
                clos.add(act(g, f))
        reached = clos
        E.append(set(reached))
        if len(reached) == 1 << N:
            break
    return N, E

def edges_inside(S, N):
    e = 0
    for f in S:
        for x in range(N):
            if (f ^ (1 << x)) in S:
                e += 1
    return e // 2

def partie1():
    out = []
    for n, jmax in ((2, 12), (3, 12), (4, 4)):
        N, E = enumerate_levels(n, jmax)
        sizes = [len(s) for s in E]
        out.append(f"n={n} N={N} |E_j| pour j=0..{len(E)-1} : {sizes}")
        ok = True
        J = len(E) - 1
        complete = len(E[-1]) == 1 << N
        def Eget(j):
            if j <= J: return E[j]
            if complete: return E[-1]
            return None
        for j in range(len(E)):
            S = E[j]
            # lemme A
            T = Eget(j + n)
            if T is not None:
                for f in S:
                    for x in range(N):
                        if (f ^ (1 << x)) not in T:
                            ok = False; out.append(f"  ECHEC lemme A n={n} j={j}")
            # lemme I
            e = edges_inside(S, N)
            if 2 * e > len(S) * math.log2(len(S)) + 1e-9:
                ok = False; out.append(f"  ECHEC lemme I n={n} j={j}")
            # prop 1
            if j >= n:
                lhs = N * len(E[j - n]); rhs = len(S) * math.log2(len(S))
                out.append(f"  j={j}: N|E_(j-n)|={lhs}  |E_j|log2|E_j|={rhs:.1f}  e(E_j)={e}")
                if lhs > rhs + 1e-9:
                    ok = False; out.append(f"  ECHEC prop 1 n={n} j={j}")
            # comptages
            if j >= 1:
                L = (2*j+1)*math.log2(n+2+j) + 4*j
                Lp = math.log2(j+1) + L - math.lgamma(j+1)/math.log(2)
                if math.log2(len(S)) > L + 1e-9 or math.log2(len(S)) > Lp + 1e-9:
                    ok = False; out.append(f"  ECHEC comptage n={n} j={j}")
        out.append(f"  controles n={n} : {'tous verifies' if ok else 'ECHEC'}")
    return out

# ---------------------------------------------------------------- partie 2
def iroot(x, q):
    """floor(x^(1/q)) exact pour x entier >= 0."""
    if x < 2: return x
    if q == 1: return x
    # depart au-dessus de la racine : 2^ceil(b/q) >= x^(1/q), Newton decroissant
    r = 1 << (-(-x.bit_length() // q))
    while True:
        nr = ((q - 1) * r + x // r ** (q - 1)) // q
        if nr >= r: break
        r = nr
    while r ** q > x: r -= 1
    while (r + 1) ** q <= x: r += 1
    return r

import functools
@functools.lru_cache(maxsize=None)
def param(n, c, beta):
    """a = floor(2^(beta n)/(c n)) exact pour c, beta rationnels."""
    c = Fraction(c); beta = Fraction(beta)
    p_, q_ = beta.numerator, beta.denominator
    r, s = c.numerator, c.denominator
    # floor(s*2^(p n / q) / (r n)) = floor(iroot(s^q 2^(p n), q) / (r n))
    a = iroot(s ** q_ * (1 << (p_ * n)), q_) // (r * n)
    m = a - n - 1
    p = n * (n - 1) // 2
    d = 2 * p + 3 * (n * (n - 1) * (n - 2) // 6)
    assert d == n * p
    return a, m, p, d

def log2int(x):
    if x <= 0: return float('-inf')
    b = x.bit_length()
    if b < 1000: return math.log2(x)
    return (b - 64) + math.log2(x >> (b - 64))

def L_crude(n, a, m):
    return (2*m+1)*log2int(a+1) + 4*m

def L_fine(n, a, m):
    # log2(m+1) + (2m+1)log2(a+1) + 4m - log2 m!
    return log2int(m+1) + L_crude(n, a, m) - math.lgamma(m+1)/math.log(2)

def bound_log2(n, a, m, p, fine=False):
    L = L_fine(n, a, m) if fine else L_crude(n, a, m)
    if L <= 0: return float('-inf')
    r = math.log2(L) - n   # log2(L/N)
    if r >= 0: return None
    return p * r       # log2 theta <= p log2(L/N)  (L/N<1)

def explicit_log2(n, c, beta, p):
    # f = ((2 beta / c) 2^{-(1-beta) n})^p
    return p * (math.log2(2*float(beta)/float(c)) - (1-float(beta))*n)

def first_n(c, beta, nmax):
    for n in range(2, nmax):
        a, m, p, d = param(n, c, beta)
        if m >= d: return n
    return None

def partie2():
    out = []
    cases = [(1, Fraction(1,4)), (1, Fraction(1,2)), (1, Fraction(3,4)), (1, Fraction(9,10)),
             (1, Fraction(99,100)), (10, Fraction(1,4)), (1000, Fraction(1,4)),
             (Fraction(3,2), Fraction(1,4)), (1, Fraction(1)), (Fraction(3,2), Fraction(1)),
             (2, Fraction(1)), (3, Fraction(1)), (1, Fraction(5,4))]
    out.append("c ; beta ; n0 (m>=d) ; m ; d ; trous apres n0 (<=n0+400) ; log2 maj. grossier ; log2 maj. fin ; log2 f explicite ; n ou maj. grossier < 1/4 ; n ou maj. fin < 1/4")
    for c, beta in cases:
        n0 = first_n(c, beta, 3000)
        a, m, p, d = param(n0, c, beta)
        holes = [n for n in range(n0, n0 + 400) if param(n, c, beta)[1] < param(n, c, beta)[3]]
        bc = bound_log2(n0, a, m, p)
        bf = bound_log2(n0, a, m, p, fine=True)
        ex = explicit_log2(n0, c, beta, p) if c*n0 >= 8 else None
        def first_quarter(fine):
            for n in range(n0, n0 + 400):
                a_, m_, p_, d_ = param(n, c, beta)
                if m_ < d_: continue
                b = bound_log2(n, a_, m_, p_, fine)
                if b is not None and b < -2: return n, round(b, 1)
            return None
        fq = first_quarter(False); ff = first_quarter(True)
        out.append(f"{c} ; {beta} ; {n0} ; {m} ; {d} ; {holes} ; "
                   f"{None if bc is None else round(bc,1)} ; {None if bf is None else round(bf,1)} ; "
                   f"{None if ex is None else round(ex,1)} ; {fq} ; {ff}")
    # verification que le majorant explicite domine le majorant grossier quand cn>=8
    viol = 0; tested = 0
    for c, beta in cases:
        if beta >= 1: continue
        n0 = first_n(c, beta, 3000)
        for n in range(n0, n0 + 300):
            a, m, p, d = param(n, c, beta)
            if m < d or c*n < 8: continue
            tested += 1
            if L_crude(n, a, m) > float(2*beta/Fraction(c)) * 2 ** (float(beta)*n) * (1 + 1e-12):
                viol += 1
    out.append(f"L_n <= (2 beta/c) 2^(beta n) : {tested} cas testes, {viol} violations")
    # beta = 1 : 1 - L/N
    out.append("beta=1 : n ; c ; L/N grossier ; L'/N fin ; log2 maj. fin")
    for c in (1, Fraction(3,2), 2):
        for n in (20, 30, 40, 44, 48, 50, 60, 64, 80, 100, 128, 200):
            a, m, p, d = param(n, c, 1)
            lc = L_crude(n, a, m) / 2**n; lf = L_fine(n, a, m) / 2**n
            b = bound_log2(n, a, m, p, True)
            out.append(f"  {n} ; {c} ; {lc:.4f} ; {lf:.4f} ; {None if b is None else round(b,1)}  (m>=d: {m>=d})")
    # beta > 1 : E_{m-d} = toutes les fonctions des que m - d >= nN - 1
    for c, beta in ((1, Fraction(5,4)), (1, Fraction(11,10)), (1000, Fraction(5,4))):
        for n in range(2, 400):
            a, m, p, d = param(n, c, beta)
            if m - d >= n * (1 << n) - 1:
                out.append(f"beta={beta}, c={c} : m-d >= nN-1 des n={n} (theta=1 ; verifie sans trou jusqu'a 400 : "
                           f"{all(param(k,c,beta)[1]-param(k,c,beta)[3] >= k*(1<<k)-1 for k in range(n,400))})")
                break
    # seuil de persistance de m >= d (condition suffisante)
    for c, beta in ((1, Fraction(1,4)), (10, Fraction(1,4)), (1000, Fraction(1,4)), (1, Fraction(1,2))):
        b = float(beta)
        nstar = math.ceil(1 / (2 ** (b/4) - 1))
        n1 = None
        for n in range(2, 3000):
            if 2 ** (b*n) >= float(c)*n*(n**3/2 + n + 2):
                n1 = n; break
        out.append(f"persistance c={c}, beta={beta} : condition suffisante 2^(bn) >= cn(n^3/2+n+2) des n1={n1}, croissante des n*={nstar}, n0 exact={first_n(c,beta,3000)}")
    return out

if __name__ == "__main__":
    for line in partie2():
        print(line)
    sys.stdout.flush()
    if "--sans-enumeration" not in sys.argv:
        for line in partie1():
            print(line)
