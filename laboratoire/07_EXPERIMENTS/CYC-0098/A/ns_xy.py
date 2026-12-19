"""CYC-0098 · explorateur A : solveur direct du Nullstellensatz pour XY = I_N.

X de taille N x n (variables x[i][k]), Y de taille n x N (variables y[k][j]),
f_{ij} = sum_k x[i][k] y[k][j] - delta_{ij}, sur F_p.

Réduction par la double graduation (acquis du cycle 96) : poids +e_i + h_k pour x[i][k],
-e_j - h_k pour y[k][j]. Chaque f_{ij} est homogène ; on se restreint aux monômes de poids 0
(composante de poids 0 d'un certificat = certificat ; un témoin sur les monômes de poids 0
se prolonge par 0). Cette réduction ne sert qu'à la recherche : toute pièce trouvée est
revérifiée sans elle (verif_cert.py, verif_dual.c).

Monôme = tuple trié d'indices de variables ; x[i][k] -> i*n + k ; y[k][j] -> N*n + k*N + j.

Usage : python3 -I ns_xy.py p n N D [--dual] [--sortie fichier.json]
  cherche un certificat de degré <= D (D pair) ; avec --dual, un témoin au degré D.
"""

import json
import os
import sys
import time
from itertools import combinations_with_replacement

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebre import Elim


