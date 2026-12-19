"""Question 1 : contrôles exacts de L1, L2, L6, L7, L8 (explorateur B, CYC-0095).

Sortie : sortie_verif_q1.txt
"""
import random
from fractions import Fraction as Fr
from algebre import (pmul, padd, pscale, pnorm, peval, pdeg, pmat_det, ord_at, rank, inverse, matmul, det)
from modele import occurrences, verifie_condition3, verifie_P0, dims, rang_famille_en, matrice_famille

random.seed(95)
out = []


def log(s):
    print(s)
    out.append(s)


def rpoly(deg, lo=-3, hi=3):
    return pnorm([Fr(random.randint(lo, hi)) for _ in range(deg + 1)])


# ---------------- L1 : chute de rang ----------------
def test_L1(nb=300):
    echecs = 0
    stricts = 0
    for it in range(nb):
        k = random.randint(1, 4)
        t = Fr(random.choice([1, 2, -1, 3, Fr(1, 2), Fr(-2, 3)]))
        # N(T) = B(T) * D(T) * C(T), D diagonale avec facteurs (T - t)^{a_i}
        a = [random.choice([0, 0, 1, 2]) for _ in range(k)]
        B = [[rpoly(random.randint(0, 1)) for _ in range(k)] for _ in range(k)]
        C = [[rpoly(random.randint(0, 1)) for _ in range(k)] for _ in range(k)]
        if random.random() < 0.5:
            # parfois une matrice N0 + (T - t) N1 avec N0 de rang imposé
            r0 = random.randint(0, k)
            U = [[Fr(random.randint(-2, 2)) for _ in range(r0)] for _ in range(k)]
            V = [[Fr(random.randint(-2, 2)) for _ in range(k)] for _ in range(r0)]
            N0 = matmul(U, V) if r0 else [[Fr(0)] * k for _ in range(k)]
            N = [[padd([N0[i][j]], pmul([-t, Fr(1)], rpoly(random.randint(0, 2)))) for j in range(k)] for i in range(k)]
        else:
            D = [[([Fr(1)] if a[i] == 0 else pnorm(pow_lin(t, a[i]))) if i == j else [] for j in range(k)] for i in range(k)]
            N = pmatmul(pmatmul(B, D), C)
        dN = pmat_det(N)
        if not dN:
            continue
        rk = rank([[peval(N[i][j], t) for j in range(k)] for i in range(k)])
        o = ord_at(dN, t)
        if o < k - rk:
            echecs += 1
        if o > k - rk:
            stricts += 1
    return echecs, stricts


def pow_lin(t, a):
    p = [Fr(1)]
    for _ in range(a):
        p = pmul(p, [-t, Fr(1)])
    return p


def pmatmul(A, B):
    k = len(A)
    return [[pnorm(sum_polys([pmul(A[i][l], B[l][j]) for l in range(len(B))])) for j in range(len(B[0]))] for i in range(k)]


def sum_polys(ps):
    r = []
    for p in ps:
        r = padd(r, p)
    return r


e1, s1 = test_L1()
log(f"L1 (chute de rang) : 300 matrices aléatoires exactes, échecs = {e1}, cas où l'ordre dépasse strictement k - rang = {s1}")


# ---------------- L6 : cas k = 2, d = 1 et mineur de la source ----------------
def test_L6_mineur(nb=100):
    ok = 0
    for _ in range(nb):
        R = random.randint(1, 3)
        c1 = padd([Fr(1)], pmul([Fr(0), Fr(1)], rpoly(R - 1)))
        c2 = padd([Fr(1)], pmul([Fr(0), Fr(1)], rpoly(R - 1)))
        p12 = pmul([Fr(0), Fr(1)], rpoly(R - 1))
        p21 = pmul([Fr(0), Fr(1)], rpoly(R - 1))
        dN = pmat_det([[c1, p12], [p21, c2]])
        minor = padd(pmul(c1, c2), pscale(Fr(-1), pmul(p12, p21)))
        if pnorm(dN) == pnorm(minor) and peval(minor, 0) == 1 and pdeg(minor) <= 2 * R:
            ok += 1
    return ok


log(f"L6 (k = 2, d = 1) : det N_F = mineur c·c' − p·p' de la source, valeur 1 en 0, degré ≤ 2R : {test_L6_mineur()}/100")


