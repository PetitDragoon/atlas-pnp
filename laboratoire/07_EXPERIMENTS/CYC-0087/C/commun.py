"""Objets communs : graphe G_{k,r} = M_r(C_{2k+1}) et systeme P(G) (codage de l'enonce CYC-0087).

Couleurs internes a dans {0,1,2} (= couleurs 1,2,3 de l'enonce). Variable x_{v,a} -> indice 3*v + a.
Polynome = dict {monome (tuple trie d'indices, repetitions permises) : coefficient entier}.
"""


def graphe(k, r):
    n = 2 * k + 1
    N = n * (r + 1) + 1
    z = N - 1
    sommet = lambda v, i: (v % n) + i * n
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset((sommet(v, 0), sommet(w, 0))))
        for i in range(r):
            E.add(frozenset((sommet(v, i), sommet(w, i + 1))))
            E.add(frozenset((sommet(w, i), sommet(v, i + 1))))
        E.add(frozenset((z, sommet(v, r))))
    E = sorted(tuple(sorted(e)) for e in E)
    assert len(E) == n * (2 * r + 2), (len(E), n * (2 * r + 2))
    return n, N, z, sommet, E


def X(v, a):
    return 3 * v + (a % 3)


def pmul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(sorted(m1 + m2))
            out[m] = out.get(m, 0) + c1 * c2
    return {m: c for m, c in out.items() if c}


def padd(p, q, s=1):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, 0) + s * c
    return {m: c for m, c in out.items() if c}


def deg(p):
    return max((len(m) for m in p), default=-1)


# Axiomes de P(G), etiquetes
def ax_S(v):
    p = {(X(v, a),): 1 for a in range(3)}
    p[()] = -1
    return ('S', v), p


def ax_A(u, v, a):
    return ('A', min(u, v), max(u, v), a % 3), {tuple(sorted((X(u, a), X(v, a)))): 1}


def ax_U(v, a, b):
    a, b = sorted((a % 3, b % 3))
    return ('U', v, a, b), {(X(v, a), X(v, b)): 1}


def ax_B(v, a):
    return ('B', v, a % 3), {(X(v, a), X(v, a)): 1, (X(v, a),): -1}


def axiomes(N, E):
    P = {}
    for v in range(N):
        for a in range(3):
            lab, p = ax_B(v, a); P[lab] = p
        lab, p = ax_S(v); P[lab] = p
        for a in range(3):
            for b in range(a + 1, 3):
                lab, p = ax_U(v, a, b); P[lab] = p
    for (u, v) in E:
        for a in range(3):
            lab, p = ax_A(u, v, a); P[lab] = p
    return P
