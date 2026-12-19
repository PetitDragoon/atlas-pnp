"""CYC-0098 · explorateur A : certificat explicite du théorème B (« retenue de Lucas »).

N = n + 1 = m p^T + c avec 1 <= c < p^T, 1 <= m <= p - 1. On pose K = m p^T, A = {0, ..., c-1}.
Pour S ⊆ A, Phi_S(B) = coefficient de prod_{a in S} t_a dans e_K(B + sum_{a in S} (t_a - 1) U_a),
où U_a = x[.,a] y[a,.]. Le théorème B dit :
    sum_{S ⊆ A} (-1)^{|S|} ( Phi_S(XY) - Phi_S(I) ) = -1   (mod p),
et chaque Phi_S(XY) - Phi_S(I) s'écrit sum g_ij f_ij avec deg(g f) <= 2K.

Construction des g : on développe Phi_S(I + F) en indéterminées formelles F_ij, on retire la
partie de degré 0 en F, on rattache chaque monôme à son premier facteur F_ij, et l'on remplace
les autres F par f(x, y). Le certificat obtenu est écrit en JSON puis vérifié par verif_cert.py,
qui ne réutilise rien de ce programme.

Usage : python3 -I cert_B.py p n [--determinant] [--sortie fichier.json]   (p = 0 : sur Z)
"""

import json
import os
import sys
import time
from itertools import combinations, permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def chiffres(N, p):
    T = 0
    while p ** (T + 1) <= N:
        T += 1
    m, c = divmod(N, p ** T)
    return T, m, c


def signe(perm):
    s, vu = 1, [False] * len(perm)
    for i in range(len(perm)):
        if not vu[i]:
            j, L = i, 0
            while not vu[j]:
                vu[j] = True
                j = perm[j]
                L += 1
            if L % 2 == 0:
                s = -s
    return s


def red(v, p):
    return v % p if p else v


def construit(p, n, determinant=False):
    """Psi = sum_{S ⊆ A} (-1)^|S| (Phi_S(I+F) - Phi_S(I)), en indéterminées F.
    determinant=True : K = N, A = vide (certificat déterminantiel, valable sur Z)."""
    N = n + 1
    if determinant:
        K, A = N, []
    else:
        T, m, c = chiffres(N, p)
        assert T >= 1 and c >= 1, "théorème B : N ne doit pas être de la forme m p^T"
        K = m * p ** T
        A = list(range(c))
    vx = lambda i, k: i * n + k
    vy = lambda k, j: N * n + k * N + j
    Psi = {}
    for s in range(len(A) + 1):
        for S in combinations(A, s):
            sg = (-1) ** s
            full = (1 << s) - 1
            pos = {a: q for q, a in enumerate(S)}

            def entree(u, v):
                L = []
                if u == v:
                    L.append((1, 0, (), ()))
                L.append((1, 0, (u * N + v,), ()))
                for a in S:
                    xy = tuple(sorted((vx(u, a), vy(a, v))))
                    L.append((1, 1 << pos[a], (), xy))
                    L.append((-1, 0, (), xy))
                return L

            for P in combinations(range(N), K):
                # déterminant de B_PP par programmation dynamique sur les colonnes utilisées
                etat = {0: {(0, (), ()): 1}}
                for r in range(K):
                    nouv = {}
                    for used, poly in etat.items():
                        for q in range(K):
                            if used >> q & 1:
                                continue
                            # signe : nombre de colonnes déjà utilisées à droite de q
                            inv = bin(used >> (q + 1)).count("1")
                            sgn = -1 if inv % 2 else 1
                            dst = nouv.setdefault(used | (1 << q), {})
                            for (tm, Fs, xs), cf in poly.items():
                                for (c2, t2, F2, x2) in entree(P[r], P[q]):
                                    if tm & t2:
                                        continue
                                    key = (tm | t2, tuple(sorted(Fs + F2)), tuple(sorted(xs + x2)))
                                    v = red(dst.get(key, 0) + sgn * cf * c2, p)
                                    if v:
                                        dst[key] = v
                                    else:
                                        dst.pop(key, None)
                    etat = nouv
                for (tm, Fs, xs), cf in etat[(1 << K) - 1].items():
                    if tm != full or not Fs:
                        continue
                    key = (Fs, xs)
                    v = red(Psi.get(key, 0) + sg * cf, p)
                    if v:
                        Psi[key] = v
                    else:
                        Psi.pop(key, None)
    return N, K, Psi