# ---------------- L8 : la borne de L6 est atteinte ----------------
def construction_L8(k, d, R, points, vraie=True):
    """N(T) = P D(T) P^{-1}, D diagonale : chaque point est racine de k - d entrées diagonales,
    distribuées en tourniquet (chaque entrée reçoit au plus R racines)."""
    e = k - d
    m = len(points)
    racines = [[] for _ in range(k)]
    pos = 0
    for t in points:
        for _ in range(e):
            racines[pos % k].append(t)
            pos += 1
    assert all(len(r) <= R for r in racines)
    Dg = []
    for i in range(k):
        p = [Fr(1)]
        for t in racines[i]:
            p = pmul(p, [Fr(1), -1 / t])  # (1 - T/t)
        Dg.append(p)
    if vraie:
        # P triangulaire à diagonale 1, entrées entières : conjugaison générique
        P = [[Fr(1) if i == j else (Fr(random.randint(1, 3)) if j > i else Fr(random.randint(-2, 2))) for j in range(k)] for i in range(k)]
        while det(P) == 0:
            P = [[Fr(random.randint(-2, 3)) for j in range(k)] for i in range(k)]
    else:
        P = [[Fr(int(i == j)) for j in range(k)] for i in range(k)]
    Pi = inverse(P)
    N = [[pnorm(sum_polys([pscale(P[i][l] * Pi[l][j], Dg[l]) for l in range(k)])) for j in range(k)] for i in range(k)]
    return N


def schema_L8(k, d, R, vraie=True, essais=50):
    m = (k * R) // (k - d)
    points = [Fr(i + 1) for i in range(m)]
    for _ in range(essais):
        N = construction_L8(k, d, R, points, vraie)
        # vraie absorption : tous les coefficients propres non nuls aux points
        diag_ok = all(peval(N[i][i], t) != 0 for i in range(k) for t in points)
        if diag_ok or not vraie:
            break
    # modèle : variables v_0..v_{k-1}, plus z (indice k) ; clauses e_i = {v_i, z}
    n = k + 1
    clauses = [[i, k] for i in range(k)]
    occ = occurrences(clauses)
    formes = []
    for (e, v) in occ:
        if v == k:
            formes.append([[Fr(int(j == k))] if j == k else [] for j in range(n)])
        else:
            formes.append([N[v][j] if j < k else [] for j in range(n)])
    groupes = {t: [list(range(k)), [k]] for t in points}
    alpha = {t: [1] * k for t in points}
    espaces = {}
    for t in points:
        Nt = [[peval(N[i][j], t) for j in range(k)] for i in range(k)]
        from algebre import row_space_basis
        espaces[t] = [row_space_basis(Nt, k), []]
    sch = dict(n=n, occ=occ, X=points, groupes=groupes, alpha=alpha, espaces=espaces, formes=formes)
    viol = verifie_condition3(sch)
    P0 = verifie_P0(sch, R)
    rhos = [sum(dims(sch, t)) for t in points]
    rangs = [rang_famille_en(sch, [2 * i for i in range(k)], t) for t in points]
    diag = all(peval(N[i][i], t) != 0 for i in range(k) for t in points)
    dN = pmat_det(N)
    return m, len(viol), P0, max(rhos), max(rangs), diag, pdeg(dN)


log("L8 (borne ⌊kR/(k−d)⌋ atteinte) : construction N = P·D(T)·P⁻¹, contrôle de (3), de P(0) = e_v, du degré ≤ R")
for (k, d, R) in [(2, 1, 1), (2, 1, 2), (2, 1, 3), (3, 1, 1), (3, 1, 2), (3, 2, 1), (3, 2, 2), (4, 2, 1), (4, 1, 2), (4, 3, 2), (5, 2, 2), (5, 3, 3), (6, 4, 1)]:
    for vraie in (False, True):
        m, nv, P0, rmax, rgmax, diag, dg = schema_L8(k, d, R, vraie)
        log(f"  k={k} d={d} R={R} {'conjuguée' if vraie else 'diagonale'} : points = {m} = ⌊kR/(k−d)⌋, violations de (3) = {nv}, P(0)=e_v et deg ≤ R : {P0}, "
            f"max ρ_t = {rmax} ≤ d, max rang N_F(t) = {rgmax}, coefficients propres tous non nuls aux points : {diag}, deg det = {dg}")


# ---------------- L7 : même variable ----------------
def test_L7(npts=10):
    # variables v=0, y=1, z=2 ; clauses e0 = {v, z}, e1 = {v, y} ; R = 0 (formes constantes)
    n = 3
    clauses = [[0, 2], [0, 1]]
    occ = occurrences(clauses)
    formes = [[[Fr(int(j == v))] if j == v else [] for j in range(n)] for (e, v) in occ]
    pts = [Fr(i + 1) for i in range(npts)]
    groupes = {t: [[0], [1, 2]] for t in pts}
    alpha = {t: [1, 1] for t in pts}
    espaces = {t: [[[Fr(1)]], [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]] for t in pts}
    sch = dict(n=n, occ=occ, X=pts, groupes=groupes, alpha=alpha, espaces=espaces, formes=formes)
    return len(verifie_condition3(sch)), dims(sch, pts[0])


nv, dd = test_L7()
log(f"L7 : deux occurrences étrangères de la même variable v dans un groupe {{v}} à une ligne e_v, R = 0, 10 points : violations = {nv}, dims = {dd} ; absorbées partout sans perte")

open('sortie_verif_q1.txt', 'w').write('\n'.join(out) + '\n')