class Sys:
    def __init__(self, n, N):
        self.n, self.N = n, N
        self.nv = 2 * n * N

    def vx(self, i, k):
        return i * self.n + k

    def vy(self, k, j):
        return self.N * self.n + k * self.N + j

    def decode(self, v):
        if v < self.N * self.n:
            return ("x", v // self.n, v % self.n)
        w = v - self.N * self.n
        return ("y", w // self.N, w % self.N)

    def nom(self, v):
        t, a, b = self.decode(v)
        return f"{t}{a}.{b}"

    def poids0(self, d):
        """Tous les monômes de poids 0 de degré 2d (d variables x, d variables y)."""
        n, N = self.n, self.N
        xs = [(i, k) for i in range(N) for k in range(n)]
        res = []
        for comb in combinations_with_replacement(range(len(xs)), d):
            kap = [0] * n
            iot = [0] * N
            for c in comb:
                i, k = xs[c]
                kap[k] += 1
                iot[i] += 1
            # tables de contingence : y[k][j] avec marges kap (lignes) et iot (colonnes)
            for tab in tables(kap, iot):
                mono = [self.vx(*xs[c]) for c in comb]
                for (k, j), c in tab.items():
                    mono += [self.vy(k, j)] * c
                res.append(tuple(sorted(mono)))
        return res

    def monomes(self, D):
        res = []
        for d in range(D // 2 + 1):
            res += self.poids0(d)
        return res

    def colonnes(self, D):
        """Colonnes (m, (i,j)) avec deg(m f) <= D, m de poids e_j - e_i."""
        n, N = self.n, self.N
        cols = set()
        for u in self.monomes(D):
            if not u:
                continue
            us = set(u)
            for i in range(N):
                for j in range(N):
                    vx, vy = self.vx(i, 0), self.vy(0, j)
                    if vx in us and vy in us:
                        L = list(u)
                        L.remove(vx)
                        L.remove(vy)
                        cols.add((tuple(L), i, j))
        return sorted(cols, key=lambda c: (len(c[0]), c))

    def produit(self, m, i, j):
        """m * f_ij comme dict monôme -> coefficient entier."""
        res = {}
        for k in range(self.n):
            u = tuple(sorted(m + (self.vx(i, k), self.vy(k, j))))
            res[u] = res.get(u, 0) + 1
        if i == j:
            res[m] = res.get(m, 0) - 1
        return res


def tables(rows, cols):
    """Énumère les matrices entières >= 0 de marges données (dict (k,j) -> c)."""
    n, N = len(rows), len(cols)
    out = []
    cur = {}
    colrest = list(cols)

    def rec_row(k):
        if k == n:
            if all(c == 0 for c in colrest):
                out.append(dict(cur))
            return
        rec_cell(k, 0, rows[k])

    def rec_cell(k, j, rest):
        if j == N - 1:
            if rest <= colrest[j]:
                if rest:
                    cur[(k, j)] = rest
                colrest[j] -= rest
                rec_row(k + 1)
                colrest[j] += rest
                cur.pop((k, j), None)
            return
        for c in range(min(rest, colrest[j]), -1, -1):
            if c:
                cur[(k, j)] = c
            colrest[j] -= c
            rec_cell(k, j + 1, rest - c)
            colrest[j] += c
            cur.pop((k, j), None)

    rec_row(0)
    return out


def primal(S, p, D, verbeux=True):
    t0 = time.time()
    cols = S.colonnes(D)
    mons = {}
    prods = []
    for (m, i, j) in cols:
        pr = {}
        for u, c in S.produit(m, i, j).items():
            if c % p:
                pr[u] = c % p
        prods.append(pr)
        for u in pr:
            mons.setdefault(u, len(mons))
    if verbeux:
        print(f"  primal D={D} : {len(cols)} colonnes, {len(mons)} monômes ({time.time()-t0:.1f} s)", flush=True)
    if () not in mons:
        return None
    lignes = {}
    for c, pr in enumerate(prods):
        for u, v in pr.items():
            lignes.setdefault(u, {})[c] = v
    nc = len(cols)
    E = Elim(p, nc)
    for u in sorted(lignes, key=lambda u: -len(u)):
        row = dict(lignes[u])
        if u == ():
            row[nc] = 1
        if not E.ajoute(row):
            if verbeux:
                print(f"  pas de certificat ({time.time()-t0:.1f} s)", flush=True)
            return None
    x = E.solution()
    cert = [(cols[c], v) for c, v in x.items()]
    if verbeux:
        print(f"  certificat : {len(cert)} termes ({time.time()-t0:.1f} s)", flush=True)
    return cert


def dual(S, p, D, verbeux=True):
    """Témoin L : L(1) = 1, L(m f) = 0 pour deg(m f) <= D. Renvoie dict monôme -> valeur."""
    t0 = time.time()
    cols = S.colonnes(D)
    mons = {}
    prods = []
    for (m, i, j) in cols:
        pr = {u: c % p for u, c in S.produit(m, i, j).items() if c % p}
        prods.append(pr)
        for u in pr:
            mons.setdefault(u, None)
    mons.setdefault((), None)
    ordre = sorted(mons, key=lambda u: (-len(u), u))
    idx = {u: k for k, u in enumerate(ordre)}
    nv = len(ordre)
    if verbeux:
        print(f"  dual D={D} : {len(cols)} contraintes, {nv} inconnues ({time.time()-t0:.1f} s)", flush=True)
    E = Elim(p, nv)
    E.ajoute({idx[()]: 1, nv: 1})
    for pr in prods:
        if not E.ajoute({idx[u]: v for u, v in pr.items()}):
            if verbeux:
                print(f"  pas de témoin ({time.time()-t0:.1f} s)", flush=True)
            return None
    x = E.solution()
    L = {ordre[k]: v for k, v in x.items()}
    if verbeux:
        print(f"  témoin : support {len(L)} ({time.time()-t0:.1f} s)", flush=True)
    return L


def ecrire_cert(S, p, D, cert, chemin):
    data = {"n": S.n, "N": S.N, "p": p, "D": D,
            "certificat": [[[S.nom(v) for v in m], i, j, c] for ((m, i, j), c) in cert]}
    with open(chemin, "w") as fh:
        json.dump(data, fh)


def ecrire_dual(S, p, D, L, chemin):
    data = {"n": S.n, "N": S.N, "p": p, "D": D,
            "temoin": [[[S.nom(v) for v in u], c] for u, c in L.items()]}
    with open(chemin, "w") as fh:
        json.dump(data, fh)


if __name__ == "__main__":
    p, n, N, D = map(int, sys.argv[1:5])
    S = Sys(n, N)
    sortie = None
    if "--sortie" in sys.argv:
        sortie = sys.argv[sys.argv.index("--sortie") + 1]
    if "--dual" in sys.argv:
        L = dual(S, p, D)
        if L is not None and sortie:
            ecrire_dual(S, p, D, L, sortie)
    else:
        cert = primal(S, p, D)
        if cert is not None and sortie:
            ecrire_cert(S, p, D, cert, sortie)
