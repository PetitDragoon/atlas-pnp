"""CYC-0089 -- contrôles indépendants de l'auditeur : petits cas exacts.

Écrit sans lire le code des autres intervenants. Bibliothèque standard seule.
Rangs exacts : Fraction sur Q, entiers modulo p sur F_p.

A1  Certificats du théorème 9 (version 2) : appartenance à B', aucun arc u_i -> u_j (i < j),
    et décompte des arcs vers l'avant de l'énumération (3,2,2) de la version 1 ;
    l'ordre (3,2,2) de la version 2 est-il exactement l'inverse de celui de la version 1 ?
A2  Majorations par cliques (proposition 8) : matrices construites ici, admissibilité, rang
    exact sur Q et sur F_2 et F_3 : 8 pour (2,3,2), 10 pour (2,4,3), 9 pour (3,2,2),
    1 pour (2,Q,Q), Q <= 4.
A3  Théorème 7 (R = 1) : rang de I - V0 et ensemble acyclique de taille N(N-1)/2, sur Q et F_2.
A4  Proposition 10 (i) : construction explicite de Pi_s, V0, W0 et f(W0), rang exact contre la
    formule spectrale, sur Q et sur F_3, F_5 ; admissibilité de V0 f(W0).
A5  Proposition 10 (iii) sur F_p : témoin arithmétique.
A6  Théorème 3 : |S_H| = D rho en entiers, H(a) croissant le long des arcs, sur une grille.
A7  Plus grand ensemble acyclique de (3,2,2) par recherche exhaustive (contrôle de la remarque
    « l'ensemble acyclique de 8 est maximal »).
"""
from fractions import Fraction
from itertools import product, combinations
from math import comb
import random
import sys

random.seed(91)


def mots(r, Q):
    return list(product(range(r), repeat=Q))


def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)


def rang(rows, p=None):
    """Rang exact d'une liste de lignes (listes). p=None : sur Q (Fraction), sinon sur F_p."""
    m = [list(r) for r in rows]
    if not m:
        return 0
    ncol = len(m[0])
    if p is None:
        m = [[Fraction(v) for v in r] for r in m]
    else:
        m = [[v % p for v in r] for r in m]
    rk = 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(m)):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        if p is None:
            inv = 1 / m[rk][c]
        else:
            inv = pow(m[rk][c], p - 2, p)
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] * inv
                if p is None:
                    m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
                else:
                    m[i] = [(a - f * b) % p for a, b in zip(m[i], m[rk])]
        rk += 1
        if rk == len(m):
            break
    return rk


def lit(s):
    a, d = s.split("|")
    return (tuple(int(c) for c in a), tuple(int(c) for c in d))


def ok(cond, msg):
    if not cond:
        print("ÉCHEC :", msg)
        sys.exit(1)


# ---------------------------------------------------------------- A1
print("A1. Certificats du théorème 9")
cert = {
    (2, 3, 2): "000|110 001|110 011|110 101|110 000|101 011|101 000|011 000|111",
    (2, 4, 3): "0000|1110 0001|1110 0011|1110 0101|1110 1001|1110 0000|1101 0011|1101 0000|0111 0000|1011 0000|1111",
    (3, 2, 2): "11|22 10|22 01|22 00|22 01|12 00|12 00|21 00|11",
}
v1_322 = "00|11 00|12 00|21 00|22 01|12 01|22 10|22 11|22"


def arcs_avant(L, R):
    n = 0
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if dist(L[i][1], L[j][0]) <= R - 1:
                n += 1
    return n


for (r, Q, R), s in cert.items():
    L = [lit(t) for t in s.split()]
    ok(len(set(L)) == len(L), "doublon")
    ok(all(len(a) == Q and len(d) == Q and max(a + d) < r for a, d in L), "mots hors de [r]^Q")
    ok(all(dist(a, d) >= R for a, d in L), "hors de B'")
    n = arcs_avant(L, R)
    ok(n == 0, f"arc vers l'avant dans {r,Q,R}")
    print(f"  {(r, Q, R)} : {len(L)} étiquettes dans B', 0 arc vers l'avant")
