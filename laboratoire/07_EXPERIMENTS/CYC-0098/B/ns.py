"""CYC-0098 · B · Nullstellensatz de XY = I_{n+1} (variables libres), sur F_p ou Q.

Variables : x_{i,k} (i < N = n+1, k < n) d'indice i*n + k ; y_{k,j} d'indice N*n + k*N + j.
f_{i,j} = sum_k x_{i,k} y_{k,j} - delta_{i,j}.
Un monôme est un tuple trié d'indices de variables (avec répétitions).

La recherche se fait dans la composante de poids nul pour la graduation intérieure
(poids +e_k pour x_{.,k}, -e_k pour y_{k,.}) et extérieure (+e_i pour x_{i,.}, -e_j pour y_{.,j}) :
f_{i,j} est homogène de poids e_i - e_j, donc un multiplicateur utile de f_{i,j} a le poids
e_j - e_i et la composante de poids nul d'un certificat est un certificat (lemme L0-a).
Toute pièce trouvée est revérifiée sans cette réduction (verifier.py, dual.c).

Usage : python3 -I ns.py n p D  -> cherche un certificat de degré D ; sinon un témoin au degré D.
p = 0 désigne Q (fractions).
"""
import sys
import json
import time
from fractions import Fraction
from itertools import combinations_with_replacement


NEXT = 0  # taille extérieure ; 0 : n + 1 (facultatif L7 : 2n)


def var_x(n, i, k):
    return i * n + k


def var_y(n, k, j):
    N = NEXT if NEXT else n + 1
    return N * n + k * N + j


