"""CYC-0098 · auditeur : vérificateur écrit pour l'audit, sans reprendre le code des explorateurs.

Monômes codés en vecteurs d'exposants sur les 2nN variables :
  x_{i,k} -> indice i*n + k ;  y_{k,j} -> indice N*n + k*N + j  (indices depuis 0).
Les équations f_ij = sum_k x_ik y_kj - delta_ij sont reconstruites à partir de (n, N) seuls.

  python3 -I verif_auditeur.py cert FICHIER.json   # format A : {"n","N","p","D","certificat":[[noms,i,j,c],...]}
  python3 -I verif_auditeur.py tem  FICHIER.json   # format A : {"n","N","p","D","temoin":[[noms,c],...]}, D = degré exclu

cert : développe sum g_ij f_ij mod p (p = 0 : sur Z), exige la somme 1 et max deg(g f) <= D ;
       rapporte aussi le degré effectivement atteint.
tem  : exige L(1) != 0 et L(m f_ij) = 0 pour tout monôme m de degré <= D - 2. Le contrôle est
       complet par le support : L(m f_ij) ne peut différer de 0 que si m x_ik y_kj ou m (i = j)
       est dans le support. Les couples (m, i, j) candidats sont engendrés depuis le support,
       par division, puis chaque L(m f_ij) est recalculé en entier.
"""
import json
import sys


def code(nom, n, N):
    t = nom[0]
    a, b = (nom[1:].split(".") if "." in nom else (nom[1], nom[2]))
    a, b = int(a), int(b)
    if t == "x":
        assert 0 <= a < N and 0 <= b < n
        return a * n + b
    assert t == "y" and 0 <= a < n and 0 <= b < N
    return N * n + a * N + b


def vec(noms, n, N):
    v = [0] * (2 * n * N)
    for s in noms:
        v[code(s, n, N)] += 1
    return v


def red(c, p):
    return c % p if p else c


def cert(d):
    n, N, p, D = d["n"], d["N"], d["p"], d["D"]
    tot = {}
    degmax = 0
    for noms, i, j, c in d["certificat"]:
        c = red(c, p)
        if not c:
            continue
        v = vec(noms, n, N)
        degmax = max(degmax, sum(v) + 2)
        for k in range(n):
            w = list(v)
            w[i * n + k] += 1
            w[N * n + k * N + j] += 1
            t = tuple(w)
            tot[t] = red(tot.get(t, 0) + c, p)
        if i == j:
            t = tuple(v)
            tot[t] = red(tot.get(t, 0) - c, p)
    reste = {t: c for t, c in tot.items() if c}
    un = tuple([0] * (2 * n * N))
    ok = reste == {un: 1} and degmax <= D
    return {"n": n, "N": N, "p": p, "D_annonce": D, "termes": len(d["certificat"]),
            "deg_max_gf": degmax, "monomes_non_nuls": len(reste), "somme_vaut_1": reste == {un: 1}, "ok": ok}


def tem(d):
    n, N, p, D = d["n"], d["N"], d["p"], d["D"]
    L = {}
    for noms, c in d["temoin"]:
        t = tuple(vec(noms, n, N))
        L[t] = red(L.get(t, 0) + c, p)
    L = {t: c for t, c in L.items() if c}
    nv = 2 * n * N
    un = tuple([0] * nv)
    cand = set()
    for u in L:
        for i in range(N):
            for k in range(n):
                a = i * n + k
                if u[a] == 0:
                    continue
                for j in range(N):
                    b = N * n + k * N + j
                    if u[b] == 0:
                        continue
                    m = list(u)
                    m[a] -= 1
                    m[b] -= 1
                    cand.add((tuple(m), i, j))
            cand.add((u, i, i))
    echecs = 0
    nb = 0
    for m, i, j in cand:
        if sum(m) > D - 2:
            continue
        nb += 1
        s = 0
        for k in range(n):
            w = list(m)
            w[i * n + k] += 1
            w[N * n + k * N + j] += 1
            s += L.get(tuple(w), 0)
        if i == j:
            s -= L.get(m, 0)
        if red(s, p):
            echecs += 1
    l1 = L.get(un, 0)
    return {"n": n, "N": N, "p": p, "degre_exclu": D, "support": len(L), "L(1)": l1,
            "couples_controles": nb, "echecs": echecs, "ok": bool(l1) and echecs == 0}


if __name__ == "__main__":
    mode, ch = sys.argv[1], sys.argv[2]
    d = json.load(open(ch))
    r = cert(d) if mode == "cert" else tem(d)
    r["fichier"] = ch
    print(json.dumps(r, ensure_ascii=False))
    sys.exit(0 if r["ok"] else 1)
