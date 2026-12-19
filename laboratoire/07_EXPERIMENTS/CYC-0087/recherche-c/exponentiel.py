"""Seconde recherche avec les mots de C (CYC-0087).

Controle : le graphe de transfert T_r de C coincide avec le sous-graphe induit du graphe
exponentiel K3^H_r sur {f : f(r) != 0}, ou H_r est le chemin 0-1-...-r avec une boucle en 0
(description du cone de Stiebitz comme produit tensoriel G x H_r suivi de la contraction
du niveau r en z). On verifie aussi la bipartition de T_r pour r <= rmax, et qu'une marche
fermee de longueur n dans T_r existe si et seulement si G_{k,r} a une 3-coloration avec
c(z)=0 (compte par trace de A^n, pour de petits k).
Usage : python3 -I exponentiel.py rmax kmax
Bibliotheque standard seulement.
"""
import itertools
import sys


def T_C(r):
    """T_r selon la definition de C (transfert.py)."""
    cols = [c for c in itertools.product(range(3), repeat=r + 1) if c[r] != 0]
    def compat(a, b):
        if a[0] == b[0]:
            return False
        return all(a[i] != b[i + 1] and b[i] != a[i + 1] for i in range(r))
    return cols, {(a, b) for a in cols for b in cols if compat(a, b)}


def T_exp(r):
    """Graphe exponentiel K3^H : f ~ g ssi pour tout arc (x,y) de H, f(x) != g(y)."""
    arcs_H = [(0, 0)] + [(i, i + 1) for i in range(r)] + [(i + 1, i) for i in range(r)]
    fs = [f for f in itertools.product(range(3), repeat=r + 1) if f[r] != 0]
    return fs, {(f, g) for f in fs for g in fs if all(f[x] != g[y] for x, y in arcs_H)}


def biparti(sommets, aretes):
    adj = {s: [] for s in sommets}
    for a, b in aretes:
        adj[a].append(b)
    col = {}
    for s in sommets:
        if s in col or not adj[s]:
            continue
        col[s] = 0
        pile = [s]
        while pile:
            u = pile.pop()
            for w in adj[u]:
                if w not in col:
                    col[w] = 1 - col[u]
                    pile.append(w)
                elif col[w] == col[u]:
                    return False
    return True


def marches_fermees(sommets, aretes, n):
    idx = {s: i for i, s in enumerate(sommets)}
    N = len(sommets)
    A = [[0] * N for _ in range(N)]
    for a, b in aretes:
        A[idx[a]][idx[b]] = 1
    # trace de A^n par produits successifs (petits cas)
    P = [row[:] for row in A]
    for _ in range(n - 1):
        P = [[sum(P[i][k] * A[k][j] for k in range(N) if P[i][k]) for j in range(N)] for i in range(N)]
    return sum(P[i][i] for i in range(N))


if __name__ == '__main__':
    rmax, kmax = int(sys.argv[1]), int(sys.argv[2])
    for r in range(1, rmax + 1):
        s1, e1 = T_C(r)
        s2, e2 = T_exp(r)
        print(f"r={r}: |V|={len(s1)} |E|={len(e1)//2} egal_exponentiel={s1 == s2 and e1 == e2} "
              f"biparti={biparti(s1, e1)} boucles={sum(1 for a, b in e1 if a == b)}")
    for r in range(1, min(rmax, 2) + 1):
        s, e = T_C(r)
        for k in range(1, kmax + 1):
            n = 2 * k + 1
            print(f"  r={r} n={n}: marches fermees de longueur n = {marches_fermees(s, e, n)}"
                  f" ; longueur 2n (controle pair) = {marches_fermees(s, e, 2 * n)}")