def nom_var(n, v):
    N = NEXT if NEXT else n + 1
    if v < N * n:
        return ("x", v // n, v % n)
    w = v - N * n
    return ("y", w // N, w % N)


def compositions(s, parts):
    if parts == 1:
        yield (s,)
        return
    for a in range(s + 1):
        for rest in compositions(s - a, parts - 1):
            yield (a,) + rest


def monomes_equilibres(n, s):
    """Monômes équilibrés (intérieur) de degré 2s : liste de (monôme, multiens. A, multiens. B)."""
    N = NEXT if NEXT else n + 1
    out = []
    for comp in compositions(s, n):
        choix = []
        for k, d in enumerate(comp):
            ms = list(combinations_with_replacement(range(N), d))
            lst = []
            for A in ms:
                for B in ms:
                    vs = [var_x(n, i, k) for i in A] + [var_y(n, k, j) for j in B]
                    lst.append((vs, A, B))
            choix.append(lst)
        # produit cartésien
        def rec(k, vs, A, B):
            if k == n:
                out.append((tuple(sorted(vs)), tuple(sorted(A)), tuple(sorted(B))))
                return
            for (v2, A2, B2) in choix[k]:
                rec(k + 1, vs + v2, A + list(A2), B + list(B2))
        rec(0, [], [], [])
    return out


def construire(n, D):
    """Colonnes (m, i, j) avec deg m <= D-2 et poids(m) = e_j - e_i ; lignes : monômes de poids nul."""
    N = NEXT if NEXT else n + 1
    cols = []
    for s in range(0, (D - 2) // 2 + 1):
        for (m, A, B) in monomes_equilibres(n, s):
            # poids extérieur : A - B (multi-ensembles)
            cA = [0] * N
            for a in A:
                cA[a] += 1
            for b in B:
                cA[b] -= 1
            pos = [i for i in range(N) if cA[i] > 0]
            neg = [i for i in range(N) if cA[i] < 0]
            if not pos and not neg:
                for i in range(N):
                    cols.append((m, i, i))
            elif len(pos) == 1 and len(neg) == 1 and cA[pos[0]] == 1 and cA[neg[0]] == -1:
                # poids e_pos - e_neg = e_j - e_i  => j = pos, i = neg
                cols.append((m, neg[0], pos[0]))
    return cols


def produit(n, m, i, j):
    """Termes de m * f_{i,j} : liste de (monôme, coefficient entier)."""
    out = []
    for k in range(n):
        out.append((tuple(sorted(m + (var_x(n, i, k), var_y(n, k, j)))), 1))
    if i == j:
        out.append((m, -1))
    return out


class Corps:
    def __init__(self, p):
        self.p = p

    def c(self, x):
        return Fraction(x) if self.p == 0 else x % self.p

    def inv(self, x):
        return 1 / Fraction(x) if self.p == 0 else pow(x, self.p - 2, self.p)


def cle(m):
    # ordre : degré, puis lexicographique ; le monôme 1 est minimal
    return (len(m), m)


def resoudre(n, p, D, suivre=True, verbose=True):
    """Échelonne les colonnes m*f ; renvoie ('certificat', g) ou ('temoin', L)."""
    F = Corps(p)
    t0 = time.time()
    cols = construire(n, D)
    if verbose:
        print(f"n={n} p={p} D={D} : {len(cols)} colonnes ({time.time()-t0:.1f} s)", flush=True)
    pivots = {}  # monôme pivot -> (vecteur dict trié par clé, combinaison dict col->coef)
    un = ()
    for idx, (m, i, j) in enumerate(cols):
        v = {}
        for (u, c) in produit(n, m, i, j):
            v[u] = F.c(v.get(u, 0) + c)
        v = {u: c for u, c in v.items() if c != 0}
        comb = {idx: F.c(1)} if suivre else None
        # réduction : éliminer le plus grand monôme tant qu'il est pivot
        while v:
            top = max(v, key=cle)
            if top in pivots:
                pv, pc = pivots[top]
                f = v[top] * F.inv(pv[top])
                for u, c in pv.items():
                    nv = F.c(v.get(u, 0) - f * c)
                    if nv == 0:
                        v.pop(u, None)
                    else:
                        v[u] = nv
                if suivre:
                    for cc, c in pc.items():
                        nv = F.c(comb.get(cc, 0) - f * c)
                        if nv == 0:
                            comb.pop(cc, None)
                        else:
                            comb[cc] = nv
            else:
                pivots[top] = (v, comb)
                if top == un:
                    # v = c * 1
                    g = {}
                    cinv = F.inv(v[un])
                    if suivre:
                        for cc, c in comb.items():
                            mm, ii, jj = cols[cc]
                            g.setdefault((ii, jj), {})
                            g[(ii, jj)][mm] = F.c(c * cinv)
                    if verbose:
                        print(f"  certificat trouvé après {idx+1} colonnes, {time.time()-t0:.1f} s", flush=True)
                    return "certificat", g, time.time() - t0
                break
    # pas de certificat : témoin dual par remontée
    L = {un: F.c(1)}
    for top in sorted(pivots, key=cle):
        pv, _ = pivots[top]
        s = 0
        for u, c in pv.items():
            if u != top:
                s += c * L.get(u, 0)
        val = F.c(-s * F.inv(pv[top]))
        if val != 0:
            L[top] = val
    if verbose:
        print(f"  pas de certificat ; témoin de support {len(L)}, {time.time()-t0:.1f} s", flush=True)
    return "temoin", L, time.time() - t0


def exporter(n, p, D, nature, obj, chemin):
    data = {"n": n, "N": NEXT if NEXT else n + 1, "p": p, "D": D, "nature": nature}
    def ser(c):
        return [c.numerator, c.denominator] if isinstance(c, Fraction) else c
    def mon(m):
        return [list(nom_var(n, v)) for v in m]
    if nature == "certificat":
        data["g"] = [{"i": i, "j": j, "termes": [[mon(m), ser(c)] for m, c in d.items()]}
                     for (i, j), d in sorted(obj.items())]
    else:
        data["L"] = [[mon(m), ser(c)] for m, c in obj.items()]
    with open(chemin, "w") as fh:
        json.dump(data, fh)


if __name__ == "__main__":
    n, p, D = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    if len(sys.argv) > 4:
        NEXT = int(sys.argv[4])
    nature, obj, t = resoudre(n, p, D)
    nomc = "Q" if p == 0 else f"F{p}"
    chemin = f"sorties/I{NEXT or n+1}{'' if not NEXT else 'r' + str(n)}_{nomc}_D{D}.{('cert' if nature == 'certificat' else 'dual')}.json"
    import os
    os.makedirs("sorties", exist_ok=True)
    exporter(n, p, D, nature, obj, chemin)
    print(nature, chemin, f"{t:.1f} s")
