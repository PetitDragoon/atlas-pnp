# Contradicteur CYC-0098 : solveur indépendant du degré du Nullstellensatz pour XY = A sur F_p
# (p premier), X de taille N x n, Y de taille n x N, variables libres ou booléennes.
#   f_ij = sum_k x_ik y_kj - A_ij ;  certificat : sum g_ij f_ij (+ sum h_v (v^2 - v)) = 1,
#   tous les produits de degré <= D.
# Variables libres : on se restreint aux multiplicateurs de poids nul pour la graduation
#   intérieure (le terme k : +1 pour x_.k, -1 pour y_k.) -- licite car f_ij et 1 sont de poids nul.
# Booléen : on travaille sur les monômes multilinéaires (réduction x^2 -> x), ce qui équivaut
#   à adjoindre les axiomes x^2 - x avec des multiplicateurs de degré <= D - 2.
# Test d'appartenance : élimination de Gauss creuse, pivot = plus grand monôme ; 1 est dans
#   l'espace engendré si et seulement si une ligne réduite a le monôme constant pour tête.
# Usage : python3 -I ns_ctrl.py p n N Dmax [bool] [mat=...]  (mat : lignes séparées par ';')
import sys, random
from itertools import combinations_with_replacement, combinations
args = sys.argv[1:]
p, n, N, Dmax = map(int, args[:4])
boolean = 'bool' in args
mat = next((a[4:] for a in args if a.startswith('mat=')), None)
seed = next((int(a[5:]) for a in args if a.startswith('seed=')), None)
rank = next((int(a[5:]) for a in args if a.startswith('rank=')), None)
if mat:
    A = [[int(v) % p for v in r.split(',')] for r in mat.split(';')]
elif seed is not None:
    rnd = random.Random(seed)
    r = rank if rank else N
    # A = P diag(I_r,0) Q, P et Q inversibles aléatoires
    def inv_rand():
        while True:
            M = [[rnd.randrange(p) for _ in range(N)] for _ in range(N)]
            if rk(M) == N: return M
    def rk(M):
        M = [row[:] for row in M]; r_ = 0
        for c in range(len(M[0])):
            piv = next((i for i in range(r_, len(M)) if M[i][c] % p), None)
            if piv is None: continue
            M[r_], M[piv] = M[piv], M[r_]; inv = pow(M[r_][c], p - 2, p)
            for i in range(len(M)):
                if i != r_ and M[i][c] % p:
                    u = M[i][c] * inv % p
                    M[i] = [(a - u * b) % p for a, b in zip(M[i], M[r_])]
            r_ += 1
        return r_
    P_ = inv_rand(); Q_ = inv_rand()
    Dg = [[1 if (i == j and i < r) else 0 for j in range(N)] for i in range(N)]
    PD = [[sum(P_[i][k] * Dg[k][j] for k in range(N)) % p for j in range(N)] for i in range(N)]
    A = [[sum(PD[i][k] * Q_[k][j] for k in range(N)) % p for j in range(N)] for i in range(N)]
    assert rk(A) == r
else:
    A = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
# variables : x_ik -> id i*n+k ; y_kj -> id N*n + k*N + j
def xv(i, k): return i * n + k
def yv(k, j): return N * n + k * N + j
V = 2 * N * n
term = [None] * V
for i in range(N):
    for k in range(n):
        term[xv(i, k)] = (k, +1); term[yv(k, i)] = (k, -1)
def norm(m):
    if boolean:
        return tuple(sorted(set(m)))
    return tuple(sorted(m))
def fpoly(i, j):
    d = {}
    for k in range(n):
        mono = norm((xv(i, k), yv(k, j)))
        d[mono] = (d.get(mono, 0) + 1) % p
    if A[i][j] % p:
        d[()] = (d.get((), 0) - A[i][j]) % p
    return {m: c for m, c in d.items() if c}
F = {(i, j): fpoly(i, j) for i in range(N) for j in range(N)}
F = {key: v for key, v in F.items() if v}
def multipliers(dmax):
    out = []
    for d in range(dmax + 1):
        if boolean:
            out.extend(combinations(range(V), d))
        else:
            for m in combinations_with_replacement(range(V), d):
                w = [0] * n
                for v in m:
                    k, s = term[v]; w[k] += s
                if not any(w):
                    out.append(m)
    return out
def key(m): return (len(m), m)
def solve(D):
    piv = {}
    gens = 0
    for mu in multipliers(D - 2):
        for f in F.values():
            row = {}
            for m, c in f.items():
                mm = norm(mu + m)
                row[mm] = (row.get(mm, 0) + c) % p
            row = {m: c for m, c in row.items() if c}
            gens += 1
            while row:
                lt = max(row, key=key)
                if lt in piv:
                    pr = piv[lt]; u = row[lt]
                    for m, c in pr.items():
                        v = (row.get(m, 0) - u * c) % p
                        if v: row[m] = v
                        else: row.pop(m, None)
                else:
                    inv = pow(row[lt], p - 2, p)
                    piv[lt] = {m: c * inv % p for m, c in row.items()}
                    if lt == ():
                        return True, gens, len(piv)
                    break
    return False, gens, len(piv)
import time
print(f"p={p} n={n} N={N} {'booleen' if boolean else 'libre'} A={A}")
start = 2 if boolean else 2
D = start
while D <= Dmax:
    t = time.time()
    ok, g, r = solve(D)
    print(f"  D={D}: {'CERTIFICAT' if ok else 'aucun certificat'} (generateurs {g}, pivots {r}, {time.time()-t:.1f} s)", flush=True)
    if ok: break
    D += 1 if boolean else 2
