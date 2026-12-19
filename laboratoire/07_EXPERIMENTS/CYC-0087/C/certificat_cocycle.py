"""Construit et verifie EXACTEMENT (sur Z) le certificat du cocycle des pas descendants.

Pour G_{k,r} on construit des multiplicateurs entiers g_p (p dans P(G)) tels que
    sum_p g_p * p  =  2*T(C_0) - n          (identite dans Z[x], sans reduction)
avec deg(g_p * p) <= 3 pour tout p, ou
    t(u->v) = sum_a x_{u,a} x_{v,a-1}   (pas "descendant" : c(v) = c(u) - 1 mod 3)
    T(C_0)  = sum_j t((v_j,0) -> (v_{j+1},0))  (le cycle de base, n = 2k+1 aretes).
Reduite modulo 2, l'identite devient sum_p g_p p = -n = 1 : refutation NS de degre 3 sur F_2.
Le programme verifie l'identite terme a terme par developpement complet des polynomes.
Usage : python3 certificat_cocycle.py kmax rmax
"""
import sys
from commun import graphe, X, pmul, padd, deg, ax_S, ax_A, ax_U, axiomes


def t(u, v):
    return {tuple(sorted((X(u, a), X(v, a - 1)))): 1 for a in range(3)}


def phi(u, w):
    # valeur de t(u->v)+t(v->w) sur un 2-chemin propre, fonction de c(u), c(w) seulement
    p = {}
    for a in range(3):
        m = tuple(sorted((X(u, a), X(w, a))))
        p[m] = p.get(m, 0) + 1
        m = tuple(sorted((X(u, a), X(w, a + 1))))
        p[m] = p.get(m, 0) + 2
    return p


def Xsum(v):
    return {(X(v, a),): 1 for a in range(3)}


def cert_E1(u, v):
    """t(u->v)+t(v->u)-1 = X_u * S_v + S_u - sum_a A_{uv,a}."""
    L = []
    labS_v, S_v = ax_S(v)
    labS_u, S_u = ax_S(u)
    L.append((labS_v, Xsum(u)))
    L.append((labS_u, {(): 1}))
    for a in range(3):
        lab, _ = ax_A(u, v, a)
        L.append((lab, {(): -1}))
    return L


def cert_E2(u, v, w, E):
    """t(u->v)+t(v->w)-Phi(u,w) comme combinaison d'axiomes, multiplicateurs de degre <= 1."""
    assert tuple(sorted((u, v))) in E and tuple(sorted((v, w))) in E
    L = []
    _, S_u = ax_S(u); _, S_v = ax_S(v); _, S_w = ax_S(w)
    L.append((('S', w), {m: -c for m, c in t(u, v).items()}))
    L.append((('S', u), {m: -c for m, c in t(v, w).items()}))
    L.append((('S', v), phi(u, w)))
    # reste : sum_{a,b,c} coef(a,b,c) x_ua x_vb x_wc, ou coef s'annule si b != a et b != c
    for a in range(3):
        for b in range(3):
            for c in range(3):
                coef = (1 if b == (a - 1) % 3 else 0) + (1 if c == (b - 1) % 3 else 0)
                coef -= (1 if c == a else 0) + (2 if c == (a + 1) % 3 else 0)
                if coef == 0:
                    continue
                if b == a:
                    L.append((ax_A(u, v, a)[0], {(X(w, c),): coef}))
                elif b == c:
                    L.append((ax_A(v, w, b)[0], {(X(u, a),): coef}))
                else:
                    raise AssertionError('identite locale fausse')
    return L


def construire(k, r):
    n, N, z, s, E = graphe(k, r)
    Eset = set(E)
    L = []
    W = [s(j % n, 0) for j in range(2 * n)]  # marche fermee 2C_0 (indices cycliques)

    def remplacer(W, parite, nouveau):
        W2 = list(W)
        for j in range(2 * n):
            if j % 2 == parite:
                W2[j] = nouveau(j)
        for j in range(2 * n):
            if j % 2 == parite:
                a, b, c = W[j - 1], W[j], W[(j + 1) % (2 * n)]
                b2 = W2[j]
                L.extend(cert_E2(a, b, c, Eset))
                L.extend((lab, {m: -cc for m, cc in g.items()}) for lab, g in cert_E2(a, b2, c, Eset))
        return W2

    for niveau in range(1, r + 1):
        W = remplacer(W, niveau % 2, lambda j, lv=niveau: s(j % n, lv))
    W = remplacer(W, (r + 1) % 2, lambda j: z)
    # marche en etoile : sommets de niveau r separes par z
    for j in range(2 * n):
        if W[j] != z:
            L.extend(cert_E1(z, W[j]))
    return n, N, E, L


def verifier(k, r):
    n, N, E, L = construire(k, r)
    P = axiomes(N, E)
    total = {}
    dmax = 0
    G = {}
    for lab, g in L:
        G[lab] = padd(G.get(lab, {}), g)
    for lab, g in G.items():
        if not g:
            continue
        gp = pmul(g, P[lab])
        dmax = max(dmax, deg(gp))
        total = padd(total, gp)
    _, _, _, s, _ = graphe(k, r)
    cible = {}
    for j in range(n):
        for m, c in t(s(j, 0), s(j + 1, 0)).items():
            cible[m] = cible.get(m, 0) + 2 * c
    cible[()] = -n
    ok = (padd(total, cible, -1) == {})
    nonnuls = sum(1 for g in G.values() if g)
    mod2 = {m: c % 2 for m, c in total.items() if c % 2}
    return ok, dmax, nonnuls, mod2 == {(): 1}


if __name__ == '__main__':
    kmax, rmax = int(sys.argv[1]), int(sys.argv[2])
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            ok, d, nn, f2 = verifier(k, r)
            print(f'k={k} r={r}: identite exacte sur Z={ok}  max deg(g_p p)={d}  '
                  f'multiplicateurs non nuls={nn}  reduction mod 2 egale a 1 : {f2}')