L1 = [lit(t) for t in v1_322.split()]
print(f"  (3,2,2) version 1 : {arcs_avant(L1, 2)} arcs vers l'avant")
L2 = [lit(t) for t in cert[(3, 2, 2)].split()]
print(f"  ordre v2 == inverse exact de v1 ? {L2 == L1[::-1]}")
print(f"  inverse de v1 sans arc vers l'avant ? {arcs_avant(L1[::-1], 2) == 0} ; même ensemble ? {set(L1) == set(L2)}")

# ---------------------------------------------------------------- A2


def matrice_cliques(r, Q, R, cle):
    """Prop. 8 : M[u,w] = -1 dans une même partie (u != w), M[u,u] = 1 hors de B'.
    Renvoie la liste d'étiquettes, la matrice I - M et le nombre de parties."""
    W = mots(r, Q)
    B = [(a, d) for a in W for d in W]
    idx = {u: i for i, u in enumerate(B)}
    grp = {}
    for u in B:
        if dist(*u) >= R:
            grp.setdefault(cle(u), []).append(u)
    D = len(B)
    M = [[0] * D for _ in range(D)]
    for u in B:
        if dist(*u) < R:
            M[idx[u]][idx[u]] = 1
    for g in grp.values():
        for u in g:
            for w in g:
                if u != w:
                    M[idx[u]][idx[w]] = -1
    # admissibilité
    for u in B:
        for w in B:
            if M[idx[u]][idx[w]] != 0:
                ok(dist(u[1], w[0]) <= R - 1, f"non admissible {u} {w}")
    IM = [[(1 if i == j else 0) - M[i][j] for j in range(D)] for i in range(D)]
    return IM, len(grp)


def cle_code(Q, R):
    """r = 2 : groupe = (v = a xor d, a hors du support, classe de a|_T modulo C_m),
    C_m = F_2^m si m = R, code de poids pair si m = R + 1 (seuls cas employés ici)."""
    def cle(u):
        a, d = u
        v = tuple(x ^ y for x, y in zip(a, d))
        T = [t for t in range(Q) if v[t]]
        m = len(T)
        hors = tuple(a[t] for t in range(Q) if not v[t])
        aT = [a[t] for t in T]
        if m == R:
            classe = ()  # C_m = F_2^m : une seule classe modulo C_m
        elif m == R + 1:
            classe = (sum(aT) % 2,)  # quotient par le code pair : la parité
        else:
            raise ValueError
        return (v, hors, classe)
    return cle


print("A2. Majorations par cliques (proposition 8), rangs exacts")
for (Q, R, attendu) in [(3, 2, 8), (4, 3, 10)]:
    IM, k = matrice_cliques(2, Q, R, cle_code(Q, R))
    rq, r2, r3 = rang(IM), rang(IM, 2), rang(IM, 3)
    ok(k == attendu and rq == attendu and r2 == attendu and r3 == attendu, f"cliques (2,{Q},{R})")
    print(f"  (2,{Q},{R}) : {k} parties, admissible, rang Q/F2/F3 = {rq}/{r2}/{r3}")
IM, k = matrice_cliques(3, 2, 2, lambda u: tuple(frozenset(p) for p in zip(*u)))
rq, r2, r5 = rang(IM), rang(IM, 2), rang(IM, 5)
ok(k == 9 and rq == 9 and r2 == 9 and r5 == 9, "cliques (3,2,2)")
print(f"  (3,2,2) : {k} parties (paires non ordonnées), admissible, rang Q/F2/F5 = {rq}/{r2}/{r5}")
for Q in range(1, 5):
    IM, k = matrice_cliques(2, Q, Q, lambda u: tuple(frozenset(p) for p in zip(*u)))
    ok(k == 1 and rang(IM) == 1 and rang(IM, 2) == 1, f"c(2,{Q},{Q})")
print("  c(2,Q,Q) <= 1 pour Q = 1..4 (une clique, rang 1 sur Q et F2)")

