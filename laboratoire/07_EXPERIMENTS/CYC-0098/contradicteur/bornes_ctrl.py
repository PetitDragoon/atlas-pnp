# Contradicteur CYC-0098 : recalcul indépendant de N_p, de la récurrence par blocs b_p,
# des têtes et de l'encadrement (iii) ; contrôle Lucas sur les cas limites.
from math import comb
def Np(a, b, p):
    best = 0
    for k in range(a + b - 1):
        for i in range(min(a - 1, k) + 1):
            if k - i <= b - 1 and comb(k, i) % p:
                best = max(best, k)
    return best + 1
def tete(N, p):
    q = 1
    while q * p <= N: q *= p
    return (N // q) * q
def trou(N, p):
    return tete(N, p) == N and N >= p
def blocs(p, nmax, base):
    b = {}
    for n in range(1, nmax + 1):
        v = max(min(p, n + 1), base.get(n, 0))
        for n1 in range(1, n):
            v = max(v, Np(b[n1], b[n - n1], p))
        b[n] = v
    return b
for p, base in [(3, {5: 4}), (3, {}), (5, {}), (2, {})]:
    b = blocs(p, 40, base)
    print('p', p, 'base', base, ':', ' '.join(f'{n}:{b[n]}' for n in range(1, 41)))
print()
for p, base in [(3, {5: 4}), (5, {})]:
    b = blocs(p, 20, base)
    for n in range(p - 1, 21):
        N = n + 1
        lo = max(2 * p, 2 * -(-(n + 2) // 4), 2 * b[n])
        u = N if trou(N, p) else tete(N, p)
        print(f'p={p} n={n:2d} N={N:2d} trou={trou(N,p)!s:5} min={lo:2d} (blocs {2*b[n]}, Galesi {2*-(-(n+2)//4)}) maj={2*u:2d}')
print()
# Lucas : pour (p, N) avec N = m p^T + c, 1 <= c < p^T, verifier C(N,c)=1 mod p et C(N-s,c)=0 mod p pour 1<=s<=c,
# et |[n] \ A| < K avec |A| = c, n = N-1.
bad = 0; tot = 0
for p in [2, 3, 5, 7, 11]:
    for N in range(p + 1, 400):
        if trou(N, p): continue
        K = tete(N, p); c = N - K; n = N - 1
        tot += 1
        ok = comb(N, c) % p == 1 and all(comb(N - s, c) % p == 0 for s in range(1, c + 1)) and c <= n and n - c < K
        if not ok: bad += 1; print('ECHEC', p, N)
print('Lucas: cas', tot, 'echecs', bad)
for (p, n) in [(2, 6), (3, 7), (3, 16), (2, 14), (2, 2), (3, 8), (5, 24)]:
    N = n + 1; K = tete(N, p); c = N - K
    print((p, n), 'N', N, 'trou' if trou(N, p) else f'K={K} c={c} C(N,c)%p={comb(N,c)%p} C(N-s,c)%p s=1..c: {[comb(N-s,c)%p for s in range(1,c+1)]}')
# Prop 5.2 : N = m p^T, m>=2
for (p, N) in [(2, 12), (3, 6), (3, 18), (5, 10), (5, 15), (3, 54)]:
    T = 0
    while N % p ** (T + 1) == 0: T += 1
    m = N // p ** T; c = p ** T
    print('prop5.2', (p, N), 'm', m, 'C(N,c)%p', comb(N, c) % p, 'C(N-s,c)%p', sorted(set(comb(N - s, c) % p for s in range(1, c + 1))), 'attendu', m % p, (m - 1) % p)
print()
# Formule de Glasby (i = a-1 suffit) contre la définition de N_p
dis = 0
for p in [2, 3, 5, 7]:
    for a in range(1, 30):
        for b in range(1, 30):
            k = 1
            while comb(a + b - 1 - k, a - 1) % p == 0: k += 1
            if a + b - k != Np(a, b, p): dis += 1
print('Glasby contre definition (a,b<30, p<=7) : desaccords', dis)
# Loi F contre les bornes demontrees (sans base au-dela de n=40 pour p=3)
def loiF(n, p):
    best = 0
    def rec(j, cost, val):
        nonlocal best
        c_j = 2 * p ** j - 1
        if c_j > n - cost:
            best = max(best, val); return
        for c in range(p):
            if cost + c * c_j <= n: rec(j + 1, cost + c * c_j, val + c * p ** j)
    rec(0, 0, 0)
    return 1 + best
viol = 0
for p in [2, 3, 5, 7]:
    b = blocs(p, 40, {5: 4} if p == 3 else {})
    for n in range(1, 120):
        N = n + 1
        e = loiF(n, p)
        lo = max(min(p, n + 1), -(-(n + 2) // 4), b[n] if n <= 40 else 0)
        hi = N if (trou(N, p) or N <= p) else tete(N, p)
        if not (lo <= e <= hi): viol += 1; print('violation', p, n, lo, e, hi)
print('loi F dans les bornes (n<120) : violations', viol, '; e_2(7) loi F =', loiF(7, 2))
