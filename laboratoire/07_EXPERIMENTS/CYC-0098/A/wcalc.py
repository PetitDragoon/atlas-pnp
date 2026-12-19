"""CYC-0098 · explorateur A : le calcul « par blocs » (w-calcul).

Inconnues : w_{S,R} = det(Y_{S,R}) det(X_{R,S}) pour S ⊆ [n], R ⊆ [N], |S| = |R| <= K
(bi-mineurs ; w_{∅,∅} = 1). Ils sont linéairement indépendants (supports disjoints).
Pour tout bloc B ⊆ [N], le sous-système X_B Y^B = I_B est du même type (n termes, |B| lignes) ;
par Cauchy–Binet, ses discriminants mixtes sont d^B_S = sum_{R ⊆ B, |R| = |S|} w_{S,R}.
Relation (B, S, j), de degré 2(|S| + j) (lemme 2 appliqué au sous-système B) :
    sum_{T ⊆ [n]∖S, |T|=j} d^B_{S∪T}  -  C(|B| - |S|, j) d^B_S   ∈  J.
Le w-calcul au cran K est incompatible  =>  certificat de degré <= 2K (même preuve que le
théorème A). Le d-calcul est le cas B = [N].

Usage : python3 -I wcalc.py p n [N] [Kmax] [--blocs tailles,...]
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebre import Elim, binom


def masques(n, k):
    res = []
    for c in combinations(range(n), k):
        m = 0
        for a in c:
            m |= 1 << a
        res.append(m)
    return res


def systeme(p, n, N, K, tailles=None):
    rels = []
    Smasks = {k: masques(n, k) for k in range(K + 1)}
    for b in range(1, N + 1):
        if tailles is not None and b not in tailles:
            continue
        for B in combinations(range(N), b):
            Rm = {k: [] for k in range(K + 1)}
            for k in range(min(K, b) + 1):
                for c in combinations(B, k):
                    m = 0
                    for i in c:
                        m |= 1 << i
                    Rm[k].append(m)
            for s in range(K):
                for S in Smasks[s]:
                    comp = [a for a in range(n) if not (S >> a) & 1]
                    for j in range(1, K - s + 1):
                        if s + j > b:
                            break
                        row = {}
                        for T in combinations(comp, j):
                            ST = S
                            for a in T:
                                ST |= 1 << a
                            for R in Rm[s + j]:
                                key = (ST, R)
                                row[key] = (row.get(key, 0) + 1) % p
                        cf = binom(b - s, j) % p
                        if cf:
                            for R in Rm[s]:
                                key = (S, R) if S else "UN"
                                row[key] = (row.get(key, 0) - cf) % p
                        row = {k: v for k, v in row.items() if v}
                        if row:
                            rels.append(((B, S, j), row))
    return rels


def certificat(p, n, N, K, tailles=None):
    rels = systeme(p, n, N, K, tailles)
    nr = len(rels)
    lignes = {}
    for r, (_, row) in enumerate(rels):
        for k, c in row.items():
            lignes.setdefault(k, {})[r] = c
    E = Elim(p, nr)
    cles = [k for k in lignes if k != "UN"]
    cles.sort(key=lambda k: -bin(k[0]).count("1"))
    for k in cles:
        if not E.ajoute(dict(lignes[k])):
            return None, nr
    row = dict(lignes.get("UN", {}))
    row[nr] = 1
    if not E.ajoute(row):
        return None, nr
    x = E.solution()
    return [(rels[r][0], v) for r, v in x.items()], nr


if __name__ == "__main__":
    p, n = int(sys.argv[1]), int(sys.argv[2])
    args = [a for a in sys.argv[3:] if not a.startswith("--")]
    N = int(args[0]) if len(args) > 0 else n + 1
    Kmax = int(args[1]) if len(args) > 1 else n
    tailles = None
    if "--blocs" in sys.argv:
        tailles = set(int(t) for t in sys.argv[sys.argv.index("--blocs") + 1].split(","))
    for K in range(1, Kmax + 1):
        lam, nr = certificat(p, n, N, K, tailles)
        if lam is not None:
            blocs = sorted(set(len(B) for (B, S, j), _ in lam))
            print(f"p={p} n={n} N={N} : certificat au cran K={K} (degré {2*K}), "
                  f"{len(lam)} relations sur {nr}, tailles de blocs utilisées {blocs}", flush=True)
            break
        else:
            print(f"   p={p} n={n} N={N} K={K} : compatible ({nr} relations)", flush=True)
    else:
        print(f"p={p} n={n} N={N} : w-calcul compatible jusqu'au cran {Kmax}")
