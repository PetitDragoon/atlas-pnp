"""CYC-0098 · B · développe un certificat H-équivariant écrit par certificat_H.c.

Entrée : "n N p D nl |H|" puis "i j lambda d v1..vd" (représentants (m, i, j)).
Sortie : certificat explicite g_{ij} = (1/|H|) sum_h sum_O lambda_O [h(i_O, j_O) = (i, j)] h.m_O,
au format JSON nommé, à contrôler par verifier.py (qui ignore tout de H).
H est reconstruit ici : décalages cycliques des indices extérieurs, transpositions (0 1)(2 3)...
des indices intérieurs, et tau : x_{a,b} <-> y_{b,a}, f_{ij} -> f_{ji}.
Usage : python3 -I etendre_H.py entree.lam sortie.cert.json [texte]   (texte : format de verif_cert.c)
"""
import sys
import json

lignes = open(sys.argv[1]).read().split("\n")
n, N, p, D, nl, NH = map(int, lignes[0].split())
nt = n // 2
G = []
for s in range(N):
    for msk in range(1 << nt):
        for t in range(2):
            pi = list(range(n))
            for b in range(nt):
                if msk >> b & 1:
                    pi[2 * b], pi[2 * b + 1] = 2 * b + 1, 2 * b
            G.append((s, pi, t))
assert len(G) == NH and NH % p != 0
inv_H = pow(NH % p, p - 2, p)


def nom(v):
    if v < N * n:
        return ("x", v // n, v % n)
    w = v - N * n
    return ("y", w // N, w % N)


def agir(h, var):
    s, pi, t = h
    typ, a, b = var
    if typ == "x":  # x_{i,k}
        i, k = a, b
        img = ("x", (i + s) % N, pi[k])
    else:  # y_{k,j}
        k, j = a, b
        img = ("y", pi[k], (j + s) % N)
    if t:
        img = ("y", img[2], img[1]) if img[0] == "x" else ("x", img[2], img[1])
    return img


g = {}
for l in lignes[1:]:
    if not l:
        continue
    v = list(map(int, l.split()))
    i, j, lam, d = v[:4]
    m = [nom(x) for x in v[4:4 + d]]
    c = lam * inv_H % p
    for h in G:
        s, pi, t = h
        ii, jj = (i + s) % N, (j + s) % N
        if t:
            ii, jj = jj, ii
        mm = tuple(sorted(agir(h, x) for x in m))
        dd = g.setdefault((ii, jj), {})
        dd[mm] = (dd.get(mm, 0) + c) % p
if len(sys.argv) > 3 and sys.argv[3] == "texte":
    with open(sys.argv[2], "w") as fh:
        nbt = sum(1 for dd in g.values() for c in dd.values() if c)
        fh.write(f"{n} {N} {p} {D} {nbt}\n")
        idx = lambda x: x[1] * n + x[2] if x[0] == "x" else N * n + x[1] * N + x[2]
        for (i, j), dd in sorted(g.items()):
            for mm, c in dd.items():
                if c:
                    fh.write(f"{i} {j} {c} {len(mm)} " + " ".join(str(idx(x)) for x in mm) + "\n")
else:
    data = {"n": n, "N": N, "p": p, "D": D, "nature": "certificat",
            "g": [{"i": i, "j": j, "termes": [[[list(x) for x in mm], c] for mm, c in dd.items() if c]}
                  for (i, j), dd in sorted(g.items())]}
    json.dump(data, open(sys.argv[2], "w"))
print(sys.argv[2], sum(1 for dd in g.values() for c in dd.values() if c), "termes")
