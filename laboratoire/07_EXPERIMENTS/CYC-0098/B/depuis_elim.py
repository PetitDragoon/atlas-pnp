"""Convertit un certificat écrit par elim.c en JSON nommé (pour verifier.py).
Usage : python3 -I depuis_elim.py cert.txt sortie.cert.json"""
import sys, json
lignes = open(sys.argv[1]).read().split("\n")
_, n, N, p, D, nt = lignes[0].split()
n, N, p, D = int(n), int(N), int(p), int(D)
def nom(v):
    if v < N * n:
        return ["x", v // n, v % n]
    w = v - N * n
    return ["y", w // N, w % N]
g = {}
for l in lignes[1:]:
    if not l:
        continue
    t = list(map(int, l.split()))
    i, j, c, d = t[:4]
    g.setdefault((i, j), []).append([[nom(v) for v in t[4:4 + d]], c])
json.dump({"n": n, "N": N, "p": p, "D": D, "nature": "certificat",
           "g": [{"i": i, "j": j, "termes": tt} for (i, j), tt in sorted(g.items())]}, open(sys.argv[2], "w"))
print(sys.argv[2], sum(len(v) for v in g.values()), "termes")
