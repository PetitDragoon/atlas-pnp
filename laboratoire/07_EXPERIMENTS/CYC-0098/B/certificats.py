"""CYC-0098 · B · certificats explicites, construits par leur formule (sans solveur).

det  : certificat déterminantiel de degré 2(n+1), entier (valable sur tout corps).
       det(XY) = 0 (Cauchy-Binet, rang <= n) et det(I + F) = somme des mineurs principaux de F,
       donc 1 = - somme_{S non vide} det(F_S) ; chaque det(F_S) est développé suivant sa
       première ligne i = min S : g_{i,j} reçoit -(-1)^{pos(j)} det(F_{S-i, S-j}).
ch   : certificat de Cayley-Hamilton de degré 2n, quand p divise n.
       M = YX (n x n), N = XY, F = N - I. Identité de Cayley-Hamilton : sum_k (-1)^k e_k(M) M^{n-k} = 0,
       e_k(M) = e_k(N) (k <= n), e_k(N) - C(n+1,k) = sum_{j>=1} C(n+1-j,k-j) e_j(F),
       M^r - M = sum_{t=1}^{r-1} C(r-1,t) Y F^t X.  On obtient (-1)^{n+1} n M + (-1)^n (n+1) I + R = 0
       avec R dans l'idéal, de degré <= 2n ; si p | n, l'entrée (0,0) donne 1 = -(-1)^n (n+1)^{-1} R_00.
Usage : python3 -I certificats.py det n         (sortie entière, p = 0)
        python3 -I certificats.py ch n p
"""
import sys
import json
import time
from math import comb
from itertools import combinations


class Poly:
    """Polynômes creux : dict monôme (tuple trié d'indices) -> coefficient (entier, réduit mod p si p)."""
    p = 0

    @staticmethod
    def red(c):
        return c % Poly.p if Poly.p else c

    @staticmethod
    def add(a, b, s=1):
        r = dict(a)
        for m, c in b.items():
            v = Poly.red(r.get(m, 0) + s * c)
            if v:
                r[m] = v
            else:
                r.pop(m, None)
        return r

    @staticmethod
    def mul(a, b):
        r = {}
        for m1, c1 in a.items():
            for m2, c2 in b.items():
                m = tuple(sorted(m1 + m2))
                v = Poly.red(r.get(m, 0) + c1 * c2)
                if v:
                    r[m] = v
                else:
                    r.pop(m, None)
        return r

    @staticmethod
    def scal(a, s):
        r = {}
        for m, c in a.items():
            v = Poly.red(c * s)
            if v:
                r[m] = v
        return r


def variables(n):
    N = n + 1
    X = [[{(i * n + k,): 1} for k in range(n)] for i in range(N)]
    Y = [[{(N * n + k * N + j,): 1} for j in range(N)] for k in range(n)]
    return X, Y


def matmul(A, B):
    r, s, t = len(A), len(B), len(B[0])
    out = [[{} for _ in range(t)] for _ in range(r)]
    for i in range(r):
        for k in range(s):
            if not A[i][k]:
                continue
            for j in range(t):
                if B[k][j]:
                    out[i][j] = Poly.add(out[i][j], Poly.mul(A[i][k], B[k][j]))
    return out


class Rep:
    """Élément de l'idéal sous forme explicite : dict (i,j) -> polynôme g_{ij} (valeur = sum g f)."""

    @staticmethod
    def add(a, b, s=1):
        r = dict(a)
        for k, g in b.items():
            r[k] = Poly.add(r.get(k, {}), g, s)
            if not r[k]:
                del r[k]
        return r

    @staticmethod
    def mulpoly(a, P):
        r = {}
        for k, g in a.items():
            h = Poly.mul(g, P)
            if h:
                r[k] = h
        return r


def det_rep(Fsym, rows, cols, memo_det):
    """det de la sous-matrice de F (polynôme) ; memo."""
    key = (rows, cols)
    if key in memo_det:
        return memo_det[key]
    if not rows:
        return {(): 1}
    i = rows[0]
    tot = {}
    for t, j in enumerate(cols):
        sub = det_rep(Fsym, rows[1:], cols[:t] + cols[t + 1:], memo_det)
        tot = Poly.add(tot, Poly.mul(Fsym[i][j], sub), (-1) ** t)
    memo_det[key] = tot
    return tot


def ej_F_rep(F, N, j, memo_det):
    """e_j(F) = somme des mineurs principaux d'ordre j, en Rep (développement suivant min S)."""
    rep = {}
    for S in combinations(range(N), j):
        i = S[0]
        for t, jj in enumerate(S):
            cof = det_rep(F, S[1:], S[:t] + S[t + 1:], memo_det)
            if cof:
                rep[(i, jj)] = Poly.add(rep.get((i, jj), {}), cof, (-1) ** t)
    return {k: g for k, g in rep.items() if g}


def matrices(n):
    N = n + 1
    X, Y = variables(n)
    Nm = matmul(X, Y)
    F = [[Poly.add(Nm[i][j], {(): 1} if i == j else {}, -1) for j in range(N)] for i in range(N)]
    return X, Y, Nm, F


