#!/usr/bin/env python3
"""CYC-0095 · Expérience du rédacteur, version 2 : rejoue les contrôles finis de la démonstration
laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md (copie corrigée de experience.py ; contrôles C16 à C18 ajoutés
en réponse aux objections O5 et O9 de la critique ; C15 corrigé pour O1 et O4).

Bibliothèque standard seulement. Arithmétique exacte (entiers, fractions) partout, sauf C15
(évaluation numérique des planchers, en flottants, marquée comme telle).

Commande, depuis la racine du projet :
    python3 -B laboratoire/07_EXPERIMENTS/CYC-0095/experience_v2.py > laboratoire/07_EXPERIMENTS/CYC-0095/sortie_experience_v2.txt

Contrôles :
  C1  chute de rang (L1) et inégalité des familles (L4) sur des matrices de polynômes exactes
  C2  rang par blocs, forme fine (L3'), sur des configurations à un point qui vérifient (3)
  C3  absorption à d lignes : la borne ⌊kR/(k−d)⌋ est atteinte par une vraie absorption ; mineur de la source
  C4  nombre de conditions de Hermite : Λ existe si et seulement si Σ_t (q_t + 1) ≥ D + 1
  C5  inégalités probabilistes du plancher en n^{2/3} (étapes 4 et 5) sur des lois exactes
  C6  famille aléatoire sur de petites conceptions : indépendance, Σ_h E Z_h = −ρ_t, minoration de D_t ;
      et Σ_t E ch(t) ≤ πnR sur un schéma valide
  C7  matrices d'incidence (K4, Fano, Petersen), mélange et lemme de coupe à groupes de taille bornée
  C8  largeur d'arbre exacte des graphes primaux et minorant γ₀n/(12+γ₀)
  C9  schéma par horaires : formes en variables, (3), P(0) = e_v, degré, caractère statique, coefficient
      propre, ρ^min ≤ ρ^C ≤ Σ_g min(|S|, hc) ≤ min(n, rhc), ρ^C ≥ rang(E − A(0)), récupération de Hermite
  C10 critère linéaire et son dual ; une ligne « somme » par groupe
  C11 petits cas de la question 4 : minorant (L3' + L4, toutes les familles), majorant (schéma par perte
      vérifié), schéma par horaires au même degré
  C12 lemme de rang des matrices creuses (Turán, Caro–Wei)
  C13 profil qui arrête l'argument par familles aléatoires : E(Z_h)_+ calculé exactement sur des groupes équilibrés
  C14 arithmétique des étapes 7 et 8 du plancher en n^{2/3} (fractions, valeurs tirées au hasard)
  C15 évaluation numérique des planchers (flottants) ; arrondis des constantes contrôlés en entiers
  C16 étapes 3 à 8 sur de grandes conceptions concrètes (n = 150 à 450), lois marginales exactes (O9)
  C17 lemmes 3 et 4 et étape 1 sur de vrais schémas à espaces de mesure non coordonnés (O9)
  C18 minorant du schéma par horaires valable pour toute M0 admissible sur les instances de B (O5)
"""
import sys
import time
import random
import itertools
import math
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
ECHECS = []


def rapport(nom, ok, detail=''):
    print(f'  [{"OK" if ok else "ÉCHEC"}] {nom}' + (f' — {detail}' if detail else ''), flush=True)
    if not ok:
        ECHECS.append(nom)


