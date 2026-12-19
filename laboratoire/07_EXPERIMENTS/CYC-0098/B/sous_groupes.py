"""CYC-0098 · B · témoins invariants et certificats équivariants sous un sous-groupe H de G.

H au choix :
  ext     : S_{n+1} (permutations simultanées des lignes de X et des colonnes de Y) ;
  ext+t   : S_{n+1} x <tau> ;
  int     : S_n (colonnes de X et lignes de Y) ;
  tout    : S_{n+1} x S_n x <tau>.
Un témoin H-invariant trouvé est un témoin ; un certificat H-équivariant trouvé est un certificat
(aucune condition sur p). Si p ne divise pas |H|, l'un des deux existe toujours (moyenne).
Énumération explicite de tous les monômes (graduation complète) : petits n seulement.
Usage : python3 -I sous_groupes.py n p D groupe
  -> cherche un certificat H-équivariant de degré D et un témoin H-invariant au degré D.
"""
import sys
import time
from itertools import permutations
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import ns


def canonique(n, groupe):
    N = n + 1
    perms_int = list(permutations(range(n))) if groupe in ("int", "tout") else [tuple(range(n))]
    avec_tau = groupe in ("ext+t", "tout")
    avec_ext = groupe in ("ext", "ext+t", "tout")

    def lignes(m, marks, sw, pk):
        ex = [[0] * n for _ in range(N)]
        ey = [[0] * n for _ in range(N)]
        for v in m:
            t, a, b = ns.nom_var(n, v)
            if t == "x":
                ex[a][b] += 1
            else:
                ey[b][a] += 1
        if sw:
            ex, ey = ey, ex
        rows = []
        for a in range(N):
            mk = ()
            if marks is not None:
                i, j = marks
                mk = (int(a == i), int(a == j)) if not sw else (int(a == j), int(a == i))
            rows.append(tuple((ex[a][pk[k]], ey[a][pk[k]]) for k in range(n)) + (mk,))
        return rows

    def canon(m, marks=None):
        best = None
        for sw in ((0, 1) if avec_tau else (0,)):
            for pk in perms_int:
                rows = lignes(m, marks, sw, pk)
                key = tuple(sorted(rows)) if avec_ext else tuple(rows)
                if best is None or key < best:
                    best = key
        return best
    return canon


def ordre(n, groupe):
    from math import factorial
    o = 1
    if groupe in ("ext", "ext+t", "tout"):
        o *= factorial(n + 1)
    if groupe in ("int", "tout"):
        o *= factorial(n)
    if groupe in ("ext+t", "tout"):
        o *= 2
    return o


def systemes(n, p, D, groupe):
    canon = canonique(n, groupe)
    cols = ns.construire(n, D)  # couples (m, i, j)
    # orbites de couples
    orb_c = {}
    for (m, i, j) in cols:
        orb_c.setdefault(canon(m, (i, j)), []).append((m, i, j))
    # orbites de monômes (lignes) : tous les monômes de poids nul de degré <= D
    orb_m = {}
    idx_m = {}
    for (m, i, j) in cols:
        for (u, c) in ns.produit(n, m, i, j):
            if u not in idx_m:
                k = canon(u)
                if k not in orb_m:
                    orb_m[k] = len(orb_m)
                idx_m[u] = orb_m[k]
    return canon, orb_c, orb_m, idx_m


def certificat_equivariant(n, p, D, groupe):
    canon, orb_c, orb_m, idx_m = systemes(n, p, D, groupe)
    # matrice : colonne O -> vecteur sur orbites de monômes, coefficient du représentant
    rep_m = {}
    for u, o in idx_m.items():
        rep_m.setdefault(o, u)
    reps = set(rep_m.values())
    un = idx_m[()]
    colonnes = []
    for key, membres in orb_c.items():
        v = {}
        for (m, i, j) in membres:
            for (u, c) in ns.produit(n, m, i, j):
                if u in reps:
                    o = idx_m[u]
                    v[o] = (v.get(o, 0) + c) % p
        v = {a: b for a, b in v.items() if b}
        colonnes.append(v)
    # 1 (sur l'orbite {1}) dans l'image ?
    piv = {}
    for v in colonnes:
        r = dict(v)
        while r:
            c = max(r)
            if c in piv:
                f = r[c]
                for a, b in piv[c].items():
                    w = (r.get(a, 0) - f * b) % p
                    if w:
                        r[a] = w
                    else:
                        r.pop(a, None)
            else:
                inv = pow(r[c], p - 2, p)
                piv[c] = {a: b * inv % p for a, b in r.items()}
                break
    # réduire e_un
    r = {un: 1}
    while r:
        c = max(r)
        if c not in piv:
            return False, len(orb_c), len(orb_m)
        f = r[c]
        for a, b in piv[c].items():
            w = (r.get(a, 0) - f * b) % p
            if w:
                r[a] = w
            else:
                r.pop(a, None)
    return True, len(orb_c), len(orb_m)


def temoin_invariant(n, p, D, groupe):
    canon, orb_c, orb_m, idx_m = systemes(n, p, D, groupe)
    un = idx_m[()]
    lignes = []
    for key, membres in orb_c.items():
        (m, i, j) = membres[0]
        row = {}
        for (u, c) in ns.produit(n, m, i, j):
            o = idx_m[u]
            row[o] = (row.get(o, 0) + c) % p
        row = {a: b for a, b in row.items() if b}
        if row:
            lignes.append(row)
    piv = {}
    for row in lignes:
        r = dict(row)
        while r:
            c = max(r, key=lambda z: (z != un, z))
            if c in piv:
                f = r[c]
                for a, b in piv[c].items():
                    w = (r.get(a, 0) - f * b) % p
                    if w:
                        r[a] = w
                    else:
                        r.pop(a, None)
            else:
                inv = pow(r[c], p - 2, p)
                piv[c] = {a: b * inv % p for a, b in r.items()}
                break
    return (un not in piv), len(orb_c), len(orb_m)


if __name__ == "__main__":
    n, p, D, groupe = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    t0 = time.time()
    c, nc, nm = certificat_equivariant(n, p, D, groupe)
    t = temoin_invariant(n, p, D, groupe)[0]
    print(f"n={n} p={p} D={D} H={groupe} |H|={ordre(n, groupe)} (p|H : {ordre(n, groupe) % p == 0}) : "
          f"{nc} orbites de couples, {nm} orbites de monômes ; certificat équivariant : {c} ; "
          f"témoin invariant : {t} ({time.time()-t0:.1f} s)")
