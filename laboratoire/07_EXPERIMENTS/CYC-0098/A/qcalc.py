"""CYC-0098 · explorateur A : le d-calcul « avec coordonnées » (Q-calcul).

Pour S ⊆ [n] et Q ⊆ [N], d_{S,Q} = det( (sum_{i ∉ Q} y_{.,i} x_{i,.})_{S,S} ) est le
discriminant mixte des U_a (a ∈ S) et des projections E_qq (q ∈ Q). On a d_{∅,Q} = 1
et d_{S,Q} = 0 si |S| + |Q| > N. Relation (S, Q, j), de degré 2(|S| + j) :
    sum_{T ⊆ [n]∖S, |T| = j} d_{S∪T, Q}  -  sum_{R ⊆ [N]∖Q, |R| = j} d_{S, Q∪R}   ∈  J.
(Pour Q = ∅ et sommée sur les R, elle redonne la relation (S, j) du d-calcul.)

Q-calcul au cran K : inconnues z_{S,Q} (1 <= |S| <= K), la constante 1 pour S = ∅,
relations (S, Q, j) avec |S| + j <= K. Incompatible  =>  certificat de degré <= 2K.

Usage : python3 -I qcalc.py p n [N] [Kmax]
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebre import Elim


def masques(n, kmax):
    res = []
    for s in range(kmax + 1):
        for c in combinations(range(n), s):
            m = 0
            for a in c:
                m |= 1 << a
            res.append(m)
    return res


def pc(m):
    return bin(m).count("1")


def systeme(p, n, N, K):
    """Renvoie (variables, relations). Variable = (S, Q) avec S != 0 ; constante = 'UN'."""
    Ss = masques(n, K)
    Qs = masques(N, N)
    rels = []
    for S in Ss:
        s = pc(S)
        if s > K - 1:
            continue
        compS = [a for a in range(n) if not (S >> a) & 1]
        for Q in Qs:
            q = pc(Q)
            if s + q > N:
                continue
            compQ = [i for i in range(N) if not (Q >> i) & 1]
            for j in range(1, K - s + 1):
                if s + q + j > N:
                    break
                row = {}
                for T in combinations(compS, j):
                    m = S
                    for a in T:
                        m |= 1 << a
                    key = (m, Q)
                    row[key] = (row.get(key, 0) + 1) % p
                for R in combinations(compQ, j):
                    m = Q
                    for i in R:
                        m |= 1 << i
                    key = "UN" if S == 0 else (S, m)
                    row[key] = (row.get(key, 0) - 1) % p
                row = {k: v for k, v in row.items() if v}
                if row:
                    rels.append(((S, Q, j), row))
    return rels


def certificat(p, n, N, K):
    rels = systeme(p, n, N, K)
    nr = len(rels)
    lignes = {}
    for r, (_, row) in enumerate(rels):
        for k, c in row.items():
            lignes.setdefault(k, {})[r] = c
    E = Elim(p, nr)
    cles = [k for k in lignes if k != "UN"]
    cles.sort(key=lambda k: (-pc(k[0]), -pc(k[1])))
    for k in cles:
        if not E.ajoute(dict(lignes[k])):
            return None, nr
    row = dict(lignes.get("UN", {}))
    row[nr] = 1
    if not E.ajoute(row):
        return None, nr
    x = E.solution()
    lam = [(rels[r][0], v) for r, v in x.items()]
    return lam, nr


def verifie_formel(p, n, N, lam):
    tot = {}
    for (S, Q, j), l in lam:
        compS = [a for a in range(n) if not (S >> a) & 1]
        compQ = [i for i in range(N) if not (Q >> i) & 1]
        for T in combinations(compS, j):
            m = S
            for a in T:
                m |= 1 << a
            if pc(m) + pc(Q) <= N:
                tot[(m, Q)] = (tot.get((m, Q), 0) + l) % p
        for R in combinations(compQ, j):
            m = Q
            for i in R:
                m |= 1 << i
            key = "UN" if S == 0 else (S, m)
            if S == 0 or pc(S) + pc(m) <= N:
                tot[key] = (tot.get(key, 0) - l) % p
    return {k: v for k, v in tot.items() if v}


if __name__ == "__main__":
    p, n = int(sys.argv[1]), int(sys.argv[2])
    N = int(sys.argv[3]) if len(sys.argv) > 3 else n + 1
    Kmax = int(sys.argv[4]) if len(sys.argv) > 4 else n
    for K in range(1, Kmax + 1):
        lam, nr = certificat(p, n, N, K)
        if lam is not None:
            tot = verifie_formel(p, n, N, lam)
            assert list(tot) == ["UN"], tot
            print(f"p={p} n={n} N={N} : certificat au cran K={K} (degré {2*K}), "
                  f"{len(lam)} relations sur {nr}, constante {tot['UN']}")
            break
    else:
        print(f"p={p} n={n} N={N} : Q-calcul compatible jusqu'au cran {Kmax}")
