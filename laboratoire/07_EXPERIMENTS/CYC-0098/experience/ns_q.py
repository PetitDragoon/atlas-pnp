"""CYC-0098 · expérimentateur · degré du Nullstellensatz de XY = A sur un corps fini F_q quelconque
(q = 2, 3, 4, 5, 7, 9), pour les contrôles « hors générateur ».

Système ordinaire (non homogène) : f_ij = (XY)_ij - A_ij, X de taille N × n, Y de taille n × N.
A est une matrice N × N à coefficients dans F_q (par défaut l'identité ; « --A aleatoire graine »
tire une matrice inversible dont les coefficients sortent du sous-corps premier quand q n'est pas premier).
Seule la graduation intérieure (poids +e_k pour x_{·k}, -e_k pour y_{k·}) est utilisée : elle reste
valable pour tout A. On cherche si 1 ∈ vect{ m f_ij : deg m <= D - 2, m de poids intérieur nul }.
Élimination de Gauss creuse exacte sur F_q. En cas de succès, le certificat est reconstruit
(historique des combinaisons) puis RE-DÉVELOPPÉ ici même, indépendamment, pour contrôler sum g f = 1.

F_4 = F_2[t]/(t^2 + t + 1), F_9 = F_3[t]/(t^2 + 1) ; un élément est codé a + b t -> a + p b.
Usage : python3 -I ns_q.py q n N D [--A identite|aleatoire graine]
"""
import json
import random
import sys
import time
from itertools import combinations_with_replacement


def corps(q):
    if q in (2, 3, 5, 7):
        p = q
        add = [[(a + b) % p for b in range(q)] for a in range(q)]
        mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        return p, add, mul
    if q == 4:
        p, irr = 2, (1, 1)   # t^2 = t + 1
    elif q == 9:
        p, irr = 3, (-1, 0)  # t^2 = -1
    else:
        raise SystemExit("q non pris en charge")

    def dec(x):
        return x % p, x // p

    def enc(a, b):
        return (a % p) + p * (b % p)

    add = [[enc(dec(x)[0] + dec(y)[0], dec(x)[1] + dec(y)[1]) for y in range(q)] for x in range(q)]
    mul = []
    for x in range(q):
        row = []
        for y in range(q):
            a, b = dec(x)
            c, d = dec(y)
            # (a + b t)(c + d t) = ac + (ad + bc) t + bd t^2, t^2 = irr[0] + irr[1] t
            r0 = a * c + b * d * irr[0]
            r1 = a * d + b * c + b * d * irr[1]
            row.append(enc(r0, r1))
        mul.append(row)
    return p, add, mul


