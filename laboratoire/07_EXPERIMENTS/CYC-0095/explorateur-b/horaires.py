"""Le schéma par horaires (manuscrit, section 2.7, étapes 1 à 4, tel que transcrit dans l'énoncé figé),
écrit en coordonnées de variables (L13), et sa lecture dans le modèle (L14, L15).

Les points sont t = 1, ..., Q ; au point t le groupe g est { v : a_v(t) = g } et alpha_t(e) = d_e(t).
Les horaires sont des tuples de longueur Q à valeurs dans range(r) ; la position t (1-indexée) est a[t-1].
"""
from fractions import Fraction as Fr
from algebre import (pmul, padd, pscale, pnorm, peval, rank, rref, row_space_basis, solve)
from modele import occurrences


def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)


def E_ens(u, w, Q):
    """E_{u,w} = { t : a_w(t) != d_u(t) } ; u = (a_u, d_u)."""
    return [t for t in range(1, Q + 1) if w[0][t - 1] != u[1][t - 1]]


def phi(u, w, Q):
    p = [Fr(1)]
    for s in E_ens(u, w, Q):
        p = pmul(p, [Fr(1), Fr(-1, s)])
    return p


def admissible(u, w, Rs, Q):
    return len(E_ens(u, w, Q)) <= Rs - 1


def M0_zero(labs, Rs, Q):
    return {}


def M0_identite(labs, Rs, Q):
    """M0[u,u] = 1 quand c'est permis (dist(a_u, d_u) <= R_s - 1)."""
    return {(u, u): Fr(1) for u in labs if admissible(u, u, Rs, Q)}


def M0_cliques(labs, Rs, Q):
    """Partition gloutonne de B' en cliques bidirigées ; I - M0 vaut J sur chaque clique (rang 1)."""
    M = M0_identite(labs, Rs, Q)
    Bp = [u for u in labs if not admissible(u, u, Rs, Q)]
    reste = list(Bp)
    while reste:
        K = [reste.pop(0)]
        for w in list(reste):
            if all(admissible(x, w, Rs, Q) and admissible(w, x, Rs, Q) for x in K):
                K.append(w)
                reste.remove(w)
        for x in K:
            for y in K:
                if x != y:
                    M[(x, y)] = Fr(-1)
    return M


def construit(clauses, n, r, Q, Rs, a, d, choix_M0='cliques'):
    occ = occurrences(clauses)
    lab = [(a[v], d[e]) for (e, v) in occ]
    labs = sorted(set(lab))
    idx = {u: i for i, u in enumerate(labs)}
    # copies
    copie = []
    vus = {}
    for o, u in enumerate(lab):
        copie.append(vus.get(u, 0))
        vus[u] = vus.get(u, 0) + 1
    h = max(vus.values())
    M0 = {'zero': M0_zero, 'identite': M0_identite, 'cliques': M0_cliques}[choix_M0](labs, Rs, Q)
    for (u, w), val in M0.items():
        assert admissible(u, w, Rs, Q)
    L = len(labs)
    IM = [[Fr(int(i == j)) - M0.get((labs[i], labs[j]), Fr(0)) for j in range(L)] for i in range(L)]
    C = row_space_basis(IM, L)
    c = len(C)
    # occupant[(copie, label)] = occurrence
    occupant = {(copie[o], lab[o]): o for o in range(len(occ))}
    # formes en coordonnées de variables (L13)
    formes = []
    for o, (e, v) in enumerate(occ):
        u = lab[o]
        k = copie[o]
        P = [[] for _ in range(n)]
        for (kk, w), o2 in occupant.items():
            if kk != k:
                continue
            v2 = occ[o2][1]
            coef = padd([Fr(int(u == w)) - M0.get((u, w), Fr(0))], pscale(M0.get((u, w), Fr(0)), phi(u, w, Q)))
            P[v2] = padd(P[v2], coef)
        formes.append(P)
    # groupes, affectations
    X = list(range(1, Q + 1))
    groupes = {}
    alpha = {}
    for t in X:
        G = [[v for v in range(n) if a[v][t - 1] == g] for g in range(r)]
        groupes[t] = G
        alpha[t] = [d[e][t - 1] for e in range(len(clauses))]
    # mesures : lignes de C appliquées à chaque copie, restreintes à chaque groupe
    espaces = {}
    for t in X:
        espaces[t] = []
        for g, S in enumerate(groupes[t]):
            vecs = []
            for k in range(h):
                for j in range(c):
                    vec = [Fr(0)] * len(S)
                    for i_v, v in enumerate(S):
                        for (kk, w), o2 in occupant.items():
                            if kk == k and occ[o2][1] == v:
                                vec[i_v] += C[j][idx[w]]
                    if any(vec):
                        vecs.append(vec)
            espaces[t].append(row_space_basis(vecs, len(S)) if vecs else [])
    sch = dict(n=n, occ=occ, X=[Fr(t) for t in X], groupes={Fr(t): groupes[t] for t in X},
               alpha={Fr(t): alpha[t] for t in X}, espaces={Fr(t): espaces[t] for t in X}, formes=formes)
    info = dict(h=h, c=c, nb_labels=L, r=r, rhc=r * h * c, M0=M0, labs=labs)
    return sch, info


def recuperation_hermite(M, Rmod, Q):
    """Ordre q commun et existence de Λ exacte jusqu'au degré M*Rmod (résolution exacte)."""
    D = M * Rmod
    q = -(-(D + 1) // Q) - 1
    pts = list(range(1, Q + 1))
    # inconnues w_{t,j}, j <= q ; équations : monômes T^i, i = 0..D
    cols = [(t, j) for t in pts for j in range(q + 1)]
    A = []
    b = []
    for i in range(D + 1):
        row = []
        for (t, j) in cols:
            if j > i:
                row.append(Fr(0))
            else:
                f = 1
                for l in range(j):
                    f *= (i - l)
                row.append(Fr(f) * Fr(t) ** (i - j))
        A.append(row)
        b.append(Fr(int(i == 0)))
    sol = solve(A, b, len(cols))
    return q, sol is not None
