"""CYC-0098 · expérimentateur · traduction d'un certificat de C dans l'anneau Q en certificat ordinaire.

C écrit s^e = sum coef * mu(w, s) * gen dans F_p[w, s], avec w_ab (W = YX, n × n) et
  gen 'W2 a b' = (W^2 - sW)_ab,   gen 'E k' = e_k(W) - C(m, k) s^k   (m = N = n + 1).
On déshomogénéise (s = 1) et on substitue w_ab = sum_i y_{a i} x_{i b}. Alors :
  (W^2 - W)_ab = (Y (XY - I) X)_ab = sum_{i,j} y_{a i} f_ij x_{j b}       (identité exacte) ;
  e_k(W) - C(N, k) = e_k(XY) - C(N, k) = e_k(I + F) - e_k(I)           (Cauchy–Binet),
et la dernière différence est écrite sum g f par le télescopage des mineurs principaux de I + F
(premier facteur F choisi -> f ; facteurs antérieurs I, postérieurs M = XY), comme dans lucas.py.
On obtient 1 = sum g_ij f_ij, que vcert contrôle ensuite en développant tout.
Degré annoncé : 2e (chaque w compte 2, chaque f compte 2).
Usage : python3 -I qconv.py fichier n p e sortie
"""
import sys
import time
from functools import lru_cache
from itertools import combinations
from math import comb


def main():
    chemin, n, p, e, sortie = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    N = n + 1
    t0 = time.time()

    def X(i, k):
        return i * n + k

    def Y(k, j):
        return N * n + k * N + j

    def mono(v):
        return 1 << (4 * v)

    def mul(P, Q):
        out = {}
        for a, u in P.items():
            for b, v in Q.items():
                w = a + b
                z = (out.get(w, 0) + u * v) % p
                if z:
                    out[w] = z
                else:
                    out.pop(w, None)
        return out

    def addto(acc, P, coef):
        for a, u in P.items():
            z = (acc.get(a, 0) + coef * u) % p
            if z:
                acc[a] = z
            else:
                acc.pop(a, None)

    Mpoly = [[{mono(X(r, k)) + mono(Y(k, l)): 1 for k in range(n)} for l in range(N)] for r in range(N)]
    # w_ab = sum_i y_{a i} x_{i b}
    Wpoly = [[{mono(Y(a, i)) + mono(X(i, b)): 1 for i in range(N)} for b in range(n)] for a in range(n)]

    cache_E = {}

    def decomp_E(k):
        """e_k(I + F) - e_k(I) = sum_{(r,l)} g_rl f_rl, par télescopage des mineurs principaux."""
        if k in cache_E:
            return cache_E[k]
        g = {}
        for R in combinations(range(N), k):
            @lru_cache(maxsize=None)
            def post(t, mask):
                if t == k:
                    return {0: 1}
                acc = {}
                avant = 0
                for c in range(k):
                    if mask >> c & 1:
                        continue
                    sub = post(t + 1, mask | (1 << c))
                    if sub:
                        addto(acc, mul(Mpoly[R[t]][R[c]], sub), -1 if avant % 2 else 1)
                    avant += 1
                return acc

            def pre(t, mask, signe):
                if t == k:
                    return
                avant = 0
                for c in range(k):
                    if mask >> c & 1:
                        continue
                    sg = signe * (-1 if avant % 2 else 1)
                    sub = post(t + 1, mask | (1 << c))
                    if sub:
                        addto(g.setdefault((R[t], R[c]), {}), sub, sg)
                    if c == t:
                        pre(t + 1, mask | (1 << c), sg)
                    avant += 1

            pre(0, 0, 1)
        cache_E[k] = g
        return g

    S_IDX = n * n
    G = {}
    lignes = 0
    for ligne in open(chemin):
        if ligne.startswith("#") or not ligne.strip():
            continue
        nom, mu, c = ligne.strip().split(";")
        c = int(c) % p
        if not c:
            continue
        mu = [int(v) for v in mu.split(",")] if mu else []
        lignes += 1
        P = {0: 1}
        for v in mu:
            if v == S_IDX:
                continue  # s = 1
            a, b = divmod(v, n)
            P = mul(P, Wpoly[a][b])
        parts = nom.split()
        if parts[0] == "W2":
            a, b = int(parts[1]), int(parts[2])
            for i in range(N):
                for j in range(N):
                    addto(G.setdefault((i, j), {}), {u + mono(Y(a, i)) + mono(X(j, b)): x for u, x in P.items()}, c)
        else:
            k = int(parts[1])
            if k > N:
                continue
            for (r, l), g in decomp_E(k).items():
                addto(G.setdefault((r, l), {}), mul(P, g), c)
    NV = 2 * n * N
    out = []
    for (r, l), P in G.items():
        for a, u in P.items():
            if not u:
                continue
            vs = []
            for idx in range(NV):
                vs += [idx] * ((a >> (4 * idx)) & 15)
            out.append(f"{r} {l} {u} {len(vs)}" + "".join(f" {x}" for x in vs))
    with open(sortie, "w") as fh:
        fh.write(f"{n} {N} {p} {2 * e} {len(out)}\n")
        fh.write("\n".join(out) + "\n")
    print(f"{chemin} : {lignes} lignes Q -> {len(out)} termes, {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
