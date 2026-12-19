"""CYC-0098 · auditeur : contrôle d'une forme l du lemme 3.1, écrit pour l'audit.

S_N = F_p[d_{i,k}] / (d_{i,k} d_{j,k} : i != j), i pigeon dans [N], k trou dans [n] ; r_i = sum_k d_{i,k}.
On exige l(mu (r_i - r_1)) = 0 pour tout monôme mu de S_N de degré e - 1 non nul dans S_N et tout i,
et l(r_1^e) != 0, où r_1^e est développé par produits successifs dans S_N.

Monôme : tuple trié de couples (pigeon, trou), avec répétitions (exposants > 1 admis).
Format lu (celui des fichiers du cycle) : une ligne par monôme, une case par trou « pigeon:exposant »
(pigeons comptés depuis 1, « 0:0 » si le trou est vide), puis la valeur.

  python3 -I verif_php_auditeur.py fichier[.gz] n N p e
"""
import gzip
import sys
from itertools import combinations_with_replacement


def lire(ch, n, N, p, e):
    l = {}
    f = gzip.open(ch, "rt") if ch.endswith(".gz") else open(ch)
    for ligne in f:
        if ligne.startswith("#") or not ligne.strip():
            continue
        conf, val = ligne.split()
        cases = conf.split(",")
        assert len(cases) == n
        mono = []
        for k, c in enumerate(cases):
            i, a = map(int, c.split(":"))
            if a:
                assert 1 <= i <= N
                mono += [(i - 1, k)] * a
        assert len(mono) == e
        t = tuple(sorted(mono))
        assert t not in l, "monôme répété"
        l[t] = int(val) % p
    return {t: v for t, v in l.items() if v}


def vivant(mono):
    occ = {}
    for i, k in mono:
        if occ.setdefault(k, i) != i:
            return False
    return True


def main():
    ch, n, N, p, e = sys.argv[1], *map(int, sys.argv[2:6])
    l = lire(ch, n, N, p, e)
    assert all(vivant(t) for t in l), "valeur sur un monôme nul dans S_N"
    var = [(i, k) for i in range(N) for k in range(n)]
    nb = echecs = 0
    for mu in combinations_with_replacement(var, e - 1):
        if not vivant(mu):
            continue

        def l_r(i):
            s = 0
            for k in range(n):
                t = tuple(sorted(mu + ((i, k),)))
                if vivant(t):
                    s += l.get(t, 0)
            return s % p

        v1 = l_r(0)
        for i in range(1, N):
            nb += 1
            if (l_r(i) - v1) % p:
                echecs += 1
    # r_1^e par produits successifs
    poly = {(): 1}
    for _ in range(e):
        nv = {}
        for t, c in poly.items():
            for k in range(n):
                u = tuple(sorted(t + ((0, k),)))
                nv[u] = (nv.get(u, 0) + c) % p
        poly = nv
    cible = sum(c * l.get(t, 0) for t, c in poly.items()) % p
    ok = echecs == 0 and cible != 0
    print(f"{ch} : n={n} N={N} p={p} e={e} support={len(l)} relations={nb} echecs={echecs} l(r1^e)={cible} ok={ok}")
    sys.exit(0 if ok else 1)


main()
