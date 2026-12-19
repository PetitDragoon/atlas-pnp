"""CYC-0098 · explorateur A : vérification exacte d'un certificat, sans passer par ns_xy.

Lit un JSON {"n","N","p","D","certificat": [[monôme (liste de noms), i, j, coeff], ...]}.
Reconstruit f_ij = sum_k x[i][k] y[k][j] - delta_ij à partir des noms, développe sum g_ij f_ij
modulo p (p = 0 : sur Z), exige que la somme vaille exactement 1 et que deg(g f) <= D.

Noms de variables : "x3.1" (x[3][1]) ou, ancien format, "x31".
Usage : python3 -I verif_cert.py fichier.json
"""
import json
import sys


def lit_nom(s):
    t = s[0]
    if "." in s:
        a, b = s[1:].split(".")
    else:
        a, b = s[1], s[2]
    return (t, int(a), int(b))


def main(chemin):
    d = json.load(open(chemin))
    n, N, p, D = d["n"], d["N"], d["p"], d["D"]
    tot = {}
    degmax = 0
    for mono, i, j, c in d["certificat"]:
        m = [lit_nom(v) for v in mono]
        for v in m:
            assert (v[0] == "x" and 0 <= v[1] < N and 0 <= v[2] < n) or \
                   (v[0] == "y" and 0 <= v[1] < n and 0 <= v[2] < N), v
        termes = [(tuple(sorted(m + [("x", i, k), ("y", k, j)])), 1) for k in range(n)]
        if i == j:
            termes.append((tuple(sorted(m)), -1))
        for u, e in termes:
            degmax = max(degmax, len(u))
            v = tot.get(u, 0) + c * e
            if p:
                v %= p
            if v:
                tot[u] = v
            else:
                tot.pop(u, None)
    ok = (tot == {(): 1}) and degmax <= D
    print(json.dumps({"fichier": chemin, "p": p, "n": n, "N": N, "D": D,
                      "termes": len(d["certificat"]), "deg_max_gf": degmax,
                      "somme_vaut_1": tot == {(): 1}, "ok": ok}, ensure_ascii=False))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1]) else 1)