# =============================================================== polynômes (coefficients, degré croissant)
def pnorm(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return pnorm([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pscale(c, p):
    return pnorm([c * x for x in p])


def pmul(p, q):
    if not p or not q:
        return []
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return pnorm(r)


def peval(p, x):
    s = Fr(0)
    for c in reversed(p):
        s = s * x + c
    return s


def pdeg(p):
    p = pnorm(p)
    return len(p) - 1 if p else -1


def pdivlin(p, t):
    """Division par (T − t) : (quotient, reste)."""
    p = pnorm(p)
    if not p:
        return [], Fr(0)
    n = len(p) - 1
    q = [Fr(0)] * n
    acc = Fr(0)
    for i in range(n, -1, -1):
        acc = acc * t + p[i]
        if i > 0:
            q[i - 1] = acc
    return pnorm(q), acc


def ord_at(p, t):
    p = pnorm(p)
    if not p:
        return math.inf
    k = 0
    while True:
        q, r = pdivlin(p, t)
        if r != 0:
            return k
        p = q
        k += 1


def pinterp(xs, ys):
    """Interpolation de Newton exacte."""
    n = len(xs)
    coef = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    p = [coef[-1]]
    for i in range(n - 2, -1, -1):
        p = padd(pmul(p, [-xs[i], Fr(1)]), [coef[i]])
    return pnorm(p)


def facteur(points):
    """Π_{t ∈ points} (1 − T/t)."""
    p = [Fr(1)]
    for t in points:
        p = pmul(p, [Fr(1), Fr(-1) / t])
    return p


# =============================================================== algèbre linéaire exacte
def rank(M):
    A = [list(r) for r in M]
    if not A:
        return 0
    m = len(A[0])
    rk = 0
    for c in range(m):
        piv = None
        for i in range(rk, len(A)):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        for i in range(rk + 1, len(A)):
            if A[i][c] != 0:
                f = A[i][c] / pv
                A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
        if rk == len(A):
            break
    return rk


def row_basis(M):
    """Base (lignes échelonnées) de l'espace des lignes."""
    A = [list(r) for r in M if any(x != 0 for x in r)]
    if not A:
        return []
    m = len(A[0])
    rk = 0
    for c in range(m):
        piv = None
        for i in range(rk, len(A)):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        A[rk] = [x / pv for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
        if rk == len(A):
            break
    return A[:rk]


def nullspace(M, m):
    """Base du noyau {x : M x = 0}, x ∈ ℚ^m."""
    B = row_basis(M) if M else []
    piv = []
    for r in B:
        for c in range(m):
            if r[c] != 0:
                piv.append(c)
                break
    libres = [c for c in range(m) if c not in piv]
    base = []
    for f in libres:
        x = [Fr(0)] * m
        x[f] = Fr(1)
        for r, c in zip(B, piv):
            x[c] = -r[f]
        base.append(x)
    return base


def resout_ou_certifie(A, b):
    """Résout A x = b. Renvoie ('sol', x) ou ('dual', y) avec yA = 0 et y·b ≠ 0."""
    mrows = len(A)
    ncols = len(A[0]) if A else 0
    M = [list(A[i]) + [b[i]] + [Fr(int(i == j)) for j in range(mrows)] for i in range(mrows)]
    rk = 0
    pivs = []
    for c in range(ncols):
        piv = None
        for i in range(rk, mrows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [x / pv for x in M[rk]]
        for i in range(mrows):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[rk])]
        pivs.append(c)
        rk += 1
    for i in range(rk, mrows):
        if M[i][ncols] != 0:
            return 'dual', M[i][ncols + 1:]
    x = [Fr(0)] * ncols
    for i, c in enumerate(pivs):
        x[c] = M[i][ncols]
    return 'sol', x


def det(M):
    A = [list(r) for r in M]
    k = len(A)
    d = Fr(1)
    for c in range(k):
        piv = None
        for i in range(c, k):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fr(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for i in range(c + 1, k):
            if A[i][c] != 0:
                f = A[i][c] / A[c][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return d


def pmat_eval(P, t):
    return [[peval(p, t) for p in row] for row in P]


def pmat_det(P, D):
    """Déterminant d'une matrice de polynômes de degré total ≤ D, par interpolation exacte."""
    xs = [Fr(i) for i in range(D + 1)]
    ys = [det(pmat_eval(P, x)) for x in xs]
    return pinterp(xs, ys)


def dans_span(base, v):
    if not any(x != 0 for x in v):
        return True
    if not base:
        return False
    return rank(base + [v]) == rank(base)


# =============================================================== formules
K4 = [[0, 1, 2], [1, 2, 3], [0, 2, 3], [0, 1, 3]]
FANO = [[0, 1, 3], [1, 2, 4], [2, 3, 5], [3, 4, 6], [4, 5, 0], [5, 6, 1], [6, 0, 2]]
DISJ = [[0, 1, 2], [3, 4, 5]]
CHAINE = [[0, 1, 2], [1, 2, 3], [2, 3, 4], [0, 3, 4]]
PET_ADJ = {0: [1, 4, 5], 1: [0, 2, 6], 2: [1, 3, 7], 3: [2, 4, 8], 4: [3, 0, 9],
           5: [0, 7, 8], 6: [1, 8, 9], 7: [2, 9, 5], 8: [3, 5, 6], 9: [4, 6, 7]}
PETERSEN = [sorted(PET_ADJ[x]) for x in range(10)]


def occurrences(clauses):
    return [(e, v) for e, c in enumerate(clauses) for v in c]


# =============================================================== schémas : (3), espaces minimaux
def groupe_de(groupes, n):
    g = [None] * n
    for h, S in enumerate(groupes):
        for v in S:
            g[v] = h
    return g


def restriction(vec, S):
    return [vec[x] for x in S]


def verifie_schema(sch):
    """Condition (3) avec les espaces donnés, P(0) = e_v, degré ≤ R. Renvoie (violations, ok_P0_deg)."""
    n, occ, R = sch['n'], sch['occ'], sch['R']
    viol = 0
    for t in sch['X']:
        G = sch['groupes'][t]
        for o, (e, v) in enumerate(occ):
            val = [peval(p, t) for p in sch['formes'][o]]
            for h, S in enumerate(G):
                if h == sch['alpha'][t][e]:
                    continue
                if not dans_span(sch['espaces'][t][h], restriction(val, S)):
                    viol += 1
    ok = True
    for o, (e, v) in enumerate(occ):
        P = sch['formes'][o]
        for x in range(n):
            if peval(P[x], 0) != int(x == v):
                ok = False
            if pdeg(P[x]) > R:
                ok = False
    return viol, ok


def espaces_minimaux(sch):
    """Plus petits espaces qui rendent (3) vraie pour les formes données ; dimensions par point."""
    esp = {}
    rho = []
    for t in sch['X']:
        G = sch['groupes'][t]
        esp[t] = []
        tot = 0
        for h, S in enumerate(G):
            vecs = []
            for o, (e, v) in enumerate(sch['occ']):
                if sch['alpha'][t][e] != h:
                    vecs.append(restriction([peval(p, t) for p in sch['formes'][o]], S))
            B = row_basis(vecs) if vecs else []
            esp[t].append(B)
            tot += len(B)
        rho.append(tot)
    return esp, rho


def chute_fine(sch, F, t, dims):
    """ch_F(t) = Σ_h (m_h − d_h − b_h)_+ et la borne Σ_h min(m_h, d_h + b_h)."""
    G = sch['groupes'][t]
    g = groupe_de(G, sch['n'])
    m = [0] * len(G)
    b = [0] * len(G)
    for o in F:
        e, v = sch['occ'][o]
        m[g[v]] += 1
        b[sch['alpha'][t][e]] += 1
    borne = sum(min(m[h], dims[h] + b[h]) for h in range(len(G)))
    ch = sum(max(m[h] - dims[h] - b[h], 0) for h in range(len(G)))
    return ch, borne


def matrice_famille(sch, F):
    occ = sch['occ']
    vs = [occ[o][1] for o in F]
    return [[sch['formes'][o][w] for w in vs] for o in F]


# =============================================================== C1 : chute de rang, L4
def poly_alea(rng, R, c0):
    return pnorm([Fr(c0)] + [Fr(rng.randint(-3, 3)) for _ in range(R)])


def C1():
    print('C1 · chute de rang (L1) et inégalité des familles (L4)')
    rng = random.Random(9501)
    n_ok = 0
    n_strict = 0
    nb = 0
    # (a) matrices de rang imposé en t : N = N0 + (T − t) N1, N0 de rang ρ
    for essai in range(120):
        k = rng.randint(1, 4)
        t = rng.choice([Fr(1), Fr(2), Fr(-1), Fr(1, 2), Fr(-3, 2), Fr(3)])
        rho0 = rng.randint(0, k)
        U = [[Fr(rng.randint(-2, 2)) for _ in range(rho0)] for _ in range(k)]
        V = [[Fr(rng.randint(-2, 2)) for _ in range(k)] for _ in range(rho0)]
        N0 = [[sum((U[i][l] * V[l][j] for l in range(rho0)), Fr(0)) for j in range(k)] for i in range(k)]
        N = [[padd([N0[i][j]], pmul([-t, Fr(1)], poly_alea(rng, 1, rng.randint(-2, 2)))) for j in range(k)]
             for i in range(k)]
        d = pmat_det(N, 2 * k)
        if not d:
            continue
        nb += 1
        r = rank(pmat_eval(N, t))
        o = ord_at(d, t)
        if o >= k - r:
            n_ok += 1
        if o > k - r:
            n_strict += 1
    rapport('(T − t)^{k − rang N(t)} divise det N', n_ok == nb, f'{nb} matrices à déterminant non nul, '
            f'ordre strictement plus grand que k − rang dans {n_strict} cas')
    # (b) L4 : N(0) = I, degré ≤ R ; Σ_t (k − rang N(t)) ≤ ord total ≤ kR sur des points construits
    ok = True
    nbm = 0
    for essai in range(80):
        k = rng.randint(2, 4)
        R = rng.randint(1, 2)
        e = rng.randint(1, k)
        m = (k * R) // e
        pts = [Fr(i + 1) * rng.choice([1, -1]) / rng.choice([1, 2]) for i in range(m)]
        pts = list(dict.fromkeys(pts))
        racines = [[] for _ in range(k)]
        pos = 0
        for t in pts:
            for _ in range(e):
                racines[pos % k].append(t)
                pos += 1
        if any(len(r) > R for r in racines):
            continue
        D = [facteur(r) for r in racines]
        P = [[Fr(rng.choice([1, 1, 2, -1, 3])) if i == j else Fr(rng.randint(-1, 1)) for j in range(k)]
             for i in range(k)]
        if det(P) == 0:
            continue
        Pi = inverse(P)
        N = [[pnorm([]) for _ in range(k)] for _ in range(k)]
        for i in range(k):
            for j in range(k):
                acc = []
                for l in range(k):
                    acc = padd(acc, pscale(P[i][l] * Pi[l][j], D[l]))
                N[i][j] = acc
        dN = pmat_det(N, k * R)
        tot = sum(k - rank(pmat_eval(N, t)) for t in pts)
        nbm += 1
        if not (dN and peval(dN, 0) == 1 and pdeg(dN) <= k * R and tot <= k * R
                and all(ord_at(dN, t) >= k - rank(pmat_eval(N, t)) for t in pts)):
            ok = False
    rapport('Σ_t (k − rang N(t)) ≤ deg det N ≤ kR, N(0) = I', ok, f'{nbm} matrices P·D·P⁻¹')


def inverse(P):
    k = len(P)
    M = [list(P[i]) + [Fr(int(i == j)) for j in range(k)] for i in range(k)]
    for c in range(k):
        piv = next(i for i in range(c, k) if M[i][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for i in range(k):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [row[k:] for row in M]


# =============================================================== C2 : rang par blocs (forme fine)
def config_un_point(rng, clauses, n):
    """Une configuration à un point vérifiant (3) : groupes, affectation, espaces, valeurs des formes."""
    occ = occurrences(clauses)
    nbg = rng.randint(1, min(4, n))
    gv = [rng.randrange(nbg) for _ in range(n)]
    G = [[v for v in range(n) if gv[v] == h] for h in range(nbg)]
    G = [S for S in G if S]
    gv = groupe_de(G, n)
    alpha = [rng.randrange(len(G)) for _ in clauses]
    esp = []
    for S in G:
        dd = rng.randint(0, len(S))
        base = row_basis([[Fr(rng.randint(-2, 2)) for _ in S] for _ in range(dd)]) if dd else []
        esp.append(base)
    vals = []
    for (e, v) in occ:
        x = [Fr(0)] * n
        for h, S in enumerate(G):
            if h == alpha[e]:
                for i, w in enumerate(S):
                    x[w] = Fr(rng.randint(-2, 2))
            else:
                if esp[h]:
                    coeffs = [Fr(rng.randint(-2, 2)) for _ in esp[h]]
                    for i, w in enumerate(S):
                        x[w] = sum((c * b[i] for c, b in zip(coeffs, esp[h])), Fr(0))
        vals.append(x)
    return occ, G, gv, alpha, esp, vals


def C2():
    print('C2 · rang par blocs, forme fine (L3\')')
    rng = random.Random(9502)
    nb = 0
    ok = True
    plus_fine = 0
    for essai in range(300):
        cl = rng.choice([K4, FANO, CHAINE])
        n = 1 + max(max(c) for c in cl)
        occ, G, gv, alpha, esp, vals = config_un_point(rng, cl, n)
        # famille de variables distinctes : une occurrence tirée par variable retenue
        F = []
        for v in range(n):
            if rng.random() < 0.7:
                F.append(rng.choice([o for o, (e, w) in enumerate(occ) if w == v]))
        if not F:
            continue
        vs = [occ[o][1] for o in F]
        N = [[vals[o][w] for w in vs] for o in F]
        m = [0] * len(G)
        b = [0] * len(G)
        for o in F:
            e, v = occ[o]
            m[gv[v]] += 1
            b[alpha[e]] += 1
        dims = [len(B) for B in esp]
        fine = sum(min(m[h], dims[h] + b[h]) for h in range(len(G)))
        touches = [h for h in range(len(G)) if m[h] > 0]
        mauvais = sum(1 for o in F if alpha[occ[o][0]] in touches)
        grossiere = mauvais + sum(dims[h] for h in touches)
        nb += 1
        if rank(N) > fine or fine > grossiere:
            ok = False
        if fine < grossiere:
            plus_fine += 1
    rapport('rang N_F(t) ≤ Σ_h min(m_h, d_h + b_h) ≤ mauvais_F(t) + ρ_t(F)', ok,
            f'{nb} configurations ; forme fine strictement meilleure dans {plus_fine}')


# =============================================================== C3 : absorption atteinte
def construction_absorption(k, d, R, P):
    """Famille de k occurrences absorbée par d lignes en m = ⌊kR/(k−d)⌋ points (P constante inversible)."""
    e = k - d
    m = (k * R) // e
    pts = [Fr(i + 1) for i in range(m)]
    racines = [[] for _ in range(k)]
    pos = 0
    for t in pts:
        for _ in range(e):
            racines[pos % k].append(t)
            pos += 1
    D = [facteur(r) for r in racines]
    Pi = inverse(P)
    N = [[[] for _ in range(k)] for _ in range(k)]
    for i in range(k):
        for j in range(k):
            acc = []
            for l in range(k):
                acc = padd(acc, pscale(P[i][l] * Pi[l][j], D[l]))
            N[i][j] = acc
    return pts, racines, N


def C3():
    print('C3 · absorption à d lignes : borne atteinte, vraie absorption, mineur de la source')
    rng = random.Random(9503)
    triplets = [(2, 1, 1), (2, 1, 2), (2, 1, 3), (3, 1, 1), (3, 1, 2), (3, 2, 1), (3, 2, 2), (4, 1, 2),
                (4, 2, 1), (4, 2, 3), (4, 3, 1), (5, 2, 2), (5, 3, 1), (6, 4, 1)]
    ok_all = True
    for (k, d, R) in triplets:
        # P générique : on tire jusqu'à ce que les coefficients propres soient non nuls aux points
        for essai in range(200):
            P = [[Fr(rng.randint(-3, 3)) for _ in range(k)] for _ in range(k)]
            if det(P) == 0:
                continue
            pts, racines, N = construction_absorption(k, d, R, P)
            if all(peval(N[i][i], t) != 0 for i in range(k) for t in pts):
                break
        m = len(pts)
        # schéma : variables v_0..v_{k-1}, z = k ; clauses e_i = {v_i, z} ; groupes {v} et {z} ; α = groupe de z
        n = k + 1
        clauses = [[i, k] for i in range(k)]
        occ = occurrences(clauses)
        formes = []
        for (e, v) in occ:
            if v == k:
                formes.append([[Fr(1)] if x == k else [] for x in range(n)])
            else:
                formes.append([N[v][x] if x < k else [] for x in range(n)])
        groupes = {t: [list(range(k)), [k]] for t in pts}
        alpha = {t: [1] * k for t in pts}
        espaces = {t: [row_basis([[peval(N[i][j], t) for j in range(k)] for i in range(k)]), []] for t in pts}
        sch = dict(n=n, occ=occ, X=pts, groupes=groupes, alpha=alpha, espaces=espaces, formes=formes, R=R)
        viol, okP = verifie_schema(sch)
        dims = [len(espaces[t][0]) for t in pts]
        diag = all(peval(N[i][i], t) != 0 for i in range(k) for t in pts)
        dN = pmat_det(N, k * R)
        tot = sum(k - rank(pmat_eval(N, t)) for t in pts)
        good = (viol == 0 and okP and max(dims) <= d and m == (k * R) // (k - d) and diag and tot <= k * R)
        ok_all &= good
        print(f'    (k, d, R) = {(k, d, R)} : m = {m} points = ⌊kR/(k−d)⌋, max dim = {max(dims)}, '
              f'(3) violations = {viol}, P(0) = e_v et deg ≤ R : {okP}, coefficients propres non nuls : {diag}, '
              f'Σ chutes = {tot} ≤ kR = {k * R}')
    rapport('borne ⌊kR/(k−d)⌋ atteinte sans perte de variable', ok_all, f'{len(triplets)} triplets')
    # mineur de la source pour k = 2
    ok = True
    for essai in range(100):
        R = rng.randint(1, 3)
        N = [[poly_alea(rng, R, int(i == j)) for j in range(2)] for i in range(2)]
        dN = pmat_det(N, 2 * R)
        mineur = padd(pmul(N[0][0], N[1][1]), pscale(Fr(-1), pmul(N[0][1], N[1][0])))
        if pnorm(dN) != pnorm(mineur) or peval(dN, 0) != 1 or pdeg(dN) > 2 * R:
            ok = False
    rapport('k = 2 : det N_F = c·c′ − p·p′ (mineur de Dias et Lima), vaut 1 en 0, degré ≤ 2R', ok, '100 tirages')
    # même variable : deux occurrences de v, une ligne e_v, aucune perte, en tout point
    clauses = [[0, 1], [0, 2]]
    occ = occurrences(clauses)
    n = 3
    pts = [Fr(i) for i in range(1, 11)]
    formes = [[[Fr(1)] if x == v else [] for x in range(n)] for (e, v) in occ]
    groupes = {t: [[0], [1], [2]] for t in pts}
    alpha = {t: [1, 2] for t in pts}
    espaces = {t: [[[Fr(1)]], [], []] for t in pts}
    sch = dict(n=n, occ=occ, X=pts, groupes=groupes, alpha=alpha, espaces=espaces, formes=formes, R=0)
    viol, okP = verifie_schema(sch)
    rapport('deux occurrences d\'une même variable logées par une ligne en 10 points, R = 0', viol == 0 and okP)


# =============================================================== C4 : conditions de Hermite
def hermite_existe(pts, qs, D):
    """Existe-t-il Λ sur les données (f^{(j)}(t))_{j ≤ q_t} avec Λ(f) = f(0) pour deg f ≤ D ?"""
    cols = [(t, j) for t, q in zip(pts, qs) for j in range(q + 1)]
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
                row.append(Fr(f) * t ** (i - j))
        A.append(row)
        b.append(Fr(int(i == 0)))
    st, _ = resout_ou_certifie(A, b)
    return st == 'sol'


def C4():
    print('C4 · nombre de conditions de Hermite (L5\')')
    rng = random.Random(9504)
    ok = True
    nb = 0
    for essai in range(150):
        Q = rng.randint(1, 4)
        pts = []
        while len(pts) < Q:
            t = Fr(rng.choice([1, 2, 3, -1, -2, 5]), rng.choice([1, 2, 3]))
            if t not in pts:
                pts.append(t)
        qs = [rng.randint(0, 3) for _ in range(Q)]
        D = rng.randint(0, 12)
        ex = hermite_existe(pts, qs, D)
        nb += 1
        if ex != (sum(q + 1 for q in qs) >= D + 1):
            ok = False
    rapport('Λ existe ⇔ Σ_t (q_t + 1) ≥ D + 1 (points non nuls distincts)', ok, f'{nb} cas')


# =============================================================== C5 : inégalités probabilistes
def loi_somme(termes):
    """Loi exacte de Σ ε_i B_i, B_i ~ Bernoulli(p_i), ε_i = ±1 : dict valeur -> probabilité."""
    loi = {0: Fr(1)}
    for (eps, p) in termes:
        nv = {}
        for x, q in loi.items():
            nv[x] = nv.get(x, 0) + q * (1 - p)
            nv[x + eps] = nv.get(x + eps, 0) + q * p
        loi = nv
    return loi


def esperance(loi, f):
    return sum((q * f(x) for x, q in loi.items()), Fr(0))


def C5():
    print('C5 · inégalités des étapes 4 et 5 du plancher en n^{2/3} (lois exactes)')
    rng = random.Random(9505)
    ok4 = ok5a = ok5b = ok5c = True
    nb = 0
    for essai in range(400):
        L = rng.randint(1, 14)
        termes = [(rng.choice([1, -1]), Fr(rng.randint(1, 9), 10) * Fr(rng.choice([1, 1, 1, 1, 3]), 3))
                  for _ in range(L)]
        termes = [(e, min(p, Fr(1))) for e, p in termes]
        loi = loi_somme(termes)
        mu = esperance(loi, lambda x: Fr(x))
        s2 = esperance(loi, lambda x: (x - mu) ** 2)
        s2b = sum((p * (1 - p) for e, p in termes), Fr(0))
        m4 = esperance(loi, lambda x: (x - mu) ** 4)
        mad = esperance(loi, lambda x: abs(x - mu))
        nb += 1
        if s2 != s2b or m4 > s2 + 3 * s2 * s2:
            ok5a = False
        # E|W| ≥ σ²/√(1 + 3σ²)  ⇔  mad²(1 + 3σ²) ≥ σ⁴
        if mad * mad * (1 + 3 * s2) < s2 * s2:
            ok5b = False
        # E|W| ≥ ½ min(σ², σ)
        if s2 <= 1:
            if mad < s2 / 2:
                ok5c = False
        else:
            if 4 * mad * mad < s2:
                ok5c = False
        # étape 4 : E Z_+ ≥ ½ EZ + ¼ E|Z − EZ| pour Z = W + décalage entier
        for dec in (-3, -1, 0, 1, 2):
            zp = esperance(loi, lambda x: Fr(max(x + dec, 0)))
            if zp < (mu + dec) / 2 + mad / 4:
                ok4 = False
    rapport('E W⁴ ≤ σ² + 3σ⁴ (W centrée, termes bornés par 1) et σ² = Σ p(1 − p)', ok5a, f'{nb} lois')
    rapport('E|W| ≥ σ²/√(1 + 3σ²) (Hölder)', ok5b)
    rapport('E|W| ≥ ½·min(σ², σ)', ok5c)
    rapport('E Z_+ ≥ ½·EZ + ¼·E|Z − EZ|', ok4, '5 décalages par loi')


# =============================================================== C6 : famille aléatoire, petites conceptions
def conception_alea(rng, clauses, n):
    nbg = rng.randint(2, min(4, n))
    while True:
        gv = [rng.randrange(nbg) for _ in range(n)]
        G = [[v for v in range(n) if gv[v] == h] for h in range(nbg)]
        if all(G):
            break
    alpha = [rng.randrange(nbg) for _ in clauses]
    dims = [rng.randint(0, min(2, len(S))) for S in G]
    return G, groupe_de(G, n), alpha, dims


def lois_famille(clauses, n, G, gv, alpha, dims, pi):
    """Énumère les 4^n tirages de F_π ; renvoie les quantités exactes par groupe."""
    occ_de = {v: [e for e, c in enumerate(clauses) if v in c] for v in range(n)}
    nbg = len(G)
    choix = [[None] + occ_de[v] for v in range(n)]
    probas = [[1 - pi] + [pi / len(occ_de[v])] * len(occ_de[v]) for v in range(n)]
    joint = [dict() for _ in range(nbg)]
    margX = [dict() for _ in range(nbg)]
    margY = [dict() for _ in range(nbg)]
    Ech = Fr(0)
    for idx in itertools.product(*[range(len(c)) for c in choix]):
        p = Fr(1)
        X = [0] * nbg
        Y = [0] * nbg
        for v, i in enumerate(idx):
            p *= probas[v][i]
            e = choix[v][i]
            if e is None:
                continue
            if alpha[e] != gv[v]:
                X[gv[v]] += 1
                Y[alpha[e]] += 1
        ch = sum(max(X[h] - Y[h] - dims[h], 0) for h in range(nbg))
        Ech += p * ch
        for h in range(nbg):
            joint[h][(X[h], Y[h])] = joint[h].get((X[h], Y[h]), 0) + p
            margX[h][X[h]] = margX[h].get(X[h], 0) + p
            margY[h][Y[h]] = margY[h].get(Y[h], 0) + p
    return joint, margX, margY, Ech


def C6():
    print('C6 · famille aléatoire F_π : indépendance, Σ_h E Z_h = −ρ_t, minoration de D_t (espérances exactes)')
    rng = random.Random(9506)
    ok_ind = ok_som = ok_D = ok_mad = ok_var = True
    nb = 0
    for essai in range(24):
        cl = K4 if essai % 2 == 0 else FANO
        n = 1 + max(max(c) for c in cl)
        G, gv, alpha, dims = conception_alea(rng, cl, n)
        pi = rng.choice([Fr(1, 3), Fr(1, 4), Fr(1, 2), Fr(1, 5)])
        joint, mX, mY, Ech = lois_famille(cl, n, G, gv, alpha, dims, pi)
        rho = sum(dims)
        sommeEZ = Fr(0)
        sommeMAD = Fr(0)
        for h in range(len(G)):
            for (x, y), q in joint[h].items():
                if q != mX[h].get(x, 0) * mY[h].get(y, 0):
                    ok_ind = False
            EX = sum((x * q for x, q in mX[h].items()), Fr(0))
            EY = sum((y * q for y, q in mY[h].items()), Fr(0))
            EZ = EX - EY - dims[h]
            sommeEZ += EZ
            mad = sum((q * abs(x - y - dims[h] - EZ) for (x, y), q in joint[h].items()), Fr(0))
            var = sum((q * (x - y - dims[h] - EZ) ** 2 for (x, y), q in joint[h].items()), Fr(0))
            sommeMAD += mad
            if var < (1 - pi) * EX:
                ok_var = False
            if var <= 1:
                if mad < var / 2:
                    ok_mad = False
            elif 4 * mad * mad < var:
                ok_mad = False
        nb += 1
        if sommeEZ != -rho:
            ok_som = False
        if Ech < sommeMAD / 4 - Fr(rho, 2):
            ok_D = False
    rapport('loi jointe de (X_h, Y_h) = produit des marginales', ok_ind, f'{nb} conceptions sur K4 et Fano')
    rapport('Σ_h E Z_h = −ρ_t', ok_som)
    rapport('σ_h² ≥ (1 − π)·E X_h et MAD_h ≥ ½·min(σ_h², σ_h)', ok_var and ok_mad)
    rapport('D_t = E ch(t) ≥ ¼·Σ_h MAD_h − ρ_t/2', ok_D)


# =============================================================== C7 : matrices d'incidence, coupe
def incidence(clauses, n):
    return [[Fr(int(v in c)) for v in range(n)] for c in clauses]


def matmul(A, B):
    return [[sum((A[i][l] * B[l][j] for l in range(len(B))), Fr(0)) for j in range(len(B[0]))]
            for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def partitions(lst):
    if not lst:
        yield []
        return
    first, rest = lst[0], lst[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def C7():
    print('C7 · matrices d\'incidence, mélange et lemme de coupe')
    n4, n7, n10 = 4, 7, 10
    J = lambda n: [[Fr(1)] * n for _ in range(n)]
    I = lambda n: [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    lin = lambda a, A, b, B: [[a * x + b * y for x, y in zip(r, s)] for r, s in zip(A, B)]
    B4 = incidence(K4, n4)
    B7 = incidence(FANO, n7)
    B10 = incidence(PETERSEN, n10)
    A10 = [[Fr(int(j in PET_ADJ[i])) for j in range(n10)] for i in range(n10)]
    ok1 = matmul(transpose(B4), B4) == lin(2, J(4), 1, I(4))
    ok2 = matmul(transpose(B7), B7) == lin(1, J(7), 2, I(7))
    ok3 = matmul(transpose(B10), B10) == lin(1, lin(1, J(10), 2, I(10)), -1, A10)
    rapport('BᵀB = 2J + I (K4, σ₂ = 1) ; 2I + J (Fano, σ₂ = √2) ; J + 2I − A (Petersen, σ₂ = 2)',
            ok1 and ok2 and ok3)
    # trois occurrences par variable, trois variables par clause
    ok = all(sum(int(v in c) for c in cl) == 3 for cl, n in ((K4, 4), (FANO, 7), (PETERSEN, 10)) for v in range(n))
    ok &= all(len(set(c)) == 3 for cl in (K4, FANO, PETERSEN) for c in cl)
    rapport('formules de 𝓕(λ₀) : n clauses de trois variables distinctes, trois occurrences par variable', ok)
    # lemme de coupe : pour tout partage en groupes de taille ≤ s et toute affectation, non étrangères ≤ 3s + σ₂ n
    t0 = time.time()
    for nom, cl, n, s2num in (('K4', K4, 4, 1), ('Fano', FANO, 7, 2), ('Petersen', PETERSEN, 10, 4)):
        nbp = 0
        okc = True
        marge = None
        for part in partitions(list(range(n))):
            nbp += 1
            s = max(len(S) for S in part)
            g = groupe_de(part, n)
            # meilleure affectation : chaque clause au groupe qui contient le plus de ses variables
            nf = 0
            for c in cl:
                cnt = {}
                for v in c:
                    cnt[g[v]] = cnt.get(g[v], 0) + 1
                nf += max(cnt.values())
            x = nf - 3 * s
            # x ≤ σ₂ n, σ₂² = s2num
            if x > 0 and x * x > s2num * n * n:
                okc = False
            ratio = (x / (math.sqrt(s2num) * n)) if x > 0 else 0
            marge = ratio if marge is None else max(marge, ratio)
        rapport(f'lemme de coupe sur {nom} : non étrangères ≤ 3s + σ₂n', okc,
                f'{nbp} partages, affectation la meilleure ; max de (non étrangères − 3s)/(σ₂n) = {marge:.3f} [flottant]')
    # mélange (lemme 22 (i) du cycle 93) sur K4 et Fano : toutes parties S, T
    for nom, cl, n, s2num in (('K4', K4, 4, 1), ('Fano', FANO, 7, 2)):
        okm = True
        for Sm in range(1 << n):
            S = [v for v in range(n) if Sm >> v & 1]
            for Tm in range(1 << n):
                T = [e for e in range(n) if Tm >> e & 1]
                eST = sum(1 for e in T for v in cl[e] if v in S)
                dev = Fr(eST) - Fr(3 * len(S) * len(T), n)
                if dev * dev > s2num * len(S) * len(T):
                    okm = False
        rapport(f'mélange |e(S,T) − 3|S||T|/n| ≤ σ₂√(|S||T|) sur {nom}', okm, f'{4 ** n} couples (S, T)')
    print(f'    durée C7 : {time.time() - t0:.1f} s')


# =============================================================== C8 : largeur d'arbre exacte
def graphe_primal(clauses, n):
    adj = [set() for _ in range(n)]
    for c in clauses:
        for u in c:
            for w in c:
                if u != w:
                    adj[u].add(w)
    return adj


def largeur_arbre(adj):
    """Largeur d'arbre exacte par programmation dynamique sur les ensembles éliminés (Bodlaender et al.)."""
    n = len(adj)
    TW = {0: -1}
    for taille in range(1, n + 1):
        nouveau = {}
        for S in TW:
            if bin(S).count('1') != taille - 1:
                continue
            for v in range(n):
                if S >> v & 1:
                    continue
                # q(S, v) : sommets hors de S ∪ {v} atteignables depuis v par des chemins dans S
                vus = {v}
                pile = [v]
                bord = set()
                while pile:
                    x = pile.pop()
                    for y in adj[x]:
                        if y in vus:
                            continue
                        vus.add(y)
                        if S >> y & 1:
                            pile.append(y)
                        else:
                            bord.add(y)
                val = max(TW[S], len(bord))
                S2 = S | (1 << v)
                if S2 not in nouveau or val < nouveau[S2]:
                    nouveau[S2] = val
        TW.update(nouveau)
    return TW[(1 << n) - 1]


def C8():
    print('C8 · largeur d\'arbre exacte des graphes primaux, minorant γ₀n/(12 + γ₀)')
    ok = True
    for nom, cl, n, s2 in (('K4', K4, 4, 1.0), ('Fano', FANO, 7, 2.0), ('Petersen', PETERSEN, 10, 4.0)):
        tw = largeur_arbre(graphe_primal(cl, n))
        g0 = 9 - s2
        borne = g0 * n / (12 + g0)
        ok &= (tw + 1 >= borne)
        print(f'    {nom} : tw = {tw}, tw + 1 = {tw + 1} ≥ γ₀n/(12 + γ₀) = {borne:.3f} [flottant] ; '
              f'A : γ₀n/(54 + γ₀) = {g0 * n / (54 + g0):.3f} ; bibliothécaire : min(1/9, γ₀/27)·n = '
              f'{min(1 / 9, g0 / 27) * n:.3f}')
    rapport('tw + 1 ≥ γ₀n/(12 + γ₀)', ok)


# =============================================================== C9 : schéma par horaires
def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)


def E_ens(u, w, Q):
    return [t for t in range(1, Q + 1) if w[0][t - 1] != u[1][t - 1]]


def phi(u, w, Q):
    return facteur([Fr(s) for s in E_ens(u, w, Q)])


def admissible(u, w, Rs, Q):
    return len(E_ens(u, w, Q)) <= Rs - 1


def M0_choix(nom, labs, Rs, Q, rng=None):
    if nom == 'zero':
        return {}
    M = {(u, u): Fr(1) for u in labs if admissible(u, u, Rs, Q)}
    if nom == 'identite':
        return M
    if nom == 'cliques':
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
    if nom == 'aleatoire':
        M = {}
        for u in labs:
            for w in labs:
                if admissible(u, w, Rs, Q) and rng.random() < 0.6:
                    M[(u, w)] = Fr(rng.randint(-2, 2), rng.choice([1, 2]))
        return {k: v for k, v in M.items() if v != 0}
    raise ValueError(nom)


def construit_horaires(clauses, n, r, Q, Rs, a, d, nomM0, rng=None):
    occ = occurrences(clauses)
    lab = [(a[v], d[e]) for (e, v) in occ]
    labs = sorted(set(lab))
    idx = {u: i for i, u in enumerate(labs)}
    copie = []
    vus = {}
    for o, u in enumerate(lab):
        copie.append(vus.get(u, 0))
        vus[u] = vus.get(u, 0) + 1
    h = max(vus.values())
    M0 = M0_choix(nomM0, labs, Rs, Q, rng)
    assert all(admissible(u, w, Rs, Q) for (u, w) in M0)
    L = len(labs)
    IM = [[Fr(int(i == j)) - M0.get((labs[i], labs[j]), Fr(0)) for j in range(L)] for i in range(L)]
    C = row_basis(IM)
    c = len(C)
    occupant = {(copie[o], lab[o]): o for o in range(len(occ))}
    formes = []
    for o, (e, v) in enumerate(occ):
        u = lab[o]
        k = copie[o]
        P = [[] for _ in range(n)]
        for (kk, w), o2 in occupant.items():
            if kk != k:
                continue
            v2 = occ[o2][1]
            m = M0.get((u, w), Fr(0))
            coef = padd([Fr(int(u == w)) - m], pscale(m, phi(u, w, Q)))
            P[v2] = padd(P[v2], coef)
        formes.append(P)
    X = [Fr(t) for t in range(1, Q + 1)]
    groupes, alpha, espaces = {}, {}, {}
    for t in X:
        ti = int(t)
        G = [[v for v in range(n) if a[v][ti - 1] == g] for g in range(r)]
        groupes[t] = G
        alpha[t] = [d[e][ti - 1] for e in range(len(clauses))]
        espaces[t] = []
        for g, S in enumerate(G):
            vecs = []
            for k in range(h):
                for j in range(c):
                    vec = [Fr(0)] * len(S)
                    for iv, v in enumerate(S):
                        for (kk, w), o2 in occupant.items():
                            if kk == k and occ[o2][1] == v:
                                vec[iv] += C[j][idx[w]]
                    vecs.append(vec)
            espaces[t].append(row_basis(vecs) if vecs else [])
    sch = dict(n=n, occ=occ, X=X, groupes=groupes, alpha=alpha, espaces=espaces, formes=formes, R=Rs - 1)
    info = dict(h=h, c=c, L=L, rhc=r * h * c, M0=M0, labs=labs, lab=lab, copie=copie, occupant=occupant)
    return sch, info


def controle_horaires(clauses, n, r, Q, Rs, a, d, nomM0, rng=None, verbeux=False):
    """Tous les contrôles de C9 sur une instance ; renvoie (ok, ρ^min, ρ^C, info)."""
    sch, info = construit_horaires(clauses, n, r, Q, Rs, a, d, nomM0, rng)
    viol, okP = verifie_schema(sch)
    rhoC = [sum(len(B) for B in sch['espaces'][t]) for t in sch['X']]
    _, rhomin = espaces_minimaux(sch)
    h, c = info['h'], info['c']
    borne = [sum(min(len(S), h * c) for S in sch['groupes'][t]) for t in sch['X']]
    ok_rho = all(rm <= rc <= b <= min(n, info['rhc']) for rm, rc, b in zip(rhomin, rhoC, borne))
    # caractère statique : P_o(t)[w] constant sur les t où w est hors du groupe de la clause
    occ = sch['occ']
    statique = True
    for o, (e, v) in enumerate(occ):
        for w in range(n):
            vals = set()
            for t in sch['X']:
                gw = groupe_de(sch['groupes'][t], n)[w]
                if gw != sch['alpha'][t][e]:
                    vals.add(peval(sch['formes'][o][w], t))
            if len(vals) > 1:
                statique = False
    # coefficient propre : 1 − σ_o + σ_o φ_{u,u}
    propre = True
    for o, (e, v) in enumerate(occ):
        u = info['lab'][o]
        k = info['copie'][o]
        sig = sum((info['M0'].get((u, w), Fr(0)) for (kk, w), o2 in info['occupant'].items()
                   if kk == k and occ[o2][1] == v), Fr(0))
        attendu = padd([1 - sig], pscale(sig, phi(u, u, Q)))
        if pnorm(sch['formes'][o][v]) != pnorm(attendu):
            propre = False
    # ρ^C ≥ rang(E − A(0)), A(0) à support permis
    A0 = []
    supp_ok = True
    for o, (e, v) in enumerate(occ):
        u = info['lab'][o]
        k = info['copie'][o]
        row = [Fr(0)] * n
        for (kk, w), o2 in info['occupant'].items():
            if kk == k:
                m = info['M0'].get((u, w), Fr(0))
                if m:
                    x = occ[o2][1]
                    row[x] += m
                    if dist(a[x], d[e]) > Rs - 1:
                        supp_ok = False
        A0.append(row)
    EmA = [[Fr(int(x == v)) - A0[o][x] for x in range(n)] for o, (e, v) in enumerate(occ)]
    rgEA = rank(EmA)
    ok_rang = supp_ok and all(rc >= rgEA for rc in rhoC)
    # récupération de Hermite : q = ⌈(M(R_s − 1) + 1)/Q⌉ − 1
    M = len(occ)
    D = M * (Rs - 1)
    q = -(-(D + 1) // Q) - 1
    herm = hermite_existe(sch['X'], [q] * Q, D)
    ok = viol == 0 and okP and ok_rho and statique and propre and ok_rang and herm
    if verbeux:
        print(f'      M0 = {nomM0} : (3) violations {viol}, P(0)/degré {okP}, statique {statique}, '
              f'coef. propre {propre}, h = {h}, c = rang(I − M0) = {c}, r·h·c = {info["rhc"]}, '
              f'ρ^C = {rhoC}, ρ^min = {rhomin}, Σ_g min(|S|, hc) = {borne}, rang(E − A(0)) = {rgEA}, '
              f'Hermite q = {q} exacte jusqu\'au degré {D} : {herm}')
    return ok, rhomin, rhoC, info


# instances de B (horaires recopiés de sa sortie)
INST_B = [
    ('I1 K4, r=2, Q=3, R=1', K4, 4, 2, 3, 1, ['010', '101', '000', '111'], ['000', '101', '010', '111']),
    ('I2 K4, r=2, Q=4, R=2', K4, 4, 2, 4, 2, ['0110', '1001', '1101', '0010'], ['1100', '0001', '1101', '1010']),
    ('I3 chaîne, r=2, Q=3, R=1', CHAINE, 5, 2, 3, 1, ['000', '101', '101', '010', '010'],
     ['101', '101', '010', '010']),
    ('I4 disjointes, r=2, Q=3, R=1', DISJ, 6, 2, 3, 1, ['110', '101', '100', '001', '010', '011'], ['100', '011']),
    ('I5 Fano, r=2, Q=3, R=1', FANO, 7, 2, 3, 1, ['001', '100', '100', '011', '101', '010', '010'],
     ['001', '100', '010', '011', '001', '010', '000']),
    ('I6 Fano, r=2, Q=4, R=2', FANO, 7, 2, 4, 2, ['0010', '1000', '1000', '1101', '0011', '0101', '0110'],
     ['1101', '0110', '1001', '1010', '0011', '1100', '1001']),
    ('I7 Fano, r=3, Q=2, R=1', FANO, 7, 3, 2, 1, ['20', '01', '10', '21', '10', '02', '02'],
     ['21', '10', '21', '11', '10', '02', '20']),
    ('I8 Fano, r=2, Q=4, R=1', FANO, 7, 2, 4, 1, ['1101', '0001', '0110', '1000', '0111', '0000', '1010'],
     ['1001', '0111', '0000', '1010', '0101', '0000', '1110']),
    ('I9 Fano, r=2, Q=4, R=2', FANO, 7, 2, 4, 2, ['1101', '0001', '0110', '1000', '0111', '0000', '1010'],
     ['1001', '0111', '0000', '1010', '0101', '0000', '1110']),
    ('I10 Petersen, r=2, Q=3, R=1', PETERSEN, 10, 2, 3, 1,
     ['001', '001', '001', '110', '111', '110', '000', '000', '110', '111'],
     ['111', '001', '000', '111', '111', '000', '111', '111', '110', '000']),
    ('I11 Fano, r=2, Q=3, R=1', FANO, 7, 2, 3, 1, ['010', '000', '101', '100', '001', '111', '010'],
     ['110', '000', '110', '011', '100', '010', '001']),
    ('I12 K4, r=2, Q=4, R=1', K4, 4, 2, 4, 1, ['1101', '0000', '1111', '0010'], ['0110', '0010', '1010', '1000']),
]


def tup(s):
    return tuple(int(ch) for ch in s)


def C9():
    print('C9 · schéma par horaires dans le modèle (formes, (3), statique, ρ_t, récupération)')
    rng = random.Random(9509)
    ok_all = True
    nb = 0
    for (nom, cl, n, r, Q, R, a, d) in INST_B[:9] + INST_B[10:]:
        a = [tup(x) for x in a]
        d = [tup(x) for x in d]
        for nomM0 in ('zero', 'identite', 'cliques', 'aleatoire', 'aleatoire'):
            ok, rm, rc, info = controle_horaires(cl, n, r, Q, R + 1, a, d, nomM0, rng)
            nb += 1
            ok_all &= ok
    rapport('instances de B, R_s = R + 1, cinq M0 (dont deux aléatoires sur le support permis)', ok_all,
            f'{nb} schémas : (3), P(0) = e_v, degré ≤ R_s − 1, statique, coefficient propre 1 − σ + σφ_uu, '
            'ρ^min ≤ ρ^C ≤ Σ_g min(|S|, hc) ≤ min(n, rhc), ρ^C ≥ rang(E − A(0)), Hermite exacte')
    # une variable à deux étiquettes dans une même copie, avec σ_o faisant intervenir les deux
    print('    exemple détaillé (variable à plusieurs étiquettes dans la copie 0, M0 aléatoire), Fano I5, R_s = 3 :')
    nom, cl, n, r, Q, R, a, d = INST_B[4]
    a = [tup(x) for x in a]
    d = [tup(x) for x in d]
    trouve = False
    for essai in range(40):
        ok, rm, rc, info = controle_horaires(cl, n, r, Q, 3, a, d, 'aleatoire', rng)
        occ = occurrences(cl)
        for o, (e, v) in enumerate(occ):
            u = info['lab'][o]
            k = info['copie'][o]
            autres = [w for (kk, w), o2 in info['occupant'].items() if kk == k and occ[o2][1] == v and w != u
                      and info['M0'].get((u, w), 0) != 0]
            if autres:
                trouve = True
                break
        if trouve:
            print(f'      occurrence {occ[o]} d\'étiquette {u} : M0[u, w] ≠ 0 pour une autre étiquette w = {autres[0]} '
                  f'de la même variable dans la même copie ; contrôles : {ok}')
            ok_all &= ok
            break
    rapport('coefficient propre et caractère statique quand une variable a deux étiquettes dans une copie',
            trouve and ok_all)
    print('    Fano I5 (R_s = 2), détail des trois M0 :')
    for nomM0 in ('zero', 'identite', 'cliques'):
        controle_horaires(cl, n, r, Q, 2, a, d, nomM0, verbeux=True)


# =============================================================== C10 : critère linéaire
def systeme_occurrence(n, X, groupes, alpha_e, esp, v, R):
    """Lignes du système en (A_1..A_R) ∈ ℚ^{nR} ; renvoie (A, b, liste (t, μ))."""
    A, b, lab = [], [], []
    for t in X:
        for h, S in enumerate(groupes[t]):
            if h == alpha_e[t]:
                continue
            # orthogonal de 𝓡_{t,h} dans ℚ^S
            base = esp[t][h]
            orth = nullspace(base, len(S)) if base else [[Fr(int(i == j)) for j in range(len(S))]
                                                        for i in range(len(S))]
            for mu_S in orth:
                mu = [Fr(0)] * n
                for i, x in enumerate(S):
                    mu[x] = mu_S[i]
                row = []
                for j in range(1, R + 1):
                    row += [t ** j * m for m in mu]
                A.append(row)
                b.append(-mu[v])
                lab.append((t, mu))
    return A, b, lab


def C10():
    print('C10 · critère linéaire (L17) et son dual ; une ligne « somme » par groupe (L22)')
    rng = random.Random(9510)
    nb = faisables = infaisables = 0
    ok = True
    for essai in range(500):
        n = rng.randint(3, 6)
        Q = rng.randint(2, 5)
        X = []
        while len(X) < Q:
            t = Fr(rng.choice([1, 2, 3, -1, -2, 5]), rng.choice([1, 2]))
            if t not in X:
                X.append(t)
        R = rng.randint(1, Q - 1)
        v = rng.randrange(n)
        groupes, alpha_e, esp = {}, {}, {}
        for t in X:
            nbg = rng.randint(2, 3)
            gv = [rng.randrange(nbg) for _ in range(n)]
            G = [[x for x in range(n) if gv[x] == h] for h in range(nbg)]
            G = [S for S in G if S]
            groupes[t] = G
            alpha_e[t] = rng.randrange(len(G))
            esp[t] = []
            for S in G:
                dd = rng.randint(0, len(S))
                esp[t].append(row_basis([[Fr(rng.randint(-2, 2)) for _ in S] for _ in range(dd)]) if dd else [])
        A, b, lab = systeme_occurrence(n, X, groupes, alpha_e, esp, v, R)
        nb += 1
        if not A:
            faisables += 1
            continue
        st, z = resout_ou_certifie(A, b)
        if st == 'sol':
            faisables += 1
            # vérification directe : P(t) = e_v + Σ_j t^j A_j est permis en t
            for t in X:
                P = [Fr(int(x == v)) for x in range(n)]
                for j in range(1, R + 1):
                    for x in range(n):
                        P[x] += t ** j * z[(j - 1) * n + x]
                for h, S in enumerate(groupes[t]):
                    if h != alpha_e[t] and not dans_span(esp[t][h], restriction(P, S)):
                        ok = False
        else:
            infaisables += 1
            lam = {t: [Fr(0)] * n for t in X}
            for coef, (t, mu) in zip(z, lab):
                for x in range(n):
                    lam[t][x] += coef * mu[x]
            for j in range(1, R + 1):
                if any(sum((t ** j * lam[t][x] for t in X), Fr(0)) != 0 for x in range(n)):
                    ok = False
            if sum((lam[t][v] for t in X), Fr(0)) == 0:
                ok = False
            # λ_t ∈ W_t^⊥ : nul sur le groupe de la clause, orthogonal à 𝓡 sur les autres
            for t in X:
                for h, S in enumerate(groupes[t]):
                    part = restriction(lam[t], S)
                    if h == alpha_e[t]:
                        ok &= not any(part)
                    else:
                        ok &= all(sum((p * bb for p, bb in zip(part, B)), Fr(0)) == 0 for B in esp[t][h])
    rapport('exactement l\'un des deux existe : solution, ou certificat (λ_t ∈ W_t^⊥, Σ t^j λ_t = 0, (Σλ_t)_v ≠ 0)',
            ok, f'{nb} systèmes, {faisables} faisables, {infaisables} infaisables')
    # L22 : une ligne somme par groupe
    nbo = 0
    ok_suff = ok_nec = True
    for essai in range(300):
        n = rng.randint(3, 6)
        Q = rng.randint(2, 5)
        X = [Fr(i) for i in range(1, Q + 1)]
        R = rng.randint(1, Q - 1)
        v = rng.randrange(n)
        groupes, alpha_e, esp = {}, {}, {}
        for t in X:
            nbg = rng.randint(2, 4)
            gv = [rng.randrange(nbg) for _ in range(n)]
            G = [[x for x in range(n) if gv[x] == h] for h in range(nbg)]
            G = [S for S in G if S]
            groupes[t] = G
            alpha_e[t] = rng.randrange(len(G))
            esp[t] = [[[Fr(1)] * len(S)] for S in G]
        A, b, lab = systeme_occurrence(n, X, groupes, alpha_e, esp, v, R)
        fais = (not A) or resout_ou_certifie(A, b)[0] == 'sol'
        gvt = {t: groupe_de(groupes[t], n) for t in X}
        Z = [t for t in X if gvt[t][v] != alpha_e[t] and len(groupes[t][gvt[t][v]]) >= 2]
        nbo += 1
        if len(Z) <= R and not fais:
            ok_suff = False
        if fais:
            for x in range(n):
                if x != v:
                    Zx = [t for t in X if gvt[t][x] == gvt[t][v] and gvt[t][v] != alpha_e[t]]
                    if len(Zx) > R:
                        ok_nec = False
    rapport('ligne somme : |Z| ≤ R suffit ; faisable ⇒ |Z(x)| ≤ R pour tout x ≠ v', ok_suff and ok_nec,
            f'{nbo} occurrences')


# =============================================================== C11 : petits cas de la question 4
def instance(nom, clauses, n, groupes_par_t, alpha_par_t, R, a=None, d=None, r=None):
    X = [Fr(t) for t in range(1, len(groupes_par_t) + 1)]
    return dict(nom=nom, clauses=clauses, n=n, X=X, groupes=dict(zip(X, groupes_par_t)),
                alpha=dict(zip(X, alpha_par_t)), R=R, occ=occurrences(clauses), a=a, d=d, r=r)


def instance_horaires(nom, cl, n, r, Q, R, a, d):
    G, al = [], []
    for t in range(Q):
        G.append([[v for v in range(n) if a[v][t] == g] for g in range(r)])
        al.append([d[e][t] for e in range(len(cl))])
    return instance(nom, cl, n, G, al, R, a, d, r)


def signatures(inst):
    """Programmation dynamique sur les variables : pour chaque vecteur (m_h − b_h)_{t,h}, le plus petit |F|.
    Toutes les familles de variables distinctes sont couvertes (exhaustif)."""
    n, occ = inst['n'], inst['occ']
    X = inst['X']
    cells = [(ti, h) for ti, t in enumerate(X) for h in range(len(inst['groupes'][t]))]
    cidx = {c: i for i, c in enumerate(cells)}
    gvt = [groupe_de(inst['groupes'][t], n) for t in X]
    opts = []
    for v in range(n):
        ov = []
        for (e, w) in occ:
            if w != v:
                continue
            vec = [0] * len(cells)
            for ti, t in enumerate(X):
                g = gvt[ti][v]
                al = inst['alpha'][t][e]
                if al != g:
                    vec[cidx[(ti, g)]] += 1
                    vec[cidx[(ti, al)]] -= 1
            if any(vec):
                ov.append(tuple(vec))
        opts.append(sorted(set(ov)))
    etats = {tuple([0] * len(cells)): 0}
    for v in range(n):
        nv = dict(etats)
        for s, k in etats.items():
            for o in opts[v]:
                s2 = tuple(x + y for x, y in zip(s, o))
                if s2 not in nv or nv[s2] > k + 1:
                    nv[s2] = k + 1
        etats = nv
    pos = {}
    for s, k in etats.items():
        p = tuple(max(x, 0) for x in s)
        if any(p) and (p not in pos or pos[p] > k):
            pos[p] = k
    sigs = sorted(pos.items(), key=lambda pk: -(sum(pk[0]) - pk[1] * inst['R']))
    return cells, sigs, len(etats)


def config_ok(sigs, d, R):
    for p, k in sigs:
        tot = 0
        for x, y in zip(p, d):
            if x > y:
                tot += x - y
        if tot > k * R:
            return False
    return True


def distributions(total, caps):
    if not caps:
        if total == 0:
            yield ()
        return
    for x in range(min(total, caps[0]) + 1):
        for rest in distributions(total - x, caps[1:]):
            yield (x,) + rest


def minorants(inst):
    cells, sigs, nb_etats = signatures(inst)
    X = inst['X']
    R = inst['R']
    caps_t = [[len(S) for S in inst['groupes'][t]] for t in X]
    # maximum
    bmax = None
    for b in range(0, inst['n'] + 1):
        par_t = [list(distributions(min(b, sum(c)), c)) for c in caps_t]
        trouve = None
        for combo in itertools.product(*par_t):
            d = tuple(x for part in combo for x in part)
            if config_ok(sigs, d, R):
                trouve = combo
                break
        if trouve is not None:
            bmax = b
            break
    # somme
    caps = [x for c in caps_t for x in c]
    bsum = None
    for b in range(0, sum(caps) + 1):
        if any(config_ok(sigs, d, R) for d in distributions(b, caps)):
            bsum = b
            break
    return bmax, bsum, len(sigs), nb_etats


def optimum_perte(inst):
    """Optimum exact parmi les schémas par perte (espaces de coordonnées), pour le max et pour la somme,
    et un témoin pour le max. Pour chaque variable v : M_v ⊆ X tel que |F_o ∖ M_v| ≤ R pour ses occurrences."""
    n, occ, X, R = inst['n'], inst['occ'], inst['X'], inst['R']
    Q = len(X)
    gvt = [groupe_de(inst['groupes'][t], n) for t in X]
    Fo = []
    for (e, v) in occ:
        Fo.append(frozenset(ti for ti, t in enumerate(X) if inst['alpha'][t][e] != gvt[ti][v]))
    choix = []
    for v in range(n):
        Fs = [Fo[o] for o, (e, w) in enumerate(occ) if w == v]
        possibles = []
        for mask in range(1 << Q):
            M = frozenset(ti for ti in range(Q) if mask >> ti & 1)
            if all(len(F - M) <= R for F in Fs):
                possibles.append(M)
        minimaux = [M for M in possibles if not any(M2 < M for M2 in possibles)]
        choix.append(minimaux)
    somme = sum(min(len(M) for M in ch) for ch in choix)
    # max : programmation dynamique sur les vecteurs de charge, avec témoin
    etats = {tuple([0] * Q): []}
    for v in range(n):
        nv = {}
        for s, hist in etats.items():
            for M in choix[v]:
                s2 = tuple(s[ti] + (1 if ti in M else 0) for ti in range(Q))
                if s2 not in nv:
                    nv[s2] = hist + [M]
        # élagage : on garde, pour chaque charge, un témoin ; on retire les vecteurs dominés
        cles = sorted(nv, key=lambda s: (max(s), sum(s)))
        garde = {}
        for s in cles:
            if not any(all(x <= y for x, y in zip(s2, s)) and s2 != s for s2 in garde):
                garde[s] = nv[s]
        etats = garde
    best = min(etats, key=lambda s: (max(s), sum(s)))
    temoin = etats[best]
    return max(best), somme, temoin, Fo


def schema_perte(inst, temoin, Fo):
    n, occ, X, R = inst['n'], inst['occ'], inst['X'], inst['R']
    formes = []
    for o, (e, v) in enumerate(occ):
        pts = [X[ti] for ti in sorted(Fo[o] - temoin[v])]
        formes.append([facteur(pts) if x == v else [] for x in range(n)])
    espaces = {}
    for ti, t in enumerate(X):
        espaces[t] = []
        for S in inst['groupes'][t]:
            base = []
            for i, x in enumerate(S):
                if ti in temoin[x]:
                    base.append([Fr(int(j == i)) for j in range(len(S))])
            espaces[t].append(base)
    return dict(n=n, occ=occ, X=X, groupes=inst['groupes'], alpha=inst['alpha'], espaces=espaces,
                formes=formes, R=R)


def horaires_valeur(inst):
    """Meilleur des trois M0 pour max_t ρ^min (et ρ^C, Σ ρ^min), au même degré R (R_s = R + 1)."""
    meilleur = None
    for nomM0 in ('zero', 'identite', 'cliques'):
        ok, rm, rc, info = controle_horaires(inst['clauses'], inst['n'], inst['r'], len(inst['X']), inst['R'] + 1,
                                             inst['a'], inst['d'], nomM0)
        cle = (max(rm), sum(rm))
        if meilleur is None or cle < meilleur[0]:
            meilleur = (cle, max(rc), info['rhc'], nomM0, ok)
    return meilleur


def ligne_instance(inst, horaires=True, attendu=None):
    t0 = time.time()
    bmax, bsum, nsig, netats = minorants(inst)
    pmax, psum, temoin, Fo = optimum_perte(inst)
    sch = schema_perte(inst, temoin, Fo)
    viol, okP = verifie_schema(sch)
    _, rmin = espaces_minimaux(sch)
    ok_temoin = viol == 0 and okP and max(rmin) <= pmax
    hv = horaires_valeur(inst) if horaires else None
    return dict(nom=inst['nom'], bmax=bmax, pmax=pmax, bsum=bsum, psum=psum, ok=ok_temoin, rmin=rmin,
                hv=hv, nsig=nsig, netats=netats, duree=time.time() - t0)


def instance_A(k, Q, R, F=None):
    """Instance de A : variables v_0..v_{k−1} et z = k, clauses unitaires (v_i) et (z), r = 2.
    La clause (v_i) est étrangère (affectée au groupe de z) aux points de F_i ; F_i = X pour A(k, Q, R)."""
    n = k + 1
    cl = [[i] for i in range(k)] + [[k]]
    if F is None:
        F = [set(range(Q)) for _ in range(k)]
    a = [tuple([0] * Q) for _ in range(k)] + [tuple([1] * Q)]
    d = [tuple(1 if t in F[i] else 0 for t in range(Q)) for i in range(k)] + [tuple([1] * Q)]
    return instance_horaires(f'A({k},{Q},{R})' if all(len(Fi) == Q for Fi in F) else
                             f'B-A k={k} Q={Q} R={R} F={[sorted(x + 1 for x in Fi) for Fi in F]}',
                             cl, n, 2, Q, R, a, d)


def C11():
    print('C11 · petits cas de la question 4 (groupes et affectations fixés, X = {1, …, Q})')
    print('    minorant : plus petite configuration de dimensions satisfaisant L3\' + L4 pour TOUTES les familles '
          '(programmation dynamique exhaustive) ;')
    print('    majorant : optimum exact des schémas par perte, témoin vérifié en fractions ;')
    print('    horaires : meilleur de M0 ∈ {zéro, identité permise, cliques}, même degré R (R_s = R + 1).')
    ok_all = True
    lignes = []
    for (nom, cl, n, r, Q, R, a, d) in INST_B:
        inst = instance_horaires(nom, cl, n, r, Q, R, [tup(x) for x in a], [tup(x) for x in d])
        L = ligne_instance(inst)
        lignes.append(L)
        ok_all &= L['ok'] and L['hv'][4] and L['bmax'] <= L['pmax'] and L['bsum'] <= L['psum']
        (hmax, hsum), hC, rhc, nomM0, okh = L['hv']
        print(f'    {nom} : max ρ_t ∈ [{L["bmax"]}, {L["pmax"]}]'
              f'{" (certifié)" if L["bmax"] == L["pmax"] else " (encadré)"} ; Σ ρ_t ∈ [{L["bsum"]}, {L["psum"]}] '
              f'(perte) ; témoin ρ^min = {L["rmin"]} ; horaires : max ρ^min = {hmax} (ρ^C {hC}), Σ ρ^min = {hsum}, '
              f'r·h·c = {rhc} (M0 = {nomM0}) ; {L["nsig"]} signatures, {L["netats"]} états ; {L["duree"]:.1f} s')
    print('    instances A(k, Q, R) de l\'explorateur A (un groupe pour les k variables, toutes étrangères) :')
    for (k, Q, R) in [(2, 2, 1), (3, 2, 1), (4, 2, 1), (4, 3, 1), (4, 3, 2), (5, 4, 2), (6, 4, 3), (3, 5, 2)]:
        inst = instance_A(k, Q, R)
        L = ligne_instance(inst)
        (hmax, hsum), hC, rhc, nomM0, okh = L['hv']
        attendu = -(-k * (Q - R) // Q)
        ok = L['ok'] and okh and L['bmax'] == L['pmax'] == attendu and L['bsum'] == L['psum'] == k * (Q - R)
        ok_all &= ok
        lignes.append(L)
        print(f'    {inst["nom"]} : max ρ_t = {L["pmax"]} (minorant {L["bmax"]}, ⌈k(Q−R)/Q⌉ = {attendu}), '
              f'Σ = {L["psum"]} (minorant {L["bsum"]}, k(Q−R) = {k * (Q - R)}) ; horaires : max {hmax}, Σ {hsum}')
    print('    instances à motifs d\'appartenance variables (type B de l\'explorateur A, tirées à nouveau) :')
    rng = random.Random(95011)
    nb = strict = cert = 0
    for essai in range(40):
        k = rng.randint(2, 5)
        Q = rng.randint(2, 6)
        R = rng.randint(1, min(3, Q))
        F = [set(t for t in range(Q) if rng.random() < 0.7) for _ in range(k)]
        inst = instance_A(k, Q, R, F)
        L = ligne_instance(inst)
        (hmax, hsum), hC, rhc, nomM0, okh = L['hv']
        nb += 1
        ok_all &= L['ok'] and okh and L['bmax'] <= L['pmax'] and hmax >= L['bmax']
        if L['bmax'] == L['pmax']:
            cert += 1
        if hmax > L['pmax']:
            strict += 1
        # valeur du schéma par horaires selon A : ρ_t = #{i : t ∈ F_i, |F_i| > R} (au degré R)
        attendu_h = max(sum(1 for Fi in F if t in Fi and len(Fi) > R) for t in range(Q))
        ok_all &= (hmax == attendu_h)
    rapport('petits cas : témoins valides, minorant ≤ majorant, valeurs de A(k, Q, R) retrouvées', ok_all,
            f'instances à motifs : {nb} tirées, minimum certifié {cert} fois, horaires strictement au-dessus '
            f'{strict} fois')
    return lignes


# =============================================================== C6 bis : Σ_t E ch(t) ≤ πnR sur un schéma valide
def C6bis():
    print('C6 (suite) · Σ_t E ch(t) ≤ Σ_t E(k − rang N_F(t)) ≤ πnR sur le témoin de Fano I5 (espérance exacte)')
    nom, cl, n, r, Q, R, a, d = INST_B[4]
    inst = instance_horaires(nom, cl, n, r, Q, R, [tup(x) for x in a], [tup(x) for x in d])
    pmax, psum, temoin, Fo = optimum_perte(inst)
    sch = schema_perte(inst, temoin, Fo)
    _, rmin = espaces_minimaux(sch)
    esp, _ = espaces_minimaux(sch)
    occ = sch['occ']
    occ_de = {v: [o for o, (e, w) in enumerate(occ) if w == v] for v in range(n)}
    ok = True
    # pour chaque famille : (|F|, Σ_t ch_F(t), Σ_t (|F| − rang N_F(t))) ; puis pondération par π
    tableau = []
    valeurs = {t: [[peval(x, t) for x in sch['formes'][o]] for o in range(len(occ))] for t in sch['X']}
    for idx in itertools.product(*[[None] + occ_de[v] for v in range(n)]):
        F = [o for o in idx if o is not None]
        if not F:
            continue
        sch_ = 0
        srg = 0
        vs = [occ[o][1] for o in F]
        for t in sch['X']:
            dims = [len(B) for B in esp[t]]
            ch, borne = chute_fine(sch, F, t, dims)
            rg = rank([[valeurs[t][o][w] for w in vs] for o in F])
            sch_ += ch
            srg += len(F) - rg
            if rg > borne:
                ok = False
        tableau.append((len(F), sch_, srg))
    for pi in (Fr(1, 3), Fr(1, 2), Fr(1)):
        Ech = Fr(0)
        Erg = Fr(0)
        for k, c1, c2 in tableau:
            p = (pi / 3) ** k * (1 - pi) ** (n - k)
            Ech += p * c1
            Erg += p * c2
        ok &= Ech <= Erg <= pi * n * R
        print(f'    π = {pi} : Σ_t E ch(t) = {Ech} ≤ Σ_t E(k − rang) = {Erg} ≤ πnR = {pi * n * R}')
    rapport('inégalité de l\'étape 1 sur un schéma valide', ok)


# =============================================================== C12 : Turán
def C12():
    print('C12 · lemme de rang des matrices creuses : rang ≥ k²/(k + 2a)')
    rng = random.Random(9512)
    ok = True
    nb = 0
    for essai in range(300):
        k = rng.randint(2, 9)
        p = rng.choice([0.1, 0.2, 0.4, 0.7])
        N = [[Fr(rng.choice([1, 2, -1, 3])) if i == j else (Fr(rng.randint(-2, 2)) if rng.random() < p else Fr(0))
              for j in range(k)] for i in range(k)]
        a = sum(1 for i in range(k) for j in range(k) if i != j and N[i][j] != 0)
        nb += 1
        if rank(N) * (k + 2 * a) < k * k:
            ok = False
    # blocs de uns : la borne a le bon ordre
    exemples = []
    for (k, bl) in ((8, 2), (9, 3), (12, 4)):
        N = [[Fr(1) if i // bl == j // bl else Fr(0) for j in range(k)] for i in range(k)]
        a = sum(1 for i in range(k) for j in range(k) if i != j and N[i][j] != 0)
        exemples.append((k, bl, rank(N), Fr(k * k, k + 2 * a)))
    rapport('rang ≥ k²/(k + 2a) (a entrées non nulles hors diagonale)', ok,
            f'{nb} matrices ; blocs de uns (k, taille, rang, borne) : {[(x[0], x[1], x[2], str(x[3])) for x in exemples]}')


# =============================================================== C13 : profil qui arrête l'argument
def C13():
    print('C13 · profil de B (L11) : groupes avec autant de clauses que de variables ; E(Z_h)_+ exact')
    # Modèle réduit d'un groupe : X = somme de s Bernoulli(p), Y = somme de 3s Bernoulli(p/3) (même moyenne),
    # d lignes. On compare E(X − Y − d)_+ à la borne E X·P(…) ≤ E X·e^{−d²/(2s)} (Hoeffding, 4s termes).
    ok = True
    for s in (4, 8, 16, 24):
        p = Fr(1, 2)
        loiX = loi_somme([(1, p)] * s)
        loiY = loi_somme([(-1, p / 3)] * (3 * s))
        loiZ = {}
        for x, q in loiX.items():
            for y, q2 in loiY.items():
                loiZ[x + y] = loiZ.get(x + y, 0) + q * q2
        EX = s * p
        ligne = []
        for dd in range(0, 2 * int(math.isqrt(s)) + 3):
            ezp = sum((q * max(z - dd, 0) for z, q in loiZ.items()), Fr(0))
            borne = float(EX) * math.exp(-dd * dd / (2 * s))
            if float(ezp) > borne + 1e-12:
                ok = False
            ligne.append(f'd={dd}:{float(ezp):.3g}')
        print(f'    s = {s} : E(Z)_+ = ' + ', '.join(ligne))
    rapport('E(X − Y − d)_+ ≤ E X·e^{−d²/(2s)} [comparaison en flottants d\'espérances exactes]', ok)



# =============================================================== C14 : arithmétique des étapes 7 et 8
def C14():
    print('C14 · arithmétique des étapes 7 et 8 du plancher en n^{2/3} (fractions exactes)')
    rng = random.Random(9514)
    ok = True
    nb = [0, 0, 0]
    for essai in range(3000):
        th = Fr(rng.randint(1, 100), 100)
        n = rng.randint(10, 10 ** rng.randint(2, 12))
        S = rng.randint(1, max(1, int(n ** Fr(rng.randint(1, 9), 10))))
        if S > th * n / 4:
            continue
        P = rng.randint(0, 10 ** rng.randint(0, 6))
        A = 3 * th * n / 64
        B = 9 * S * P / (2 * th)
        x = 2 * B / A
        ok &= x == 192 * S * P / (th * th * n)
        # étape 8 : pour λ et π = λθ/(3S) ≤ ½, la minoration de l'étape 7 donne 3D/π ≥ A/max(1,√λ) − B/λ
        if x < 1:
            lam, rac = Fr(1), Fr(1)
            cas = 0
        elif x * x <= Fr(3 * S) / (2 * th):
            lam, rac = x * x, x
            cas = 1
        else:
            cas = 2
            # cas 3 : S P² > θ³n²/24576
            ok &= S * P * P > th ** 3 * n * n / 24576
            nb[2] += 1
            continue
        nb[cas] += 1
        pi = lam * th / (3 * S)
        ok &= 0 < pi <= Fr(1, 2)
        Dmin = Fr(1, 8) * (1 - pi) * pi * (th * n / 2 - S) / max(Fr(1), rac) - Fr(P, 2)
        borne = A / max(Fr(1), rac) - B / lam
        ok &= 3 * Dmin / pi >= borne
        if cas == 0:
            ok &= borne > A / 2 and A / 2 == 3 * th * n / 128
        else:
            ok &= borne == A * A / (4 * B) and A * A / (4 * B) == th ** 3 * n * n / (8192 * S * P)
    rapport('x = 192SP/(θ²n) ; 3D/π ≥ A/max(1,√λ) − B/λ ; cas 1 : > 3θn/128 ; cas 2 : = θ³n²/(8192SP) ; '
            'cas 3 : SP² > θ³n²/24576', ok, f'cas 1 : {nb[0]}, cas 2 : {nb[1]}, cas 3 : {nb[2]} tirages')

# =============================================================== C15 : planchers en flottants
def C15():
    print('C15 · évaluation numérique des planchers [flottants]')
    # O1 : arrondis contrôlés en entiers
    ok_arr = (2015 ** 3 < 8192 * 10 ** 6 <= 2016 ** 3 and 2907 ** 3 < 24576 * 10 ** 6 < 2908 ** 3
              and 24576 * 10 ** 3 < 291 ** 3)
    rapport('arrondis : 20,15 < 8192^(1/3) ≤ 20,16 ; 29,07 < 24576^(1/3) < 29,08 ; 24576^(1/3) < 29,1', ok_arr,
            'exact, en entiers')
    # O4 : seule λ₀ > 2√2 décrit une famille infinie ; Fano et Petersen sont des graphes isolés
    cas = [('λ₀ = 2√2 + 0,01 (famille infinie)', 1 - (2 * math.sqrt(2) + 0.01) / 3),
           ('θ de Fano, graphe isolé, aucune famille infinie', 1 - math.sqrt(2) / 3),
           ('θ de Petersen, graphe isolé, aucune famille infinie', 1 / 3)]
    c3 = 24576 ** (1 / 3)
    c2 = 8192 ** (1 / 3)
    print(f'    constantes : 24576^(1/3) = {c3:.4f} ; 8192^(1/3) = {c2:.4f}')
    for nom, th in cas:
        racine = lambda n: math.sqrt(2 * th * n / 3) - 1
        deuxt = lambda n: th * n ** (2 / 3) / 24576 ** (1 / 3) - 1
        # croisement
        lo, hi = 1.0, 1e30
        for _ in range(400):
            mid = math.sqrt(lo * hi)
            if deuxt(mid) > racine(mid):
                hi = mid
            else:
                lo = mid
        pos = (29.1 / th) ** 1.5
        print(f'    {nom} : θ = {th:.6f} ; plancher en √n : √(2θ/3) = {math.sqrt(2 * th / 3):.4f} ; '
              f'θn^(2/3)/29,1 − 1 > 0 dès n > {pos:.4g} ; θn^(2/3)/24576^(1/3) − 1 dépasse √(2θn/3) − 1 à partir de n ≈ {hi:.4g}')
        for n in (1e6, 1e9, 1e12, 1e15, 1e18):
            print(f'      n = {n:.0e} : √n-plancher {racine(n):.4g} ; n^(2/3)-plancher {deuxt(n):.4g} ; '
                  f'3θn/128 − 1 = {3 * th * n / 128 - 1:.4g} ; majoration 4n(log log n)²/√log n = '
                  f'{4 * n * math.log2(math.log2(n)) ** 2 / math.sqrt(math.log2(n)):.4g} (valable pour n ≥ 2^(2^16) seulement)')
    rapport('évaluation faite', True)


# =============================================================== C16 : étapes 3 à 8 sur de grandes conceptions
def formule_33_reguliere(rng, n):
    while True:
        bouts = [v for v in range(n) for _ in range(3)]
        rng.shuffle(bouts)
        cl = [bouts[3 * i:3 * i + 3] for i in range(n)]
        if all(len(set(c)) == 3 for c in cl):
            return cl


def loi_signee(termes):
    """termes : liste (signe, p) ; loi exacte de la somme."""
    return loi_somme(termes)


def C16():
    print('C16 · étapes 3 à 8 sur de grandes conceptions concrètes (formules (3,3)-régulières aléatoires, '
          'lois marginales exactes, θ effectif)')
    rng = random.Random(9516)
    ok = True
    nb = [0, 0, 0]
    exemples = []
    for essai in range(30):
        n = rng.choice([150, 240, 300, 450])
        cl = formule_33_reguliere(rng, n)
        smax = rng.randint(2, 5)
        perm = list(range(n))
        rng.shuffle(perm)
        G = []
        i = 0
        while i < n:
            tset = rng.randint(2, smax)
            G.append(perm[i:i + tset])
            i += tset
        G = [S for S in G if S]
        gv = groupe_de(G, n)
        mode = rng.choice(['hasard', 'glouton', 'equilibre'])
        if mode == 'hasard':
            alpha = [rng.randrange(len(G)) for _ in cl]
        elif mode == 'glouton':
            alpha = []
            for c in cl:
                cnt = {}
                for v in c:
                    cnt[gv[v]] = cnt.get(gv[v], 0) + 1
                best = max(cnt.values())
                alpha.append(rng.choice([g for g in cnt if cnt[g] == best]))
        else:
            places = [h for h, S in enumerate(G) for _ in S]
            rng.shuffle(places)
            alpha = places
        dmax = rng.randint(0, 3)
        dims = [rng.randint(0, min(dmax, len(S))) for S in G]
        rho = sum(dims)
        Sb = max(len(S) for S in G)
        Phi = sum(1 for e, c in enumerate(cl) for v in c if gv[v] != alpha[e])
        th = Fr(Phi + 3 * Sb, 3 * n)
        if th > 1 or Sb > th * n / 4:
            continue
        A = 3 * th * n / 64
        B = 9 * Sb * rho / (2 * th)
        x = 2 * B / A
        if x < 1:
            lam, rac, cas = Fr(1), Fr(1), 0
        elif x * x <= Fr(3 * Sb) / (2 * th):
            lam, rac, cas = x * x, x, 1
        else:
            lam, rac, cas = Fr(1), Fr(1), 2
        pi = lam * th / (3 * Sb)
        if not (0 < pi <= Fr(1, 2)):
            ok = False
            continue
        nb[cas] += 1
        K = 2 * Sb / th
        clauses_de = [[] for _ in G]
        for e in range(len(cl)):
            clauses_de[alpha[e]].append(e)
        D = Fr(0)
        sMAD = Fr(0)
        sEZ = Fr(0)
        leger_EX = Fr(0)
        for h, S in enumerate(G):
            termes = []
            EX = Fr(0)
            Sset = set(S)
            for v in S:
                f = sum(1 for e, c in enumerate(cl) if v in c and alpha[e] != h)
                if f:
                    termes.append((1, pi * f / 3))
                    EX += pi * f / 3
            cnt = {}
            for e in clauses_de[h]:
                for v in cl[e]:
                    if v not in Sset:
                        cnt[v] = cnt.get(v, 0) + 1
            for v, c in cnt.items():
                termes.append((-1, pi * c / 3))
            loi = loi_signee(termes)
            mu = esperance(loi, lambda z: Fr(z)) - dims[h]
            var = sum((p * (1 - p) for _, p in termes), Fr(0))
            Ezp = esperance(loi, lambda z: Fr(max(z - dims[h], 0)))
            mad = esperance(loi, lambda z: abs(z - dims[h] - mu))
            D += Ezp
            sMAD += mad
            sEZ += mu
            if var < (1 - pi) * EX:
                ok = False
            if len(clauses_de[h]) <= K:
                leger_EX += EX
                if var > 3 * pi * Sb / th:
                    ok = False
        ok &= sEZ == -rho
        ok &= D >= sMAD / 4 - Fr(rho, 2)
        ok &= leger_EX >= pi * (th * n / 2 - Sb)
        # étape 7 (avec max(1, √λ) = rac rationnel)
        borne7 = Fr(1, 8) * (1 - pi) * pi * (th * n / 2 - Sb) / max(Fr(1), rac) - Fr(rho, 2)
        ok &= D >= borne7
        borne8 = A / max(Fr(1), rac) - B / lam
        ok &= 3 * D / pi >= borne8
        if len(exemples) < 4:
            exemples.append(f'n = {n}, S̄ = {Sb}, ρ = {rho}, θ = {float(th):.3f}, cas {cas + 1}, affectation {mode} : '
                            f'D = {float(D):.3f} ≥ étape 7 : {float(borne7):.3f} ; 3D/π = {float(3 * D / pi):.2f} ≥ '
                            f'{float(borne8):.2f}')
    for ex in exemples:
        print('    ' + ex + ' [affichage en flottants]')
    rapport('Σ_h E Z_h = −ρ_t ; D_t ≥ ¼ΣMAD − ρ_t/2 ; σ_h² ≥ (1 − π)E X_h ; groupes légers : masse ≥ π(θn/2 − S̄) '
            'et σ_h² ≤ 3πS̄/θ ; minorations des étapes 7 et 8', ok,
            f'conceptions par cas (1, 2, 3) : {nb} ; espérances exactes')


# =============================================================== C17 : vrais schémas, espaces non coordonnés
def schema_alea(rng, cl, n, Q, R, essais=400):
    occ = occurrences(cl)
    X = []
    while len(X) < Q:
        t = Fr(rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2]))
        if t not in X:
            X.append(t)
    for _ in range(essais):
        groupes, alpha, esp = {}, {}, {}
        for t in X:
            nbg = rng.randint(2, 3)
            while True:
                gvv = [rng.randrange(nbg) for _ in range(n)]
                G = [[x for x in range(n) if gvv[x] == h] for h in range(nbg)]
                if all(G):
                    break
            groupes[t] = G
            alpha[t] = [rng.randrange(nbg) for _ in cl]
            esp[t] = []
            for S in G:
                dd = rng.randint(1, min(2, len(S)))
                B = row_basis([[Fr(rng.randint(-2, 2)) for _ in S] for _ in range(dd)])
                esp[t].append(B)
        formes = []
        echec = False
        for o, (e, v) in enumerate(occ):
            A, b, lab = systeme_occurrence(n, X, groupes, {t: alpha[t][e] for t in X}, esp, v, R)
            if A:
                st, z = resout_ou_certifie(A, b)
                if st != 'sol':
                    echec = True
                    break
                for w in nullspace(A, n * R):
                    c = Fr(rng.randint(-2, 2))
                    z = [zi + c * wi for zi, wi in zip(z, w)]
            else:
                z = [Fr(rng.randint(-2, 2)) for _ in range(n * R)]
            formes.append([pnorm([Fr(int(x == v))] + [z[(j - 1) * n + x] for j in range(1, R + 1)])
                           for x in range(n)])
        if not echec:
            return dict(n=n, occ=occ, X=X, groupes=groupes, alpha=alpha, espaces=esp, formes=formes, R=R)
    return None


def coordonne(B, m):
    """L'espace engendré par B est-il engendré par des vecteurs de base ?"""
    supp = [i for i in range(m) if any(r[i] != 0 for r in B)]
    return len(supp) == len(B)


def C17():
    print('C17 · lemmes 3 et 4 et étape 1 sur de vrais schémas à espaces non coordonnés '
          '(formes résolues par le lemme 27)')
    rng = random.Random(9517)
    ok = True
    nb_sch = nb_fam = nb_noncoord = nb_det = 0
    serre = 0
    for (cl, n, Q, R, nbs) in ((K4, 4, 3, 2, 6), (K4, 4, 4, 2, 4), (FANO, 7, 3, 2, 2)):
        for _ in range(nbs):
            sch = schema_alea(rng, cl, n, Q, R)
            if sch is None:
                continue
            viol, okP = verifie_schema(sch)
            ok &= viol == 0 and okP
            nb_sch += 1
            nb_noncoord += sum(1 for t in sch['X'] for h, S in enumerate(sch['groupes'][t])
                               if sch['espaces'][t][h] and not coordonne(sch['espaces'][t][h], len(S)))
            occ = sch['occ']
            occ_de = {v: [o for o, (e, w) in enumerate(occ) if w == v] for v in range(n)}
            valeurs = {t: [[peval(x, t) for x in sch['formes'][o]] for o in range(len(occ))] for t in sch['X']}
            tableau = []
            for idx in itertools.product(*[[None] + occ_de[v] for v in range(n)]):
                F = [o for o in idx if o is not None]
                if not F:
                    continue
                vs = [occ[o][1] for o in F]
                s_ch = s_rg = 0
                rangs = {}
                for t in sch['X']:
                    dims = [len(B) for B in sch['espaces'][t]]
                    ch, borne = chute_fine(sch, F, t, dims)
                    rg = rank([[valeurs[t][o][w] for w in vs] for o in F])
                    rangs[t] = rg
                    if rg > borne:
                        ok = False
                    s_ch += ch
                    s_rg += len(F) - rg
                nb_fam += 1
                if s_rg > len(F) * R:
                    ok = False
                if s_rg == len(F) * R:
                    serre += 1
                if rng.random() < 0.02 and len(F) <= 4:
                    dN = pmat_det(matrice_famille(sch, F), len(F) * R)
                    nb_det += 1
                    if not dN or peval(dN, 0) != 1 or pdeg(dN) > len(F) * R:
                        ok = False
                    for t in sch['X']:
                        if ord_at(dN, t) < len(F) - rangs[t]:
                            ok = False
                tableau.append((len(F), s_ch, s_rg))
            pi = Fr(1, 2)
            Ech = sum(((pi / 3) ** k * (1 - pi) ** (n - k) * c1 for k, c1, c2 in tableau), Fr(0))
            Erg = sum(((pi / 3) ** k * (1 - pi) ** (n - k) * c2 for k, c1, c2 in tableau), Fr(0))
            ok &= Ech <= Erg <= pi * n * R
    rapport('(3) vérifiée ; rang N_F(t) ≤ Σ_h min(m_h, d_h + b_h) ; Σ_t (k − rang) ≤ kR ; ord_t det ≥ k − rang ; '
            'Σ_t E ch ≤ Σ_t E(k − rang) ≤ πnR (π = ½)', ok and nb_sch >= 8,
            f'{nb_sch} schémas, {nb_noncoord} espaces non coordonnés, {nb_fam} familles, {nb_det} déterminants '
            f'calculés, lemme 4 serré (égalité) pour {serre} familles')


# =============================================================== C18 : minorant du schéma par horaires, toute M0
def minorant_horaires_toute_M0(inst):
    """Minorant de max_t ρ^min_t valable pour toute M0 admissible (R_s = R + 1) : en chaque point et
    chaque groupe, plus grand ensemble sans cycle d'occurrences éloignées étrangères de variables distinctes,
    pour les arcs o → o′ si dist(d_{e_o}, a_{v_{o′}}) ≤ R_s − 1."""
    a, d, R = inst['a'], inst['d'], inst['R']
    Rs = R + 1
    occ = inst['occ']
    meilleur = 0
    par_t = []
    for ti, t in enumerate(inst['X']):
        H = 0
        for g, S in enumerate(inst['groupes'][t]):
            options = []
            for v in S:
                ov = [(e, w) for (e, w) in occ if w == v and d[e][ti] != g and dist(a[v], d[e]) >= Rs]
                if ov:
                    options.append([None] + ov)
            best = 0
            for choix in itertools.product(*options):
                U = [o for o in choix if o is not None]
                if len(U) <= best:
                    continue
                # sans cycle ?
                arcs = {i: [j for j in range(len(U)) if j != i and dist(d[U[i][0]], a[U[j][1]]) <= Rs - 1]
                        for i in range(len(U))}
                deg = {j: 0 for j in range(len(U))}
                for i in arcs:
                    for j in arcs[i]:
                        deg[j] += 1
                pile = [j for j in deg if deg[j] == 0]
                vus = 0
                while pile:
                    i = pile.pop()
                    vus += 1
                    for j in arcs[i]:
                        deg[j] -= 1
                        if deg[j] == 0:
                            pile.append(j)
                if vus == len(U):
                    best = len(U)
            H += best
        par_t.append(H)
    return max(par_t), par_t


def C18():
    print('C18 · minorant du schéma par horaires valable pour TOUTE M0 admissible (instances de B, R_s = R + 1)')
    ok = True
    strict = []
    for (nom, cl, n, r, Q, R, a, d) in INST_B:
        inst = instance_horaires(nom, cl, n, r, Q, R, [tup(x) for x in a], [tup(x) for x in d])
        H, par_t = minorant_horaires_toute_M0(inst)
        pmax, psum, temoin, Fo = optimum_perte(inst)
        hv = horaires_valeur(inst)
        hmax = hv[0][0]
        ok &= H <= hmax
        if H > pmax:
            strict.append(nom.split()[0])
        print(f'    {nom} : minorant toute M0 = {H} (par point {par_t}) ; meilleur des trois M0 = {hmax} ; '
              f'modèle ≤ {pmax} ; strictement plus cher que le modèle pour toute M0 : {"oui" if H > pmax else "non établi"}')
    rapport('minorant ≤ valeur atteinte par les M0 essayées (cohérence)', ok,
            f'écart strict démontré pour toute M0 sur : {strict}')


# =============================================================== principal
def main():
    t0 = time.time()
    print('CYC-0095 · expérience du rédacteur, version 2 — Python', sys.version.split()[0])
    for f in (C1, C2, C3, C4, C5, C6, C6bis, C7, C8, C9, C10, C11, C12, C13, C14, C15, C16, C17, C18):
        t = time.time()
        f()
        print(f'    ({f.__name__} : {time.time() - t:.1f} s)', flush=True)
    print()
    print(f'Durée totale : {time.time() - t0:.1f} s')
    if ECHECS:
        print('ÉCHECS :', ECHECS)
        sys.exit(1)
    print('SUCCÈS : tous les contrôles passent.')


if __name__ == '__main__':
    main()
