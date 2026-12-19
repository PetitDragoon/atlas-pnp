"""CYC-0098 · expérimentateur · contrôle exact d'un témoin dual, par le support.

Témoin au degré Dp : forme linéaire L sur les monômes de degré <= Dp, donnée par son support
(format canonique, voir conv.py). Il interdit tout certificat de degré Dp si
  (1) L(1) != 0 (mod p ; sur Z si p = 0) ;
  (2) L(m f_ij) = 0 pour tout monôme m de degré <= Dp - 2 et tout couple (i, j),
avec f_ij = sum_k x_ik y_kj - delta_ij reconstruit à partir de n et N seuls.
En effet, appliquer L à sum g_ij f_ij = 1 avec deg g_ij <= Dp - 2 donnerait 0 = L(1).

Complétude du contrôle par le support. L(m f_ij) = sum_k L(m x_ik y_kj) - delta_ij L(m).
Ce nombre ne peut être non nul que si l'un des monômes m x_ik y_kj, ou m (quand i = j),
est dans le support S. Le programme engendre donc :
  - pour chaque s de S et chaque façon d'écrire s = m * x_ik * y_kj (un x de ligne i et de
    colonne k, un y de ligne k et de colonne j, présents dans s), le couple (m, i, j) ;
  - pour chaque s de S de degré <= Dp - 2 et chaque i, le couple (s, i, i).
Tout couple non engendré a tous ses termes hors de S, donc vaut 0. Les couples engendrés ont
deg m <= Dp - 2, puisque deg s <= Dp (contrôlé). Chaque couple engendré est recalculé en entier.

Usage : python3 -I temoin.py fichier [--decale k] [--mod p]
  --mod p : réduit modulo p un témoin entier (p = 0 dans le fichier).
  --decale k : contrôle volontairement faux (Dp + k), pour le contrôle négatif.
Sortie : une ligne JSON.
"""
import json
import sys
import time


def lire(chemin, mod=None):
    fh = open(chemin)
    n, N, p, Dp, t = map(int, fh.readline().split())
    if mod is not None:
        assert p == 0, "--mod ne s'applique qu'à un témoin entier"
        p = mod
    L = {}
    for ligne in fh:
        x = ligne.split()
        if not x:
            continue
        v, d = int(x[0]), int(x[1])
        m = tuple(sorted(map(int, x[2:2 + d])))
        assert len(m) == d
        if p:
            v %= p
        if v:
            L[m] = (L.get(m, 0) + v) % p if p else L.get(m, 0) + v
    return n, N, p, Dp, L


def main():
    chemin = sys.argv[1]
    decale = int(sys.argv[sys.argv.index("--decale") + 1]) if "--decale" in sys.argv else 0
    mod = int(sys.argv[sys.argv.index("--mod") + 1]) if "--mod" in sys.argv else None
    t0 = time.time()
    n, N, p, Dp, L = lire(chemin, mod)
    Dp += decale
    NX = N * n

    def var(v):
        if v < NX:
            return ("x", v // n, v % n)
        w = v - NX
        return ("y", w // N, w % N)

    def x(i, k):
        return i * n + k

    def y(k, j):
        return NX + k * N + j

    deg_ok = all(len(m) <= Dp for m in L)
    un = L.get((), 0)
    couples = set()
    for s in L:
        if len(s) <= Dp - 2:
            for i in range(N):
                couples.add((s, i, i))
        vs = [var(v) for v in s]
        xs = {}
        ys = {}
        for pos, (t, a, b) in enumerate(vs):
            if t == "x":
                xs.setdefault((a, b), pos)
            else:
                ys.setdefault((a, b), pos)
        for (i, k), px in xs.items():
            for (k2, j), py in ys.items():
                if k2 != k:
                    continue
                m = list(s)
                del m[max(px, py)]
                del m[min(px, py)]
                couples.add((tuple(m), i, j))
    echecs = 0
    exemple = None
    for m, i, j in couples:
        if len(m) > Dp - 2:
            continue
        tot = 0
        for k in range(n):
            u = tuple(sorted(m + (x(i, k), y(k, j))))
            tot += L.get(u, 0)
        if i == j:
            tot -= L.get(m, 0)
        if p:
            tot %= p
        if tot:
            echecs += 1
            if exemple is None:
                exemple = (m, i, j, tot)
    ok = deg_ok and un != 0 and echecs == 0
    print(json.dumps({"fichier": chemin, "n": n, "N": N, "p": p, "Dp": Dp, "support": len(L),
                      "L(1)": un, "deg_support_ok": deg_ok, "couples_controles": len(couples),
                      "echecs": echecs, "exemple_echec": str(exemple) if exemple else None,
                      "secondes": round(time.time() - t0, 1),
                      "verdict": "VERIFIE" if ok else "REJETE"}, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