def vers_certificat(p, n, N, Psi):
    """Rattache chaque monôme à son premier F et remplace les autres F par f(x,y)."""
    vx = lambda i, k: i * n + k
    vy = lambda k, j: N * n + k * N + j
    fpoly = {}
    for e in range(N * N):
        i, j = divmod(e, N)
        d = {}
        for k in range(n):
            d[tuple(sorted((vx(i, k), vy(k, j))))] = 1
        if i == j:
            d[()] = red(-1, p)
        fpoly[e] = d
    g = {}
    for (Fs, xs), cf in Psi.items():
        e0, reste = Fs[0], Fs[1:]
        cur = {xs: cf}
        for e in reste:
            nxt = {}
            for mono, a in cur.items():
                for mono2, b in fpoly[e].items():
                    key = tuple(sorted(mono + mono2))
                    nxt[key] = red(nxt.get(key, 0) + a * b, p)
            cur = {k: v for k, v in nxt.items() if v}
        dst = g.setdefault(e0, {})
        for mono, a in cur.items():
            v = red(dst.get(mono, 0) + a, p)
            if v:
                dst[mono] = v
            else:
                dst.pop(mono, None)
    return g


def constante(p, n, N, g):
    vx = lambda i, k: i * n + k
    vy = lambda k, j: N * n + k * N + j
    tot = {}
    for e, poly in g.items():
        i, j = divmod(e, N)
        for mono, a in poly.items():
            for k in range(n):
                key = tuple(sorted(mono + (vx(i, k), vy(k, j))))
                tot[key] = red(tot.get(key, 0) + a, p)
            if i == j:
                tot[mono] = red(tot.get(mono, 0) - a, p)
    tot = {k: v for k, v in tot.items() if v}
    return tot


def nom(n, N, v):
    if v < N * n:
        return f"x{v // n}.{v % n}"
    w = v - N * n
    return f"y{w // N}.{w % N}"


if __name__ == "__main__":
    p, n = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    det = "--determinant" in sys.argv
    N, K, Psi = construit(p, n, det)
    print(f"p={p} n={n} N={N} K={K} : Psi a {len(Psi)} monômes ({time.time()-t0:.1f} s)", flush=True)
    g = vers_certificat(p, n, N, Psi)
    nt = sum(len(v) for v in g.values())
    print(f"  multiplicateurs : {nt} termes ({time.time()-t0:.1f} s)", flush=True)
    tot = constante(p, n, N, g)
    assert list(tot) == [()], f"la somme n'est pas constante : {len(tot)} monômes"
    cst = tot[()]
    if p:
        inv = pow(cst, p - 2, p)
    else:
        assert cst in (1, -1)
        inv = cst
    print(f"  sum g f = {cst} (mod {p}) ; normalisé par {inv} ({time.time()-t0:.1f} s)", flush=True)
    if "--sortie" in sys.argv:
        ch = sys.argv[sys.argv.index("--sortie") + 1]
        cert = []
        for e, poly in sorted(g.items()):
            i, j = divmod(e, N)
            for mono, a in poly.items():
                cert.append([[nom(n, N, v) for v in mono], i, j, red(a * inv, p)])
        json.dump({"n": n, "N": N, "p": p, "D": 2 * K, "construction": "déterminant" if det else "théorème B",
                   "certificat": cert}, open(ch, "w"))
        print(f"  écrit {ch} ({len(cert)} termes)")
