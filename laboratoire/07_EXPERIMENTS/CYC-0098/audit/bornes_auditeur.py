"""CYC-0098 · auditeur : recalcul des encadrements du § 3.6 de la v2 (écrit pour l'audit).

Minorant de D : max(2p, 2*ceil((n+2)/4), 2*b_p(n)) ; majorant : 2*u_p(n).
b_p(n) = max(min(p, n+1), base(n), max_{n1+n2=n} Np(b(n1), b(n2))), base(5) = 4 pour p = 3 (N <= 41),
b_3(n) = 3 pour n >= 41. Np(a, b) = 1 + max{k : exists i <= a-1, k-i <= b-1, C(k,i) != 0 mod p}.
u_p(n) = tête_p(n+1) si n+1 n'est pas m*p^T (T >= 1), sinon n+1.
Loi F : e = 1 + max sum c_j p^j sous sum c_j (2p^j - 1) <= n, 0 <= c_j <= p-1.
"""
from math import comb
from itertools import product


def Np(a, b, p):
    best = 0
    for k in range(a + b - 1):
        for i in range(max(0, k - b + 1), min(a - 1, k) + 1):
            if comb(k, i) % p:
                best = max(best, k)
    return best + 1


def tete(N, p):
    T = 0
    while p ** (T + 1) <= N:
        T += 1
    m = N // p ** T
    return m * p ** T, T, N - m * p ** T


def u(n, p):
    K, T, c = tete(n + 1, p)
    return K if (T >= 1 and c >= 1) else n + 1


def blocs(p, nmax):
    b = {}
    for n in range(0, nmax + 1):
        v = min(p, n + 1)
        if p == 3 and n == 5:
            v = max(v, 4)
        for n1 in range(1, n):
            v = max(v, Np(b[n1], b[n - n1], p))
        if p == 3 and n >= 41:
            v = 3
        b[n] = v
    return b


def loiF(n, p):
    J = 0
    while 2 * p ** (J + 1) - 1 <= n:
        J += 1
    best = 0
    for cs in product(range(p), repeat=J + 1):
        if sum(c * (2 * p ** j - 1) for j, c in enumerate(cs)) <= n:
            best = max(best, sum(c * p ** j for j, c in enumerate(cs)))
    return 1 + best


for p in (3, 5):
    b = blocs(p, 45)
    print(f"p = {p}")
    for n in range(1, 21):
        gal = 2 * (-(-(n + 2) // 4))
        lo = max(2 * p if n >= p - 1 else 0, gal, 2 * b[n]) if n >= p - 1 else 2 * (n + 1)
        hi = 2 * u(n, p) if n >= p - 1 else 2 * (n + 1)
        K, T, c = tete(n + 1, p)
        trou = " (trou)" if T >= 1 and c == 0 and n >= p else ""
        print(f"  n={n:2d}{trou:8s} min={lo:2d} [2p,Galesi,blocs]=[{2*p},{gal},{2*b[n]}] max={hi:2d} loiF={2*loiF(n, p)}")
    if p == 3:
        print("  b_3(n), n = 5..16 :", [b[n] for n in range(5, 17)], "; b_3(40) =", b[40], "; b_3(41) =", b[41])
