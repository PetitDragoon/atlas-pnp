"""CYC-0098 · expérimentateur · certificat de la « retenue de Lucas » (théorème B de A), régénéré par la formule.

Écrit ici à partir de l'énoncé de la preuve de A (E3, E5), sans reprendre cert_B.py.

N = n + 1 = m p^T + c avec 1 <= m <= p - 1, 1 <= c < p^T ; K = m p^T. On prend A = {0, ..., c-1} ⊆ [n].
Pour S ⊆ A, s = |S|, j = K - s :
  Φ_{S,j}(B) = coefficient de prod_{a∈S} t_a dans e_{s+j}(B + sum_{a∈S} (t_a - 1) U_a),  U_a = x_{·a} y_{a·}.
Forme utilisée ici (calcul direct, voir le rapport) : pour |R| = K,
  coefficient de prod t_a dans det(B_R + U_{R,S} diag(t - 1) V_{S,R})
      = det [[0_{s×s}, y_{S,R}], [-x_{R,S}, B_R]]     (complément de Schur, multi-affinité en t),
  donc Φ_{S,j}(B) = sum_{|R| = K} det [[0, y_{S,R}], [-x_{R,S}, B_R]].
  Le programme range les lignes de R avant les s lignes de bord, d'où le signe (-1)^(sK).
Décomposition dans l'idéal (lemme 2 (iii)) : on développe le déterminant par lignes, les lignes de R
d'abord ; dans chaque produit, le premier facteur B_{rl} choisi dans sa partie F devient f_{rl},
les facteurs B antérieurs valent I, les postérieurs valent M = I + F. C'est le télescopage
prod B - prod I = sum_i (prod_{<i} I) F_i (prod_{>i} B), qui donne Φ(M) - Φ(I) = sum g_{rl} f_{rl},
chaque terme de degré <= 2K.
Certificat : sum_{S⊆A} (-1)^{|S|} [Φ_{S,K-s}(M) - Φ_{S,K-s}(I)] ≡ -1 (mod p) par la preuve ;
on écrit donc g' = -g, et vcert contrôle sum g' f = 1 sans rien supposer.

Monômes : entiers, 4 bits d'exposant par variable (degrés <= 14).
Usage : python3 -I lucas.py p n sortie
"""
import sys
import time
from functools import lru_cache
from itertools import combinations


def tete(p, N):
    T = 0
    while p ** (T + 1) <= N:
        T += 1
    m = N // p ** T
    return m, T, N - m * p ** T


def main():
    p, n = int(sys.argv[1]), int(sys.argv[2])
    sortie = sys.argv[3]
    N = n + 1
    m, T, c = tete(p, N)
    K = m * p ** T
    assert T >= 1 and 1 <= c < p ** T, "N est de la forme m p^T : le théorème B ne s'applique pas"
    t0 = time.time()

    def X(i, k):
        return i * n + k

    def Y(k, j):
        return N * n + k * N + j

    def mono(v):
        return 1 << (4 * v)

    Mpoly = [[{mono(X(r, k)) + mono(Y(k, l)): 1 for k in range(n)} for l in range(N)] for r in range(N)]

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

    g = {}  # (r, l) -> poly
    A = list(range(c))
    for s in range(c + 1):
        for S in combinations(A, s):
            signe_S = (-1) ** s
            # les s lignes de bord sont placées après les K lignes de R : signe (-1)^(s K)
            signe_S *= (-1) ** (s * K)
            for R in combinations(range(N), K):
                k = K
                ncol = s + k
                nrow = k + s
                # colonnes : 0..s-1 -> S ; s..s+k-1 -> R

                def entree_post(t, col):
                    if t < k:
                        rho = R[t]
                        if col < s:
                            return {mono(X(rho, S[col])): p - 1}
                        return Mpoly[rho][R[col - s]]
                    a = S[t - k]
                    if col < s:
                        return None
                    return {mono(Y(a, R[col - s])): 1}

                @lru_cache(maxsize=None)
                def post(t, mask):
                    if t == nrow:
                        return {0: 1}
                    acc = {}
                    avant = 0
                    for col in range(ncol):
                        if mask >> col & 1:
                            continue
                        e = entree_post(t, col)
                        if e is not None:
                            sub = post(t + 1, mask | (1 << col))
                            if sub:
                                addto(acc, mul(e, sub), -1 if avant % 2 else 1)
                        avant += 1
                    return acc

                def pre(t, mask, signe, premono):
                    if t == k:
                        return  # aucune désignation : c'est le terme Φ(I), retranché
                    rho = R[t]
                    avant = 0
                    for col in range(ncol):
                        if mask >> col & 1:
                            continue
                        sg = signe * (-1 if avant % 2 else 1)
                        nmask = mask | (1 << col)
                        if col < s:
                            # entrée -x_{rho, S[col]}, avant toute désignation
                            pre(t + 1, nmask, -sg, premono + mono(X(rho, S[col])))
                        else:
                            lam = R[col - s]
                            # désignation de F_{rho, lam}
                            sub = post(t + 1, nmask)
                            if sub:
                                cible = g.setdefault((rho, lam), {})
                                addto(cible, {a + premono: u for a, u in sub.items()}, sg * signe_S)
                            # partie I de l'entrée (seulement sur la diagonale)
                            if lam == rho:
                                pre(t + 1, nmask, sg, premono)
                        avant += 1

                pre(0, 0, 1, 0)
                post.cache_clear()
    # certificat g' = -g ; écriture
    NV = 2 * n * N
    termes = 0
    with open(sortie, "w") as fh:
        lignes = []
        for (r, l), P in g.items():
            for a, u in P.items():
                v = (-u) % p
                if not v:
                    continue
                vs = []
                for idx in range(NV):
                    e = (a >> (4 * idx)) & 15
                    vs += [idx] * e
                lignes.append(f"{r} {l} {v} {len(vs)}" + "".join(f" {x}" for x in vs))
        fh.write(f"{n} {N} {p} {2 * K} {len(lignes)}\n")
        fh.write("\n".join(lignes) + "\n")
        termes = len(lignes)
    print(f"lucas p={p} n={n} N={N} = {m}*{p}^{T} + {c}, K={K}, degré annoncé {2 * K} : {termes} termes, {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