def cert_det(n):
    Poly.p = 0
    N = n + 1
    X, Y, Nm, F = matrices(n)
    memo = {}
    rep = {}
    for j in range(1, N + 1):
        rep = Rep.add(rep, ej_F_rep(F, N, j, memo), -1)
    return rep, 2 * N


def cert_ch(n, p):
    assert n % p == 0
    Poly.p = p
    N = n + 1
    X, Y, Nm, F = matrices(n)
    memo = {}
    # puissances de M, entrée (0,0) seulement de M^r, et M^r - M en Rep (entrée (0,0))
    M = matmul(Y, X)
    # ligne 0 de M^r pour r = 1..n
    rowpow = {1: M[0]}
    for r in range(2, n + 1):
        prev = rowpow[r - 1]
        rowpow[r] = [{} for _ in range(n)]
        for l in range(n):
            if prev[l]:
                for c in range(n):
                    if M[l][c]:
                        rowpow[r][c] = Poly.add(rowpow[r][c], Poly.mul(prev[l], M[l][c]))
    # Rep de (M^r - M)_{00} = sum_t C(r-1,t) (Y F^t X)_{00} ; (Y F^t X)_{00} = sum_{a,b} y_{0a} f_{ab} (F^{t-1} X)_{b0}
    # vecteurs colonnes (F^{t-1} X)_{., 0}
    col = {0: [X[b][0] for b in range(N)]}
    for t in range(1, n):
        col[t] = [{} for _ in range(N)]
        for b in range(N):
            for c in range(N):
                if col[t - 1][c]:
                    col[t][b] = Poly.add(col[t][b], Poly.mul(F[b][c], col[t - 1][c]))

    def rep_Mr_moins_M(r):
        rep = {}
        for t in range(1, r):
            cb = comb(r - 1, t) % p
            if not cb:
                continue
            for a in range(N):
                for b in range(N):
                    g = Poly.scal(Poly.mul(Y[0][a], col[t - 1][b]), cb)
                    if g:
                        rep[(a, b)] = Poly.add(rep.get((a, b), {}), g)
        return rep

    # Rep de e_k(N) - C(n+1,k)
    eF = {}
    def rep_ek(k):
        rep = {}
        for j in range(1, k + 1):
            c = comb(N - j, k - j) % p
            if not c:
                continue
            if j not in eF:
                eF[j] = ej_F_rep(F, N, j, memo)
            for key, g in eF[j].items():
                rep[key] = Poly.add(rep.get(key, {}), Poly.scal(g, c))
        return {k2: g for k2, g in rep.items() if g}

    R = {}
    for k in range(0, n + 1):
        sgn = (-1) ** k
        bk = comb(N, k) % p
        if k < n:
            Mnk00 = rowpow[n - k][0]
            # e_k M^{n-k} - C M = (e_k - C) M^{n-k} + C (M^{n-k} - M)
            if k >= 1:
                R = Rep.add(R, Rep.mulpoly(rep_ek(k), Mnk00), sgn)
            if bk and n - k >= 2:
                R = Rep.add(R, {key: Poly.scal(g, bk) for key, g in rep_Mr_moins_M(n - k).items()}, sgn)
        else:
            # e_n(M) I, entrée (0,0) : (e_n - C) * 1
            R = Rep.add(R, rep_ek(n), sgn)
    # 0 = (-1)^{n+1} n M00 + (-1)^n (n+1) + R  ; p | n  =>  1 = -(-1)^n (n+1)^{-1} R
    coef = (-((-1) ** n) * pow((n + 1) % p, p - 2, p)) % p
    rep = {key: Poly.scal(g, coef) for key, g in R.items()}
    return {k2: g for k2, g in rep.items() if g}, 2 * n


def exporter(n, p, D, rep, chemin):
    N = n + 1
    def nom(v):
        if v < N * n:
            return ["x", v // n, v % n]
        w = v - N * n
        return ["y", w // N, w % N]
    data = {"n": n, "p": p, "D": D, "nature": "certificat",
            "g": [{"i": i, "j": j, "termes": [[[nom(v) for v in m], c] for m, c in g.items()]}
                  for (i, j), g in sorted(rep.items())]}
    json.dump(data, open(chemin, "w"))


if __name__ == "__main__":
    t0 = time.time()
    kind = sys.argv[1]
    n = int(sys.argv[2])
    if kind == "det":
        rep, D = cert_det(n)
        p = 0
        chemin = f"sorties/I{n+1}_det_D{D}.cert.json"
    else:
        p = int(sys.argv[3])
        rep, D = cert_ch(n, p)
        chemin = f"sorties/I{n+1}_ch_F{p}_D{D}.cert.json"
    nb = sum(len(g) for g in rep.values())
    exporter(n, p, D, rep, chemin)
    print(f"{kind} n={n} p={p} D={D} : {nb} termes -> {chemin} ({time.time()-t0:.1f} s)")