# ---------------------------------------------------------------- A3
print("A3. Théorème 7 (R = 1)")
for (r, Q) in [(2, 1), (2, 2), (3, 1), (2, 3), (3, 2), (4, 1), (5, 1)]:
    W = mots(r, Q)
    N = len(W)
    B = [(a, d) for a in W for d in W]
    idx = {u: i for i, u in enumerate(B)}
    D = len(B)
    IM = [[0] * D for _ in range(D)]
    for u in B:
        i = idx[u]
        j = idx[(u[1], u[0])]
        IM[i][i] += 1
        IM[i][j] -= 1
        ok(dist(u[1], u[1]) == 0, "V0 admissible")
    ok(rang(IM) == N * (N - 1) // 2 and rang(IM, 2) == N * (N - 1) // 2, "rang I - V0")
    # ensemble acyclique : a < d dans l'ordre lexicographique, rangé par a décroissant
    S = sorted([(a, d) for a, d in B if a < d], key=lambda u: u[0], reverse=True)
    ok(len(S) == N * (N - 1) // 2 and arcs_avant(S, 1) == 0, "acyclique R=1")
print("  7 couples (r,Q) : rang(I - V0) = N(N-1)/2 sur Q et F2, ensemble acyclique de même taille")

# ---------------------------------------------------------------- A4
print("A4. Proposition 10 (i), (ii) : construction explicite contre formule spectrale")


def construit(r, Q, coeffs, p=None):
    """Matrice I - V0 f(W0), f = somme coeffs[k] X^k, sur Q (p=None) ou F_p (p impair)."""
    W = mots(r, Q)
    B = [(a, d) for a in W for d in W]
    idx = {u: i for i, u in enumerate(B)}
    D = len(B)

    def Pi(s):
        P = [[0] * D for _ in range(D)]
        for u in B:
            a, d = list(u[0]), list(u[1])
            a[s], d[s] = d[s], a[s]
            P[idx[u]][idx[(tuple(a), tuple(d))]] = 1
        return P

    def mul(X, Y):
        Yt = list(zip(*Y))
        return [[sum(x * y for x, y in zip(row, col) if x and y) for col in Yt] for row in X]

    un = Fraction(1, 2) if p is None else pow(2, p - 2, p)
    Pis = [Pi(s) for s in range(Q)]
    V0 = [[int(i == j) for j in range(D)] for i in range(D)]
    for P in Pis:
        V0 = mul(V0, P)
    W0 = [[un * (sum(int(i == j) - P[i][j] for P in Pis)) for j in range(D)] for i in range(D)]
    F = [[0] * D for _ in range(D)]
    Pk = [[int(i == j) for j in range(D)] for i in range(D)]
    for c in coeffs:
        F = [[F[i][j] + c * Pk[i][j] for j in range(D)] for i in range(D)]
        Pk = mul(Pk, W0)
    VF = mul(V0, F)
    if p is not None:
        VF = [[int(v) % p for v in row] for row in VF]
    IM = [[int(i == j) - VF[i][j] for j in range(D)] for i in range(D)]
    return B, IM, VF


def mult(r, Q, j):
    return comb(Q, j) * (r * (r - 1) // 2) ** j * (r * (r + 1) // 2) ** (Q - j)


ncas = 0
for (r, Q) in [(2, 2), (2, 3), (3, 2)]:
    for p in [None, 3, 5]:
        for deg in range(0, Q + 1):
            for _ in range(2):
                coeffs = [random.randint(-2, 2) for _ in range(deg + 1)]
                if p is None and random.random() < 0.5:
                    coeffs = [Fraction(random.randint(-3, 3), random.randint(1, 3)) for _ in range(deg + 1)]
                B, IM, VF = construit(r, Q, coeffs, p)
                R = deg + 1
                # admissibilité pour R = deg + 1
                for i, u in enumerate(B):
                    for j, w in enumerate(B):
                        if VF[i][j] != 0:
                            ok(dist(u[1], w[0]) <= R - 1, "V0 f(W0) non admissible")
                fj = [sum(c * j ** k for k, c in enumerate(coeffs)) for j in range(Q + 1)]
                if p is None:
                    attendu = sum(mult(r, Q, j) for j in range(Q + 1) if fj[j] != (-1) ** j)
                else:
                    attendu = sum(mult(r, Q, j) for j in range(Q + 1) if (fj[j] - (-1) ** j) % p != 0)
                ok(rang(IM, p) == attendu, f"formule spectrale {r,Q,p,coeffs}")
                ncas += 1
print(f"  {ncas} cas ((2,2),(2,3),(3,2) ; Q, F3, F5 ; degrés 0..Q) : admissible et rang = formule")

# ---------------------------------------------------------------- A5
print("A5. Proposition 10 (iii) sur F_p")
# f = X + 1 sur F_3, deg 1 (R = 2), non constant ; A_f = { j in [0,Q] : f(j) = (-1)^j dans F_3 }
p, R, Q = 3, 2, 6
A = [j for j in range(Q + 1) if ((j + 1) - (-1) ** j) % p == 0]
pairs = [j for j in A if j % 2 == 0]
print(f"  F_3, f = X + 1, R = 2, Q = 6 : A_f = {A}, pairs = {pairs} (borne annoncée R - 1 = 1)")
ok(len(pairs) > R - 1, "pas de témoin")
# pour r = 2, Q = 6, le rang sur F_3 qui en découle par la formule (i) :
r = 2
rg = sum(mult(r, Q, j) for j in range(Q + 1) if j not in A)
meilleur_Q = min(sum(mult(r, Q, j) for j in range(Q + 1) if j not in (i, i + 1)) for i in range(Q))
print(f"  rang sur F_3 de I - V0 f(W0) (formule (i)) : {rg} ; meilleure fenêtre de 2 entiers : {meilleur_Q}")

# ---------------------------------------------------------------- A6
print("A6. Théorème 3 : |S_H| = D rho et croissance de H(a) le long des arcs")
nt = 0
for r in range(2, 6):
    for Q in range(1, 5):
        if r ** (2 * Q) > 70000:
            continue
        W = mots(r, Q)
        hautes = set(range(r - r // 2, r))
        H = {x: sum(1 for c in x if c in hautes) for x in W}
        pH = Fraction(r // 2, r)
        for R in range(1, Q + 1):
            S = [(a, d) for a in W for d in W if H[d] - H[a] >= R]
            rho = sum(comb(Q, i) * pH ** i * (1 - pH) ** (Q - i) * comb(Q, j) * pH ** j * (1 - pH) ** (Q - j)
                      for i in range(Q + 1) for j in range(Q + 1) if i - j >= R)
            ok(Fraction(len(S)) == rho * r ** (2 * Q), "|S_H| != D rho")
            ok(all(dist(a, d) >= R for a, d in S), "S_H hors de B'")
            if len(S) <= 400:
                for u in S:
                    for w in S:
                        if u != w and dist(u[1], w[0]) <= R - 1:
                            ok(H[w[0]] >= H[u[0]] + 1, "H(a) ne croît pas")
            nt += 1
print(f"  {nt} triplets (r <= 5, Q <= 4, D <= 70000) : |S_H| = D rho exact, S_H dans B', croissance")

# ---------------------------------------------------------------- A7
print("A7. Plus grand ensemble acyclique de G_2 pour (3,2,2), par recherche exhaustive")
r, Q, R = 3, 2, 2
W = mots(r, Q)
Bp = [(a, d) for a in W for d in W if dist(a, d) >= R]
n = len(Bp)
succ = [0] * n
for i, u in enumerate(Bp):
    for j, w in enumerate(Bp):
        if i != j and dist(u[1], w[0]) <= R - 1:
            succ[i] |= 1 << j


def acyclique(mask):
    m = mask
    while m:
        puits = None
        x = m
        while x:
            b = x & -x
            i = b.bit_length() - 1
            if succ[i] & m == 0:
                puits = b
                break
            x ^= b
        if puits is None:
            return False
        m ^= puits
    return True


meilleur = 0
# séparation et évaluation : on ajoute les sommets dans l'ordre, on élague si le reste ne peut pas battre
def cherche(i, mask, taille):
    global meilleur
    if taille + (n - i) <= meilleur:
        return
    if i == n:
        meilleur = max(meilleur, taille)
        return
    m2 = mask | (1 << i)
    if acyclique(m2):
        cherche(i + 1, m2, taille + 1)
    cherche(i + 1, mask, taille)


cherche(0, 0, 0)
print(f"  |B'| = {n}, plus grand sous-ensemble induit acyclique = {meilleur}")
ok(meilleur == 8, "maximum acyclique (3,2,2) != 8")
print("FIN : tous les contrôles de l'auditeur (petits cas) passent")
