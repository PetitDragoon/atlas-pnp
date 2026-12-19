"""Partie 1 : axiomes, nu, beta, max |D| exhaustif, construction L_s, Z_max, cas (b)."""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semi import *

def maxD(S, n):
    best = 0; arg = None; hist = {}
    for z in itertools.product(range(S.s), repeat=2 * n):
        d = len(D_of(S, list(z), n)[0])
        hist[d] = hist.get(d, 0) + 1
        if d > best: best = d; arg = z
    return best, arg, hist

print('== Axiomes, nu, beta, max|D| (n = 1, 2 exhaustif) ==')
for S in [B(), C3(), Bk(2), Lam(), Pi3(), PZ(3), PZ(4), Bk(3)]:
    ax = axiomes(S)
    nb = nu_beta(S)
    m1 = maxD(S, 1); m2 = maxD(S, 2)
    tem = nb['nu'][1]
    print(S.nom, '|S|=%d' % S.s, 'axiomes', 'OK' if not ax else ax[:3], 'nu=%d beta=%d' % (nb['nu'][0], nb['beta'][0]),
          'max|D| n=1:%d n=2:%d' % (m1[0], m2[0]), 'histo n=2', dict(sorted(m2[2].items())))
    if S.nom == 'P(Z4)':
        print('   triplets admissibles de P(Z4):', [[S.noms[x] for x in F] for F in tem])
    if S.nom == 'P(Z3)':
        print('   paires admissibles de P(Z3):', len(tem))

print('\n== P(Z5) (hors énoncé, pour voir si rho < nu se répète) ==')
S = PZ(5); nb = nu_beta(S); print('P(Z5) nu=%d beta=%d' % (nb['nu'][0], nb['beta'][0]), 'temoins nu:', [[S.noms[x] for x in F] for F in nb['nu'][1]][:6], '...', len(nb['nu'][1]))

print('\n== Construction L_s = B^K surmonté d une chaîne ==')
for s in range(2, 13):
    S = Ltreillis(s); ax = axiomes(S)
    nb = nu_beta(S)
    K = s.bit_length() - 1
    m2 = maxD(S, 2)[0] if s <= 9 else None
    print('s=%2d K=%d axiomes %s nu=%d beta=%d max|D| n=2: %s attendu min(4,K)=%d' % (s, K, 'OK' if not ax else ax[:2], nb['nu'][0], nb['beta'][0], m2, min(4, K)))
for s in (5, 8):
    S = Ltreillis(s); m3 = maxD(S, 3)[0]
    print('s=%d n=3 exhaustif max|D| = %d (attendu min(8,%d))' % (s, m3, s.bit_length() - 1))

print('\n== Z_max sur la boîte {-inf,-2..2}, n = 1, 2 : caractérisation 1.8 ==')
NEG = None
def zadd(x, y):
    if x is None: return y
    if y is None: return x
    return max(x, y)
def zmul(x, y):
    if x is None or y is None: return None
    return x + y
box = [None, -2, -1, 0, 1, 2]
bad = 0; tot = 0
for n in (1, 2):
    for z in itertools.product(box, repeat=2 * n):
        u = {}
        for a in indices(n):
            r = 0
            for i in range(n): r = zmul(r, z[2 * i + a[i]])
            u[a] = r
        h = None
        for a in u:
            for b in u:
                if a != b: h = zadd(h, zmul(u[a], u[b]))
        D = [a for a in u if zadd(h, zmul(u[a], u[a])) != h]
        allneq = all(z[2 * i] != z[2 * i + 1] for i in range(n))
        if allneq:
            ast = tuple(0 if (z[2*i+1] is None or (z[2*i] is not None and z[2*i] > z[2*i+1])) else 1 for i in range(n))
            pred = [ast]
        else:
            pred = []
        tot += 1
        if sorted(D) != sorted(pred): bad += 1
print('points', tot, 'écarts', bad)

print('\n== Cas (b) : applications additives vers des chaînes ==')
# Une application additive vers une chaîne <=> chaîne d'idéaux (parties stables par ⊕ et descendantes).
def ideaux(S):
    res = []
    for mask in range(1 << S.s):
        I = [x for x in range(S.s) if mask >> x & 1]
        ok = all(S.A[x][y] in I for x in I for y in I) and all((y in I) for x in I for y in range(S.s) if S.le(y, x))
        if ok: res.append(frozenset(I))
    return res
def Kmin(S):
    ids = ideaux(S)
    # séparation : pour x != y, un idéal d une des chaînes contient exactement l un
    pairs = [(x, y) for x in range(S.s) for y in range(x + 1, S.s)]
    # chaînes maximales d idéaux suffisent (on peut toujours compléter une chaîne)
    def chaines_max():
        out = []
        def ext(ch):
            last = ch[-1]
            nxt = [J for J in ids if last < J and not any(last < K < J for K in ids)]
            if not nxt: out.append(ch); return
            for J in nxt: ext(ch + [J])
        bot = min(ids, key=len)
        ext([bot]); return out
    cm = chaines_max()
    sep = [frozenset(p for p in pairs if any((p[0] in I) != (p[1] in I) for I in ch)) for ch in cm]
    allp = frozenset(pairs)
    for K in range(1, 8):
        for comb in itertools.combinations(range(len(sep)), K):
            if frozenset().union(*[sep[i] for i in comb]) == allp: return K, len(cm)
    return None, len(cm)
for S in [B(), C3(), Bk(2), Lam(), Pi3(), PZ(3), Bk(3)]:
    K, nc = Kmin(S)
    print(S.nom, 'K minimal (applications additives vers des chaînes) =', K, '; beta =', nu_beta(S)['beta'][0], '; max|D| n=2 =', maxD(S, 2)[0])
