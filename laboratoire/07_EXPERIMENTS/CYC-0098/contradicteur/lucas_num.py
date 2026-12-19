# Contradicteur CYC-0098 : test numérique (modulo un grand premier q) de l'identité entière
# derrière le théorème 2.2, aux cas limites :
#   E := sum_{S ⊆ A} (-1)^{|S|} [Phi_{S,K-|S|}(XY) - Phi_{S,K-|S|}(sI)]
#      = - sum_{S ⊆ A} (-1)^{|S|} C(N-|S|, c) s^{K-|S|} d_S      (identité dans Z[X,Y,s])
# Phi est extrait PAR SA DÉFINITION (coefficient de prod t_a), par inclusion-exclusion sur t ∈ {0,1}^S.
# Usage : python3 -I lucas_num.py p n [graine]
import sys, random
from math import comb
from itertools import combinations
q = (1 << 61) - 1
p, n = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
N = n + 1
def tete(N):
    t = 1
    while t * p <= N: t *= p
    return (N // t) * t
K = tete(N); c = N - K
assert 1 <= c, "trou"
def charpoly_e(M):
    # e_0..e_N de M (mod q) via Hessenberg puis récurrence
    n_ = len(M); H = [row[:] for row in M]
    for m in range(1, n_ - 1):
        piv = next((i for i in range(m, n_) if H[i][m - 1] % q), None)
        if piv is None: continue
        if piv != m:
            H[m], H[piv] = H[piv], H[m]
            for r in H: r[m], r[piv] = r[piv], r[m]
        inv = pow(H[m][m - 1], q - 2, q)
        for i in range(m + 1, n_):
            u = H[i][m - 1] * inv % q
            if u:
                for j in range(n_): H[i][j] = (H[i][j] - u * H[m][j]) % q
                for r in H: r[m] = (r[m] + u * r[i]) % q
    # det(xI - H) par récurrence
    P = [[1]]
    for k in range(1, n_ + 1):
        # p_k(x) = (x - h_kk) p_{k-1} - sum_{i<k} h_{i,k} prod_{j=i+1..k} h_{j,j-1} p_{i-1}
        prev = P[k - 1]
        cur = [0] * (k + 1)
        for d_, a in enumerate(prev):
            cur[d_ + 1] = (cur[d_ + 1] + a) % q
            cur[d_] = (cur[d_] - H[k - 1][k - 1] * a) % q
        t = 1
        for i in range(k - 1, 0, -1):
            t = t * H[i][i - 1] % q
            coef = H[i - 1][k - 1] * t % q
            for d_, a in enumerate(P[i - 1]):
                cur[d_] = (cur[d_] - coef * a) % q
        P.append(cur)
    cp = P[n_]  # coefficients croissants de det(xI - M)
    # det(xI - M) = sum_k (-1)^k e_k x^{N-k}
    return [((-1) ** k * cp[n_ - k]) % q for k in range(n_ + 1)]
def det(M):
    M = [r[:] for r in M]; d_ = 1; m = len(M)
    for i in range(m):
        piv = next((r for r in range(i, m) if M[r][i] % q), None)
        if piv is None: return 0
        if piv != i: M[i], M[piv] = M[piv], M[i]; d_ = -d_
        d_ = d_ * M[i][i] % q; inv = pow(M[i][i], q - 2, q)
        for r in range(i + 1, m):
            u = M[r][i] * inv % q
            if u:
                for j in range(i, m): M[r][j] = (M[r][j] - u * M[i][j]) % q
    return d_ % q
X = [[rnd.randrange(q) for _ in range(n)] for _ in range(N)]
Y = [[rnd.randrange(q) for _ in range(N)] for _ in range(n)]
s = rnd.randrange(q)
def U(a):
    return [[X[i][a] * Y[a][j] % q for j in range(N)] for i in range(N)]
Us = {}
XY = [[sum(X[i][k] * Y[k][j] for k in range(n)) % q for j in range(N)] for i in range(N)]
sI = [[s if i == j else 0 for j in range(N)] for i in range(N)]
W = [[sum(Y[a][i] * X[i][b] for i in range(N)) % q for b in range(n)] for a in range(n)]
A = list(range(c))  # A = {0..c-1}
def Phi(Bm, S, j):
    tot = 0
    k = len(S) + j
    for r in range(len(S) + 1):
        for Z in combinations(S, r):  # Z = {a : t_a = 0}
            M = [row[:] for row in Bm]
            for a in Z:
                if a not in Us: Us[a] = U(a)
                Ua = Us[a]
                for i in range(N):
                    for jj in range(N): M[i][jj] = (M[i][jj] - Ua[i][jj]) % q
            tot += (-1) ** r * charpoly_e(M)[k]
    return tot % q
E = 0; R = 0
for r in range(c + 1):
    for S in combinations(A, r):
        j = K - r
        E += (-1) ** r * (Phi(XY, S, j) - Phi(sI, S, j))
        dS = det([[W[a][b] for b in S] for a in S]) if S else 1
        R -= (-1) ** r * comb(N - r, c) * pow(s, j, q) * dS
E %= q; R %= q
print(f"(p,n)=({p},{n}) N={N} K={K} c={c} : E == R mod q ? {E == R} ;",
      "coefficients C(N-|S|,c) mod p :", [comb(N - r, c) % p for r in range(c + 1)], "-> E ≡ -s^K mod p")