def main():
    q, n, N, D = map(int, sys.argv[1:5])
    modeA = "identite"
    graine = 0
    if "--A" in sys.argv:
        i = sys.argv.index("--A")
        modeA = sys.argv[i + 1]
        if modeA == "aleatoire":
            graine = int(sys.argv[i + 2])
    p, ADD, MUL = corps(q)
    NEG = [next(y for y in range(q) if ADD[x][y] == 0) for x in range(q)]
    INV = [None] + [next(y for y in range(q) if MUL[x][y] == 1) for x in range(1, q)]
    t0 = time.time()

    # matrice A
    if modeA == "identite":
        A = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    else:
        rng = random.Random(graine)

        def rang(M):
            M = [list(r) for r in M]
            r = 0
            for c in range(N):
                piv = next((i for i in range(r, N) if M[i][c]), None)
                if piv is None:
                    continue
                M[r], M[piv] = M[piv], M[r]
                iv = INV[M[r][c]]
                M[r] = [MUL[iv][v] for v in M[r]]
                for i in range(N):
                    if i != r and M[i][c]:
                        f = M[i][c]
                        M[i] = [ADD[M[i][k]][NEG[MUL[f][M[r][k]]]] for k in range(N)]
                r += 1
            return r

        while True:
            A = [[rng.randrange(q) for _ in range(N)] for _ in range(N)]
            hors_premier = any(v >= p for r in A for v in r) if q != p else True
            if rang(A) == N and hors_premier:
                break

    NX = N * n
    V = 2 * NX

    def X(i, k):
        return i * n + k

    def Y(k, j):
        return NX + k * N + j

    def kvar(v):
        return v % n if v < NX else (v - NX) // N

    def poids(m):
        w = [0] * n
        for v in m:
            if v < NX:
                w[kvar(v)] += 1
            else:
                w[kvar(v)] -= 1
        return tuple(w)

    # multiplicateurs : monômes de degré pair <= D - 2, de poids intérieur nul
    mults = []
    for d in range(0, D - 1, 2):
        for m in combinations_with_replacement(range(V), d):
            if poids(m) == (0,) * n:
                mults.append(m)
    # f_ij comme dictionnaire
    F = {}
    for i in range(N):
        for j in range(N):
            P = {}
            for k in range(n):
                P[tuple(sorted((X(i, k), Y(k, j))))] = 1
            if A[i][j]:
                P[()] = NEG[A[i][j]]
            F[(i, j)] = P
    lignes = {}

    def lig(m):
        if m not in lignes:
            lignes[m] = len(lignes)
        return lignes[m]

    colonnes = []
    etiquettes = []
    for m in mults:
        for (i, j), P in F.items():
            col = {}
            for u, c in P.items():
                w = tuple(sorted(m + u))
                r = lig(w)
                col[r] = ADD[col.get(r, 0)][c]
                if col[r] == 0:
                    del col[r]
            if col:
                colonnes.append(col)
                etiquettes.append((m, i, j))
    un = lig(())
    t1 = time.time()
    # élimination : pivot = plus grand indice de ligne ; historique creux
    piv = {}
    for c, col in enumerate(colonnes):
        v = dict(col)
        h = {c: 1}
        while v:
            r = max(v)
            if r in piv:
                pv, ph = piv[r]
                f = MUL[v[r]][INV[pv[r]]]
                nf = NEG[f]
                for rr, x in pv.items():
                    y = ADD[v.get(rr, 0)][MUL[nf][x]]
                    if y:
                        v[rr] = y
                    else:
                        v.pop(rr, None)
                for cc, x in ph.items():
                    y = ADD[h.get(cc, 0)][MUL[nf][x]]
                    if y:
                        h[cc] = y
                    else:
                        h.pop(cc, None)
            else:
                piv[r] = (v, h)
                break
    # réduire la cible 1
    v = {un: 1}
    h = {}
    atteint = True
    while v:
        r = max(v)
        if r not in piv:
            atteint = False
            break
        pv, ph = piv[r]
        f = MUL[v[r]][INV[pv[r]]]
        nf = NEG[f]
        for rr, x in pv.items():
            y = ADD[v.get(rr, 0)][MUL[nf][x]]
            if y:
                v[rr] = y
            else:
                v.pop(rr, None)
        for cc, x in ph.items():
            y = ADD[h.get(cc, 0)][MUL[f][x]]
            if y:
                h[cc] = y
            else:
                h.pop(cc, None)
    res = dict(q=q, n=n, N=N, D=D, A=modeA, graine=graine, colonnes=len(colonnes), lignes=len(lignes),
               multiplicateurs=len(mults))
    if not atteint:
        res["resultat"] = "PAS DE CERTIFICAT"
    else:
        # contrôle indépendant : re-développer sum lambda_c m_c f_c
        tot = {}
        for c, lam in h.items():
            m, i, j = etiquettes[c]
            for u, x in F[(i, j)].items():
                w = tuple(sorted(m + u))
                y = ADD[tot.get(w, 0)][MUL[lam][x]]
                if y:
                    tot[w] = y
                else:
                    tot.pop(w, None)
        res["resultat"] = "CERTIFICAT" if tot == {(): 1} else "ECHEC DU CONTROLE"
        res["termes"] = len(h)
    res["A_hors_sous_corps_premier"] = any(v >= p for r in A for v in r)
    res["secondes"] = round(time.time() - t0, 1)
    print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
