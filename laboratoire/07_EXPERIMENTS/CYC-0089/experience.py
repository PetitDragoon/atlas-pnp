#!/usr/bin/env python3
"""CYC-0089, rédacteur : expérience unique de la démonstration.

Exécution : python3 -I laboratoire/07_EXPERIMENTS/CYC-0089/experience.py
Bibliothèque standard seulement. Rangs exacts sur les rationnels (fractions.Fraction).

Chaque contrôle porte un nom (C1 à C12) repris dans la démonstration
laboratoire/05_PROOFS/DRAFTS/CYC-0089.md. Un contrôle échoue par une assertion.

Notations : N = r^Q mots, D = N^2 étiquettes, B' = { (a,d) : dist(a,d) >= R },
arc u -> w (u != w) si dist(d_u, a_w) <= R - 1. h = floor(r/2) lettres hautes,
H(x) = nombre de positions dont la lettre est haute, p_H = h/r, s = p_H (1 - p_H).
rho(r,Q,R) = P[X - X' >= R], X, X' indépendantes de loi Bin(Q, p_H).
Code repris en partie des explorateurs A, B et C du cycle (recopié et adapté).
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction as F
from math import comb, log, log2, sqrt, exp, pi, cos

T0 = time.time()
random.seed(20261207)


def titre(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78, flush=True)


# --------------------------------------------------------------------------
# outils exacts
# --------------------------------------------------------------------------

def mots(r, Q):
    return list(itertools.product(range(r), repeat=Q))


def dist(x, y):
    return sum(1 for s, t in zip(x, y) if s != t)


def etiquettes(r, Q):
    W = mots(r, Q)
    return [(a, d) for a in W for d in W]


def rang(rows):
    """Rang exact sur Q. rows : liste de dict {colonne: Fraction} (lignes creuses).
    Échelonnement incrémental : chaque ligne est réduite par les pivots connus."""
    piv = {}
    for row in rows:
        v = {k: F(x) for k, x in row.items() if x != 0}
        while v:
            c = min(v)
            if c in piv:
                p = piv[c]
                f = v[c] / p[c]
                for k, x in p.items():
                    y = v.get(k, 0) - f * x
                    if y == 0:
                        v.pop(k, None)
                    else:
                        v[k] = y
            else:
                piv[c] = v
                break
    return len(piv)


def graphe(lab, R, idx_sous=None):
    """Sommets de B' (dans lab, ou dans le sous-ensemble idx_sous), succ en masques."""
    pool = range(len(lab)) if idx_sous is None else idx_sous
    Bp = [i for i in pool if dist(lab[i][0], lab[i][1]) >= R]
    pos = {i: k for k, i in enumerate(Bp)}
    succ = []
    for i in Bp:
        di = lab[i][1]
        m = 0
        for j in Bp:
            if j != i and dist(di, lab[j][0]) <= R - 1:
                m |= 1 << pos[j]
        succ.append(m)
    return Bp, succ


def ordre_triangulaire(S, succ):
    """S masque. Renvoie une liste ordonnée u_1..u_k telle qu'aucun arc n'aille de
    u_i vers u_j pour i < j (on retire un puits à chaque pas), ou None si cycle."""
    reste = S
    ordre = []
    while reste:
        c = reste
        trouve = False
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            if succ[i] & reste & ~b == 0:
                reste ^= b
                ordre.append(i)
                trouve = True
                break
        if not trouve:
            return None
    return ordre


def mais_exact(succ, limite_noeuds=5_000_000):
    """Plus grand sous-ensemble induit acyclique (repris de l'explorateur B)."""
    n = len(succ)
    pred = [0] * n
    for i in range(n):
        m = succ[i]
        while m:
            b = m & -m
            pred[b.bit_length() - 1] |= 1 << i
            m ^= b
    deux = [succ[i] & pred[i] for i in range(n)]
    best = [0, 0]
    noeuds = [0]

    def acyc_avec(S, v):
        cible = 1 << v
        vus = 0
        front = succ[v] & S
        while front:
            if front & cible:
                return False
            vus |= front
            nouv = 0
            f = front
            while f:
                b = f & -f
                nouv |= succ[b.bit_length() - 1]
                f ^= b
            front = nouv & (S | cible) & ~vus
        return True

    def borne(cands):
        c = cands
        k = 0
        tot = bin(cands).count("1")
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            m = deux[i] & c
            if m:
                c ^= m & -m
                k += 1
        return tot - k

    def rec(S, taille, cands):
        noeuds[0] += 1
        if noeuds[0] > limite_noeuds:
            return
        if taille > best[0]:
            best[0], best[1] = taille, S
        if cands == 0 or taille + borne(cands) <= best[0]:
            return
        c = cands
        vmax, dmax = -1, -1
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            dg = bin((succ[i] | pred[i]) & cands).count("1")
            if dg > dmax:
                vmax, dmax = i, dg
        v = vmax
        S2 = S | (1 << v)
        nc = 0
        c = cands & ~(1 << v)
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            if acyc_avec(S2, i):
                nc |= b
        rec(S2, taille + 1, nc)
        rec(S, taille, cands & ~(1 << v))

    rec(0, 0, (1 << n) - 1)
    return best[0], best[1], noeuds[0] <= limite_noeuds


def mult(r, Q, j):
    return comb(Q, j) * (r * (r - 1) // 2) ** j * (r * (r + 1) // 2) ** (Q - j)


_CACHE_POT = {}


def compte_potentiel(r, Q, R):
    """|S_H| = D * rho exactement (entier). Poids et sommes cumulées mis en cache par (r, Q)."""
    if (r, Q) not in _CACHE_POT:
        h = r // 2
        w = [comb(Q, x) * h ** x * (r - h) ** (Q - x) for x in range(Q + 1)]
        suff = [0] * (Q + 2)
        for x in range(Q, -1, -1):
            suff[x] = suff[x + 1] + w[x]
        _CACHE_POT.clear()
        _CACHE_POT[(r, Q)] = (w, suff)
    w, suff = _CACHE_POT[(r, Q)]
    return sum(w[xp] * suff[xp + R] for xp in range(Q + 1) if xp + R <= Q)


def rho_exact(r, Q, R):
    return F(compte_potentiel(r, Q, R), r ** (2 * Q))


def log_ratio_int(a, b):
    """ln(a/b) pour de grands entiers positifs (précision flottante)."""
    return math.log(a) - math.log(b)


def H_pot(x, r):
    h = r // 2
    return sum(1 for c in x if c >= r - h)  # lettres hautes : les h plus grandes


_CACHE_FEN = {}


def fenetre_min(r, Q, R):
    """min sur les fenêtres de R entiers consécutifs de D - somme des mult : entier."""
    if (r, Q) not in _CACHE_FEN:
        pre = [0]
        for j in range(Q + 1):
            pre.append(pre[-1] + mult(r, Q, j))
        _CACHE_FEN.clear()
        _CACHE_FEN[(r, Q)] = pre
    pre = _CACHE_FEN[(r, Q)]
    D = r ** (2 * Q)
    best = D
    for s in range(-R + 1, Q + 1):
        lo, hi = max(0, s), min(Q, s + R - 1)
        best = min(best, D - (pre[hi + 1] - pre[lo]))
    return best


def interp_coeffs(pts):
    """Coefficients (base monomiale, Fraction) du polynôme de Lagrange
    passant par (j, (-1)^j), j dans pts."""
    deg = len(pts)
    coef = [F(0)] * deg
    for jj in pts:
        num = [F(1)]
        den = F(1)
        for kk in pts:
            if kk == jj:
                continue
            nouv = [F(0)] * (len(num) + 1)
            for t, c in enumerate(num):
                nouv[t + 1] += c
                nouv[t] -= kk * c
            num = nouv
            den *= (jj - kk)
        for t, c in enumerate(num):
            coef[t] += c * F((-1) ** jj) / den
    return coef


def evalp(coef, x):
    return sum(c * x ** t for t, c in enumerate(coef))


def meilleur_famille(r, Q, R):
    """Meilleur rang de I - V0 f(W0), deg f <= R-1, par la proposition 10 :
    rang = somme des mult(j) hors de l'ensemble d'accord. Exhaustif sur J."""
    D = r ** (2 * Q)
    m = [mult(r, Q, j) for j in range(Q + 1)]
    best = (D, None)
    for masque in range(1 << (Q + 1)):
        J = [j for j in range(Q + 1) if masque >> j & 1]
        if not J:
            continue
        base = J[:R]
        coef = interp_coeffs(base)
        if all(evalp(coef, j) == (-1) ** j for j in J):
            acc = [j for j in range(Q + 1) if evalp(coef, j) == (-1) ** j]
            rg = D - sum(m[j] for j in acc)
            if rg < best[0]:
                best = (rg, acc)
    return best


# --------------------------------------------------------------------------
# matrices creuses : W0, V0, f(W0)
# --------------------------------------------------------------------------

def construire(r, Q):
    lab = etiquettes(r, Q)
    idx = {u: i for i, u in enumerate(lab)}

    def Pi(s, u):
        a, d = list(u[0]), list(u[1])
        a[s], d[s] = d[s], a[s]
        return (tuple(a), tuple(d))

    W0 = []
    for u in lab:
        row = {}
        for s in range(Q):
            i = idx[u]
            row[i] = row.get(i, 0) + F(1, 2)
            k = idx[Pi(s, u)]
            row[k] = row.get(k, 0) - F(1, 2)
        W0.append({k: v for k, v in row.items() if v != 0})
    swap = [idx[(u[1], u[0])] for u in lab]
    Pis = [[idx[Pi(s, u)] for u in lab] for s in range(Q)]
    return lab, idx, W0, swap, Pis


def mat_mul(A, B):
    out = []
    for row in A:
        res = {}
        for k, x in row.items():
            for j, y in B[k].items():
                res[j] = res.get(j, 0) + x * y
        out.append({j: v for j, v in res.items() if v != 0})
    return out


def poly_mat(W0, coef):
    D = len(W0)
    res = [{i: coef[-1]} if coef[-1] != 0 else {} for i in range(D)]
    for c in reversed(coef[:-1]):
        res = mat_mul(res, W0)
        for i in range(D):
            res[i][i] = res[i].get(i, 0) + c
            if res[i][i] == 0:
                del res[i][i]
    return res


# --------------------------------------------------------------------------
# C1. Spectre de W0 et identité V0 = (-1)^{W0}
# --------------------------------------------------------------------------
titre("C1. Multiplicités de W0, commutation des Pi_s, V0 = (-1)^{W0} [exact]")
for r, Q in [(2, 1), (2, 2), (3, 1), (2, 3), (3, 2)]:
    lab, idx, W0, swap, Pis = construire(r, Q)
    D = len(lab)
    for s in range(Q):
        assert all(Pis[s][Pis[s][i]] == i for i in range(D))          # involution
        for t in range(Q):
            assert all(Pis[s][Pis[t][i]] == Pis[t][Pis[s][i]] for i in range(D))
    for j in range(Q + 1):
        Mj = [dict(row) for row in W0]
        for i in range(D):
            Mj[i][i] = Mj[i].get(i, 0) - j
        assert D - rang(Mj) == mult(r, Q, j), (r, Q, j)
    assert sum(mult(r, Q, j) for j in range(Q + 1)) == D
    # V0 = p(W0) avec p interpolant (-1)^j en j = 0..Q
    P = poly_mat(W0, interp_coeffs(list(range(Q + 1))))
    V0 = [{swap[i]: F(1)} for i in range(D)]
    assert P == V0, (r, Q)
    # V0 est bien le produit des Pi_s
    comp = list(range(D))
    for s in range(Q):
        comp = [Pis[s][i] for i in comp]
    assert comp == swap
    print(f"  (r,Q)=({r},{Q}) D={D} : multiplicités = {[mult(r, Q, j) for j in range(Q + 1)]}, V0 = (-1)^W0 vérifié")

# --------------------------------------------------------------------------
# C2. Admissibilité et rang de V0 f(W0)
# --------------------------------------------------------------------------
titre("C2. Admissibilité et rang exact de V0 f(W0) (proposition 10) [exact]")
for r, Q, R in [(2, 2, 1), (2, 2, 2), (3, 1, 1), (2, 3, 1), (2, 3, 2), (2, 3, 3), (3, 2, 1), (3, 2, 2)]:
    lab, idx, W0, swap, Pis = construire(r, Q)
    D = len(lab)
    familles = [[0], [1]]                                     # f = 1, f = -1
    familles += [list(range(s, s + R)) for s in range(0, Q + 2 - R)]
    familles += [sorted(random.sample(range(Q + 1), min(R, Q + 1))) for _ in range(2)]
    vus = []
    for pts in familles:
        coef = interp_coeffs(pts)
        assert len(coef) <= R
        F_ = poly_mat(W0, coef)
        M = [F_[swap[i]] for i in range(D)]                   # (V0 F)[u,:] = F[swap(u),:]
        for i, row in enumerate(M):
            for k in row:
                assert dist(lab[i][1], lab[k][0]) <= R - 1    # admissible
        IM = []
        for i, row in enumerate(M):
            v = {k: -x for k, x in row.items()}
            v[i] = v.get(i, 0) + 1
            IM.append(v)
        acc = [j for j in range(Q + 1) if evalp(coef, j) == (-1) ** j]
        pred = D - sum(mult(r, Q, j) for j in acc)
        rg = rang(IM)
        assert rg == pred, (r, Q, R, pts, rg, pred)
        vus.append(rg)
    print(f"  ({r},{Q},{R}) D={D} : {len(familles)} polynômes, admissibles, rangs {sorted(set(vus))} = formule spectrale")

# meilleur de la famille, par la proposition 10 (exhaustif sur l'ensemble d'accord)
fam = {}
for r, Q, R in [(2, 3, 2), (2, 4, 3), (3, 2, 2), (2, 4, 2), (2, 2, 1), (3, 2, 1)]:
    fam[(r, Q, R)] = meilleur_famille(r, Q, R)
    print(f"  meilleur V0 f(W0) pour ({r},{Q},{R}) : rang {fam[(r, Q, R)][0]}, ensemble d'accord {fam[(r, Q, R)][1]}")
assert fam[(2, 3, 2)][0] == 10 and fam[(2, 4, 3)][0] == 13 and fam[(3, 2, 2)][0] == 9
# vérification directe sur (2,3,2) : le meilleur f réalise le rang 10
lab, idx, W0, swap, Pis = construire(2, 3)
coef = interp_coeffs(fam[(2, 3, 2)][1][:2])
F_ = poly_mat(W0, coef)
IM = []
for i in range(len(lab)):
    v = {k: -x for k, x in F_[swap[i]].items()}
    v[i] = v.get(i, 0) + 1
    IM.append(v)
assert rang(IM) == 10
print("  rang 10 du meilleur f pour (2,3,2) vérifié sur la matrice 64 x 64")

# --------------------------------------------------------------------------
# C3. Réduction : étiquettes à diagonale libre
# --------------------------------------------------------------------------
titre("C3. Réduction au minrang sur B' (théorème 1) [exact]")
for r, Q, R in [(2, 2, 1), (2, 2, 2), (2, 3, 2), (3, 2, 2), (2, 4, 3)]:
    lab = etiquettes(r, Q)
    D = len(lab)
    Bp = [i for i, (a, d) in enumerate(lab) if dist(a, d) >= R]
    nb = sum(comb(Q, k) * (r - 1) ** k for k in range(R, Q + 1)) * r ** Q
    assert len(Bp) == nb                                          # |B'| = D P[Bin(Q,1-1/r) >= R]
    for i, (a, d) in enumerate(lab):                              # diagonale libre hors de B'
        assert (dist(d, a) <= R - 1) == (i not in set(Bp))
    sBp = set(Bp)
    for essai in range(3):
        # M' admissible aléatoire sur B' x B' (diagonale forcée à 0 sur B')
        Mp = {}
        for i in Bp:
            row = {}
            for j in Bp:
                if j != i and dist(lab[i][1], lab[j][0]) <= R - 1 and random.random() < 0.5:
                    row[j] = F(random.randint(-3, 3))
            Mp[i] = row
        sous = []
        for i in Bp:
            v = {j: -x for j, x in Mp[i].items() if x != 0}
            v[i] = v.get(i, 0) + 1
            sous.append(v)
        rg_sous = rang(sous)
        # prolongement : M[u,u] = 1 hors de B'
        tout = []
        for i in range(D):
            if i in sBp:
                v = {j: -x for j, x in Mp[i].items() if x != 0}
                v[i] = v.get(i, 0) + 1
            else:
                v = {}                                            # ligne nulle de I - M
            tout.append(v)
        assert rang(tout) == rg_sous
    print(f"  ({r},{Q},{R}) : |B'| = {len(Bp)} = formule ; prolongement de rang égal (3 essais)")

# --------------------------------------------------------------------------
# C4. Ensemble du potentiel S_H
# --------------------------------------------------------------------------
titre("C4. Ensemble du potentiel : inclus dans B', acyclique, |S_H| = D rho (théorème 3) [exact]")
cas_pot = [(2, Q, R) for Q in range(1, 6) for R in range(1, Q + 1)]
cas_pot += [(3, Q, R) for Q in range(1, 4) for R in range(1, Q + 1)]
cas_pot += [(4, Q, R) for Q in range(1, 3) for R in range(1, Q + 1)]
cas_pot += [(5, 2, 1), (5, 2, 2), (6, 2, 2), (7, 1, 1)]
for r, Q, R in cas_pot:
    lab = etiquettes(r, Q)
    S = [u for u in lab if H_pot(u[1], r) - H_pot(u[0], r) >= R]
    assert len(S) == compte_potentiel(r, Q, R)
    for (a, d) in S:
        assert dist(a, d) >= R
    for u in S:
        for w in S:
            if u != w and dist(u[1], w[0]) <= R - 1:
                assert H_pot(w[0], r) > H_pot(u[0], r)          # H(a) croît strictement le long des arcs
# rang plein du bloc pour des M admissibles aléatoires
for r, Q, R in [(2, 3, 2), (2, 4, 2), (3, 2, 1), (3, 3, 2), (4, 2, 2)]:
    lab = etiquettes(r, Q)
    S = sorted([u for u in lab if H_pot(u[1], r) - H_pot(u[0], r) >= R], key=lambda u: -H_pot(u[0], r))
    sub = []
    for i, u in enumerate(S):
        v = {}
        for k, w in enumerate(S):
            x = F(int(i == k))
            if dist(u[1], w[0]) <= R - 1:
                x -= F(random.randint(-3, 3))
            if x != 0:
                v[k] = x
        sub.append(v)
    assert rang(sub) == len(S)
print(f"  {len(cas_pot)} cas : S_H inclus dans B', H(a) strictement croissant le long des arcs, |S_H| = D rho")
print("  5 cas : sous-matrice de I - M sur S_H de rang plein pour M admissible aléatoire")

# --------------------------------------------------------------------------
# C5. R = 1 : valeur exacte
# --------------------------------------------------------------------------
titre("C5. R = 1 : c(r,Q,1) = (D - sqrt D)/2 (théorème 7) [exact]")
for r, Q in [(2, 1), (2, 2), (3, 1), (2, 3), (3, 2), (4, 1), (4, 2), (5, 1)]:
    N = r ** Q
    lab = etiquettes(r, Q)
    D = len(lab)
    W = mots(r, Q)
    lam = {x: i for i, x in enumerate(W)}
    S = [u for u in lab if lam[u[0]] < lam[u[1]]]
    assert len(S) == N * (N - 1) // 2
    for u in S:
        for w in S:
            if u != w and w[0] == u[1]:                           # arc pour R = 1
                assert lam[w[0]] > lam[u[0]]
    idx = {u: i for i, u in enumerate(lab)}
    IM = []
    for i, (a, d) in enumerate(lab):
        v = {i: F(1)}
        k = idx[(d, a)]
        v[k] = v.get(k, 0) - 1                                    # M = V0
        IM.append({k2: x for k2, x in v.items() if x != 0})
        assert dist(d, d) == 0                                    # admissible
    assert rang(IM) == N * (N - 1) // 2
    print(f"  ({r},{Q},1) : ensemble acyclique {len(S)} et rang(I - V0) = {N * (N - 1) // 2}")

# --------------------------------------------------------------------------
# C6. Certificats (2,3,2) = 8, (2,4,3) = 10 ; (3,2,2) dans [8, 9] ; c(2,Q,Q) = 1
# --------------------------------------------------------------------------
titre("C6. Certificats de valeurs exactes (proposition 8, théorème 9) [exact]")


def partition_codes(Q, R):
    """Proposition 8 (r = 2) avec, pour chaque poids m, le code linéaire : espace entier si
    m - R + 1 <= 1, code de poids pair si m - R + 1 = 2. Renvoie les blocs (listes d'étiquettes)."""
    blocs = {}
    for a in itertools.product((0, 1), repeat=Q):
        for v in itertools.product((0, 1), repeat=Q):
            m = sum(v)
            if m < R:
                continue
            dmin = m - R + 1
            assert dmin <= 2, "code non prévu"
            d = tuple(x ^ y for x, y in zip(a, v))
            S = [t for t in range(Q) if v[t]]
            dehors = tuple(a[t] for t in range(Q) if not v[t])
            synd = () if dmin <= 1 else (sum(a[t] for t in S) % 2,)
            blocs.setdefault((v, dehors, synd), []).append((a, d))
    return list(blocs.values())


def verifier_partition(r, Q, R, blocs):
    lab = etiquettes(r, Q)
    idx = {u: i for i, u in enumerate(lab)}
    part = {}
    for p, P in enumerate(blocs):
        for u in P:
            part[idx[u]] = p
    Bp = [i for i, (a, d) in enumerate(lab) if dist(a, d) >= R]
    assert sorted(part) == Bp                                     # partition de B'
    rows = []
    for i, (a, d) in enumerate(lab):
        if i not in part:
            rows.append({})                                       # M[u,u] = 1 : ligne nulle
            continue
        v = {}
        for w in blocs[part[i]]:
            j = idx[w]
            if j != i:
                assert dist(d, w[0]) <= R - 1                     # M[u,w] = -1 admissible
            v[j] = F(1)
        rows.append(v)
    return rang(rows)


SETS = {
    (2, 3, 2): ['000|011', '000|101', '000|110', '000|111', '001|110', '011|101', '011|110', '101|110'],
    (2, 4, 3): ['0000|0111', '0000|1011', '0000|1101', '0000|1110', '0000|1111', '0001|1110',
                '0011|1101', '0011|1110', '0101|1110', '1001|1110'],
    (3, 2, 2): ['00|11', '00|12', '00|21', '00|22', '01|12', '01|22', '10|22', '11|22'],
}


def verifier_acyclique(r, Q, R, chaines):
    lab = etiquettes(r, Q)
    U = [(tuple(map(int, s.split('|')[0])), tuple(map(int, s.split('|')[1]))) for s in chaines]
    for a, d in U:
        assert dist(a, d) >= R                                    # dans B'
    succ = []
    for u in U:
        m = 0
        for k, w in enumerate(U):
            if w != u and dist(u[1], w[0]) <= R - 1:
                m |= 1 << k
        succ.append(m)
    ordre = ordre_triangulaire((1 << len(U)) - 1, succ)
    assert ordre is not None
    ordonne = [U[i] for i in ordre]
    for i, u in enumerate(ordonne):                               # zéros forcés au-dessus de la diagonale
        for w in ordonne[i + 1:]:
            assert dist(u[1], w[0]) >= R
    return ["".join(map(str, a)) + "|" + "".join(map(str, d)) for a, d in ordonne]


for (r, Q, R), k in [((2, 3, 2), 8), ((2, 4, 3), 10)]:
    blocs = partition_codes(Q, R)
    rg = verifier_partition(r, Q, R, blocs)
    ordonne = verifier_acyclique(r, Q, R, SETS[(r, Q, R)])
    assert rg == k and len(ordonne) == k
    lab = etiquettes(r, Q)
    Bp, succ = graphe(lab, R)
    mais, _, exact = mais_exact(succ)
    assert exact and mais == k
    print(f"  c({r},{Q},{R}) = {k} : partition en {len(blocs)} cliques, rang exact {rg} ; "
          f"ensemble triangulaire de taille {k} ; plus grand acyclique (exhaustif) = {mais}")
    print(f"     ordre triangulaire : {ordonne}")
    print(f"     potentiel seul : {compte_potentiel(r, Q, R)} ; meilleur V0 f(W0) : {fam[(r, Q, R)][0]}")


# (3,2,2) : borne inférieure 8 (acyclique), borne supérieure 9 (partition en cliques de B)
def partition_min(n, bi, borne_inf, limite=2_000_000):
    best = [n + 1, None]
    noeuds = [0]
    ordre = sorted(range(n), key=lambda i: bin(bi[i]).count("1"))

    def rec(k, parts, membres):
        noeuds[0] += 1
        if noeuds[0] > limite or len(parts) >= best[0]:
            return
        if k == n:
            best[0], best[1] = len(parts), [p[:] for p in membres]
            return
        v = ordre[k]
        for i2 in range(len(parts)):
            if parts[i2] & ~bi[v] == 0:
                parts[i2] |= 1 << v
                membres[i2].append(v)
                rec(k + 1, parts, membres)
                membres[i2].pop()
                parts[i2] &= ~(1 << v)
                if best[0] <= borne_inf:
                    return
        if len(parts) + 1 < best[0]:
            parts.append(1 << v)
            membres.append([v])
            rec(k + 1, parts, membres)
            parts.pop()
            membres.pop()

    rec(0, [], [])
    return best[0], best[1], noeuds[0] <= limite


lab = etiquettes(3, 2)
Bp, succ = graphe(lab, 2)
n = len(Bp)
bi = [0] * n
for i in range(n):
    for j in range(n):
        if (succ[i] >> j & 1) and (succ[j] >> i & 1):
            bi[i] |= 1 << j
k9, parts, exh = partition_min(n, bi, 8)
blocs = [[lab[Bp[v]] for v in P] for P in parts]
rg = verifier_partition(3, 2, 2, blocs)
ordonne = verifier_acyclique(3, 2, 2, SETS[(3, 2, 2)])
mais, _, exact = mais_exact(succ)
assert rg == 9 and len(ordonne) == 8 and mais == 8 and exact
print(f"  8 <= c(3,2,2) <= 9 : acyclique 8 (= plus grand, exhaustif), partition en {k9} cliques de rang {rg} "
      f"(partition minimale : {exh})")
print(f"     blocs : {[['%s|%s' % (''.join(map(str, a)), ''.join(map(str, d))) for a, d in B] for B in blocs]}")

for Q in range(1, 7):
    blocs = partition_codes(Q, Q)
    rg = verifier_partition(2, Q, Q, blocs)
    assert rg == 1 and compte_potentiel(2, Q, Q) == 1
print("  c(2,Q,Q) = 1 pour Q = 1..6 : une clique, rang 1 ; potentiel = 1")

# proposition 8 en formule, comparée aux bornes
print("  borne de la proposition 8 (codes de distance <= 2) sur r = 2 :")
for Q, R in [(3, 2), (4, 3), (5, 4), (6, 5), (4, 2)]:
    lab_ok = all(m - R + 1 <= 2 for m in range(R, Q + 1))
    if not lab_ok:
        continue
    val = sum(comb(Q, m) * 2 ** (Q - m) * 2 ** (m - (m if m - R + 1 <= 1 else m - 1)) for m in range(R, Q + 1))
    print(f"     (2,{Q},{R}) : partition {val}, potentiel {compte_potentiel(2, Q, R)}, "
          f"fenêtre {fenetre_min(2, Q, R)}")

# --------------------------------------------------------------------------
# C7. Inégalités finies employées par les preuves (grilles)
# --------------------------------------------------------------------------
titre("C7. Inégalités finies des preuves, sur grilles")
# (i) C(2Q,Q) >= 4^Q / (2 sqrt Q), sous la forme entière C(2Q,Q)^2 * 4Q >= 16^Q
for Q in range(1, 3001):
    assert comb(2 * Q, Q) ** 2 * 4 * Q >= 16 ** Q
print("  (i) C(2Q,Q) >= 4^Q/(2 sqrt Q) pour Q = 1..3000 [exact, entiers]")
# (ii) ln(1-y) >= -y/(1-y), 1 - cos t >= 2 t^2/pi^2, ln((1-a)/(1+b)) >= -a/(1-a) - b
for i in range(1, 10000):
    y = i / 10000
    assert log(1 - y) >= -y / (1 - y) - 1e-15
    t = pi * i / 10000
    assert 1 - cos(t) >= 2 * t * t / pi ** 2 - 1e-15
print("  (ii) ln(1-y) >= -y/(1-y) et 1 - cos t >= 2t^2/pi^2 sur une grille de 10^4 points [flottants]")
# (iii) forme r pair : rho >= exp(-R^2/(Q-R+1)) / (2 sqrt Q), et C(2Q,Q+R)/C(2Q,Q) >= exp(-R^2/(Q-R+1))
n_iii = 0
for Q in range(1, 301):
    for R in range(1, Q + 1):
        lhs = log_ratio_int(comb(2 * Q, Q + R), comb(2 * Q, Q))
        assert lhs >= -R * R / (Q - R + 1) - 1e-9
        rho = compte_potentiel(2, Q, R)
        assert log(rho) - 2 * Q * log(2) >= -R * R / (Q - R + 1) - log(2 * sqrt(Q)) - 1e-9
        n_iii += 1
print(f"  (iii) forme r pair (théorème 4 b) : {n_iii} couples (Q,R), Q <= 300 [entiers exacts, log flottant]")


# (iv) forme petit R (théorème 4 a), tout r
def s_de(r):
    h = r // 2
    return (h / r) * (1 - h / r)


n_iv = 0
for r in range(2, 10):
    for Q in range(1, 81):
        s = s_de(r)
        for R in range(1, Q + 1):
            borne = 0.5 * (1 - (2 * R - 1) * sqrt(pi) / (4 * sqrt(s * Q)))
            if borne <= 0:
                break
            rho = compte_potentiel(r, Q, R) / r ** (2 * Q)
            assert rho >= borne - 1e-12, (r, Q, R)
            n_iv += 1
print(f"  (iv) forme petit R : {n_iv} triplets, r = 2..9, Q <= 80 [exact puis flottant]")


# (v) lemme G (théorème 5), m = 1 et m = ceil(sqrt Q), tout r
def borne_G(r, Q, R, m):
    h = r // 2
    pH = h / r
    s = pH * (1 - pH)
    J1 = (R + 1) // 2 + m - 1
    alpha = J1 / ((Q + 1) * pH)
    if alpha >= 1:
        return None
    K = (2 - alpha) / (1 - alpha)
    # renvoie ln de la borne : ln(m^2) - ln(16 Q) - K J1 (J1+1) / (2 s (Q+1))
    return 2 * log(m) - log(16 * Q) - K * J1 * (J1 + 1) / (2 * s * (Q + 1))


n_v = 0
for r in list(range(2, 10)) + [16, 17, 100, 101]:
    for Q in range(1, 91):
        for R in range(1, Q + 1):
            lr = log(compte_potentiel(r, Q, R)) - 2 * Q * log(r) if compte_potentiel(r, Q, R) > 0 else -1e300
            for m in (1, math.isqrt(Q - 1) + 1 if Q > 1 else 1):
                b = borne_G(r, Q, R, m)
                if b is None:
                    continue
                assert lr >= b - 1e-9, (r, Q, R, m)
                n_v += 1
print(f"  (v) théorème 6, lemme G (m = 1 et m = ceil sqrt Q) : {n_v} cas, r dans 2..9, 16, 17, 100, 101, Q <= 90")
# (v bis) théorème 4 (c) et théorème 6 (c, d)
n_vb = 0
for r in range(2, 10):
    for Q in range(16, 301):
        D = r ** (2 * Q)
        sq = sqrt(Q)
        for R in range(1, Q + 1):
            lr = log(compte_potentiel(r, Q, R)) - 2 * Q * log(r)
            x = R * R / Q
            if r % 2 == 0 and R <= sq:
                assert lr >= log(exp(-64 / 9) / 2) - 1e-9
                n_vb += 1
            if r % 2 == 0 and sq <= R <= Q / 4:
                assert lr >= log(0.5) - 8 * x - 1e-9
                n_vb += 1
            if Q >= 100 and R <= sq:
                assert lr >= -16.3 - log(16) - 1e-9
                n_vb += 1
            if Q >= 64 and sq <= R <= Q / 8:
                assert lr >= -67.5 * x - log(16) - 1e-9
                n_vb += 1
print(f"  (v bis) delta = e^(-64/9)/2, (1/2)e^(-8x) (r pair), e^(-16.3)/16 et e^(-67.5x)/16 (tout r) : {n_vb} cas")
# (vi) mode : max_k b(k) >= 1/(4 sqrt Q) et mode en floor((Q+1)p)
n_vi = 0
for r in range(2, 12):
    h = r // 2
    for Q in range(1, 301):
        w = [comb(Q, x) * h ** x * (r - h) ** (Q - x) for x in range(Q + 1)]
        k0 = (Q + 1) * h // r
        assert w[k0] == max(w)
        assert (w[k0] * 4) ** 2 * Q >= r ** (2 * Q)              # b(k0) >= 1/(4 sqrt Q), forme entière
        n_vi += 1
print(f"  (vi) mode floor((Q+1)p_H) et b(k0) >= 1/(4 sqrt Q) : {n_vi} couples (r,Q) [exact, entiers]")


# (vii) bornes supérieures (théorème 11) : fenêtre <= forme KL <= 2 D exp(-R^2/(2Q)) ; fenêtre, parité, échange
def KL(q, p):
    if q <= 0:
        return log(1 / (1 - p))
    if q >= 1:
        return log(1 / p)
    return q * log(q / p) + (1 - q) * log((1 - q) / (1 - p))


def borne_KL(r, Q, R):
    """D [ exp(-R^2/(8 Q sig+^2)) + exp(-R^2/(8 Q p(1-p))) ] / D, termes nuls hors support."""
    p = (r - 1) / (2 * r)
    dl = R / (2 * Q)
    sp = (p + dl) * (1 - p - dl) if p + dl <= 0.5 else 0.25
    t1 = 0.0 if p + dl > 1 else exp(-R * R / (8 * Q * sp))
    t2 = 0.0 if p - dl < 0 else exp(-R * R / (8 * Q * p * (1 - p)))
    return t1 + t2


n_vii = 0
for r in range(2, 10):
    for Q in range(1, 121):
        D = r ** (2 * Q)
        N = r ** Q
        nbp = [sum(comb(Q, k) * (r - 1) ** k for k in range(R, Q + 1)) * N for R in range(Q + 2)]
        for R in range(1, Q + 1):
            fen = fenetre_min(r, Q, R)
            assert fen / D <= borne_KL(r, Q, R) + 1e-12, (r, Q, R)
            assert borne_KL(r, Q, R) <= 2 * exp(-R * R / (2 * Q)) + 1e-12
            # queues de Chernoff exactes : P[W >= Q(p+dl)] <= exp(-Q KL)
            assert nbp[R] % 2 == 0
            assert compte_potentiel(r, Q, R) <= min(fen, nbp[R] // 2, (D - N) // 2)
            n_vii += 1
print(f"  (vii) fenêtre <= forme KL <= 2 exp(-R^2/(2Q)) ; D rho <= min(fenêtre, |B'|/2, (D - sqrt D)/2) : {n_vii} cas")
# (viii) C(n,q) >= (n/q)^q, et C_q = 3^n si q >= n
for nn in range(1, 61):
    for q in range(1, nn + 1):
        assert comb(nn, q) * q ** q >= nn ** q
    assert sum(2 ** s * comb(nn, s) for s in range(nn + 1)) == 3 ** nn
print("  (viii) C(n,q) >= (n/q)^q pour n <= 60, et somme 2^s C(n,s) = 3^n [exact]")
# (ix) plafond des ensembles indépendants (McDiarmid) et alpha = max |A||Delta|
for r, Q in [(2, 3), (2, 4), (3, 2)]:
    W = mots(r, Q)
    D = len(W) ** 2
    for R in range(1, Q + 1):
        boule = [sum(1 << i for i, y in enumerate(W) if dist(x, y) <= R - 1) for x in W]
        best = 0
        for masque in range(1, 1 << len(W)):
            nd = sum(1 for b in boule if b & masque == 0)
            best = max(best, bin(masque).count("1") * nd)
        assert best <= D * exp(-R * R / Q) + 1e-9
        print(f"  (ix) ({r},{Q},{R}) : max |A||Delta| = {best} <= D e^(-R^2/Q) = {D * exp(-R * R / Q):.2f} ;"
              f" potentiel {compte_potentiel(r, Q, R)}")

# --------------------------------------------------------------------------
# C8. Constantes de la chaîne du plancher (théorème 14)
# --------------------------------------------------------------------------
titre("C8. Constantes numériques du plancher (théorème 14)")
pH = 99 / 200
assert all((r // 2) / r >= pH for r in range(100, 5000))
s_min = 0.25 - 1 / 40000
assert all(s_de(r) >= s_min - 1e-15 for r in range(100, 5000))
yR = (1 / 50 + 2 ** -16) / 3                       # majorant de R/Q
alpha = yR / pH                                    # alpha <= (R+1)/(2(Q+1)p_H) <= R/(p_H Q)
assert alpha < 0.013479
K = (2 - alpha) / (1 - alpha) / (8 * s_min)
assert K <= 1.007
assert all((R + 2) ** 2 <= 1.1 * R * R + 44 for R in range(1, 100001))
Qmin = 3 / (1 / 50 + 2 ** -16)
assert Qmin > 149.88 and 1.007 * 44 * (1 / 50 + 2 ** -16) / 3 <= 0.29562
assert log(log2(100) / 8) >= -0.18575
assert 0.29562 + 0.18575 <= 0.4814
assert log(2) - 0.4814 > 0                         # donc ln(r/eps) - 0.4814 > 2 ln(1/eps)
assert 1.007 * 1.1 <= 1.1077
cst = 8 / (1.1077 * log(2))
assert cst >= 10.419
assert 3 * sqrt(10.419) >= 9.6835
assert all(2 ** l >= 67.3 * sqrt(l) for l in range(16, 400))
assert 0.0038 * log(50) * 67.3 >= 1                # 1/n <= 0.0038 L / sqrt(l)
assert (9.6835 - 0.0038) / log(2) >= 13.95
C0 = 13.9


def h_lam(lam):
    """h(lambda) = sqrt(C0) ((ln 2/2) lambda + ln 4 - 2 ln lambda) - lambda/2."""
    return sqrt(C0) * (log(2) / 2 * lam + log(4) - 2 * log(lam)) - lam / 2


assert all(h_lam(24 + i / 100) > 0 for i in range(0, 100000))
assert sqrt(C0) * log(2) / 2 - 0.5 > 0 and 2 * sqrt(C0) / (sqrt(C0) * log(2) / 2 - 0.5) < 24   # h croissante après 24
assert all(l * l / (4 * 2 ** (l / 2)) <= 1 / 50 for l in range(27, 400))
assert 26 ** 2 / (4 * 2 ** 13) > 1 / 50
print(f"  h(24) = {h_lam(24):.4f} > 0")
print("  p_H >= 0.495, s >= 0.249975 (r >= 100) ; alpha < 0.013479 ; K <= 1.007 ;")
print("  (R+2)^2 <= 1.1 R^2 + 44 ; 1.007*44/Q <= 0.29562 ; ln(log2(100)/8) >= -0.18575 ;")
print("  8/(1.1077 ln 2) >= 10.419 ; 3 sqrt(10.419) >= 9.6835 ; (9.6835-0.0038)/ln 2 >= 13.95 ;")
print("  h(lambda) > 0 pour lambda >= 24 ; lambda^2/(4 sqrt l) <= 1/50 pour lambda >= 27")


def eps0(l, C=C0):
    """racine de eps = C ln(1/eps)^2 / sqrt(l) dans ]0,1[ (bissection)."""
    lo, hi = 1e-300, 1.0
    for _ in range(400):
        mid = sqrt(lo * hi)
        if mid - C * log(1 / mid) ** 2 / sqrt(l) > 0:
            hi = mid
        else:
            lo = mid
    return hi


# vérification sur points admissibles aléatoires : la borne inférieure ponctuelle dépasse min(1/50, eps0)
def g(y):
    return y * log2(2 / y)


def borne_inf_point(l, r, Q, R, rho_log=None):
    """minorant ponctuel de E/n : T1/n >= g(q/n) (ou log2 3 si q >= n), T2/n >= 2 r Q log2 r rho,
    T3/n = 2/r. rho minoré par max(lemme G m=1, m=ceil sqrt Q, forme r pair) si non fourni."""
    y = 3 * R / Q
    t1 = log2(3) if y >= 1 else min(g(y), 1.0) if y > 2 / math.e else g(y)
    if rho_log is None:
        cands = [b for b in (borne_G(r, Q, R, 1), borne_G(r, Q, R, math.isqrt(max(Q - 1, 0)) + 1)) if b is not None]
        if r % 2 == 0:
            cands.append(-R * R / (Q - R + 1) - log(2 * sqrt(Q)))
        rho_log = max(cands) if cands else -1e300
    t2 = 2 * r * Q * log2(r) * exp(rho_log) if rho_log > -700 else 0.0
    return t1 + t2 + 2 / r


n_viii = 0
for _ in range(20000):
    l = random.choice([16, 20, 32, 64, 128, 256, 1024, 4096, 2 ** 16, 2 ** 20])
    r = random.randint(2, 3000)
    Qmax = int((l - 2) / (4 * log2(r)))
    if Qmax < 1:
        continue
    Q = random.randint(1, Qmax)
    R = random.randint(1, Q)
    b = borne_inf_point(l, r, Q, R)
    assert b >= min(1 / 50, eps0(l)) - 1e-12, (l, r, Q, R, b)
    n_viii += 1
print(f"  contrôle de cohérence : {n_viii} points admissibles tirés au hasard, minorant ponctuel >= min(1/50, eps0(l))")

# --------------------------------------------------------------------------
# C9. Tableau des bornes de c(r,Q,R)
# --------------------------------------------------------------------------
titre("C9. Encadrement de c(r,Q,R) sur une grille [exact pour les entiers, log flottant]")
print("  x = R^2/Q. bas = D rho (théorème 3, exact) ; G = lemme G, m = ceil sqrt Q ;")
print("  haut = min(fenêtre exacte, |B'|/2, (D - sqrt D)/2) ; colonnes : ln(D/c)/x pour chaque borne.")
print("  r    Q    R      x   ln(D/bas)/x  ln(D/G)/x  ln(D/haut)/x  ln(D/haut)/ln(D/bas)")
for r in (2, 3, 4, 8):
    for Q in (16, 64, 256):
        rQ = math.isqrt(Q)
        Rs = sorted(set([1, max(1, rQ // 2), rQ, 2 * rQ, 3 * rQ, Q // 4]))
        D = r ** (2 * Q)
        N = r ** Q
        for R in Rs:
            x = R * R / Q
            bas = compte_potentiel(r, Q, R)
            nbp = sum(comb(Q, k) * (r - 1) ** k for k in range(R, Q + 1)) * N
            haut = min(fenetre_min(r, Q, R), nbp // 2, (D - N) // 2)
            assert bas <= haut
            lb = log_ratio_int(D, bas)
            lh = log_ratio_int(D, haut)
            bG = borne_G(r, Q, R, math.isqrt(Q - 1) + 1)
            sG = f"{-bG / x:10.3f}" if bG is not None else "         -"
            print(f"  {r:<4d} {Q:<4d} {R:<4d} {x:7.3f}  {lb / x:10.3f}  {sG}  {lh / x:11.3f}  {lh / lb:10.3f}")

# --------------------------------------------------------------------------
# C10. Encadrement numérique de E*(n)/n
# --------------------------------------------------------------------------
titre("C10. Encadrement numérique de E*(n)/n (flottants)")
print("  eps0 : plancher démontré (théorème 14), rigoureux pour n >= 2^16 (au min(1/50, .) près).")
print("  bas_grille : minimum sur une GRILLE du minorant ponctuel (rigoureux point par point,")
print("               pas un minimum certifié : la grille ne couvre pas tous les (r,Q,R)).")
print("  haut : minimum sur la grille du coût de la construction (fenêtre, majorant KL ; C_q <= 3^n) ;")
print("         chaque point est une borne supérieure de E*(n)/n, donc le minimum aussi.")
print("  psi = lambda^2/sqrt(l), l = log2 n, lambda = log2 l.")


def H2(y):
    return 0.0 if y <= 0 or y >= 1 else -y * log2(y) - (1 - y) * log2(1 - y)


def grille_geom(a, b, k):
    if b <= a:
        return [a]
    pts = set()
    for i in range(k + 1):
        pts.add(int(round(a * (b / a) ** (i / k))))
    return sorted(p for p in pts if a <= p <= b)


print("        l     psi      eps0   bas_grille     haut   eps0/psi  bas/psi  haut/psi")
for l in [2 ** 10, 2 ** 12, 2 ** 16, 2 ** 20, 2 ** 24, 2 ** 30, 2 ** 40]:
    lam = log2(l)
    psi = lam * lam / sqrt(l)
    e0 = min(1 / 50, eps0(l))
    bas = 9.0
    haut = 9.0
    rs = sorted(set(list(range(2, 65)) + grille_geom(65, 10 ** 6, 40)))
    for r in rs:
        Qmax_bas = int((l - 2) / (4 * log2(r)))
        Qmax_haut = int((l - log2(12)) / (4 * log2(r)))
        if Qmax_bas < 1:
            continue
        for Q in grille_geom(1, Qmax_bas, 60):
            for R in grille_geom(1, Q, 40):
                b = borne_inf_point(l, r, Q, R)
                bas = min(bas, b)
                if Q <= Qmax_haut:
                    y = 3 * R / Q
                    t1 = min(log2(3), y + H2(y)) if y <= 1 / 3 else log2(3)
                    cD = min(borne_KL(r, Q, R), 0.5)
                    t2 = 6 * r * cD * (2 * Q * log2(r) + log2(3))
                    haut = min(haut, t1 + t2 + 2 / r)
    print(f"  {('2^%d' % round(log2(l))):>7s} {psi:8.4f} {e0:9.5f} {bas:10.5f} {haut:10.5f} "
          f"{e0 / psi:9.3f} {bas / psi:8.3f} {haut / psi:8.3f}")
    assert e0 <= bas + 1e-12

# --------------------------------------------------------------------------
# C11. Étiquettes partielles (question 3)
# --------------------------------------------------------------------------
titre("C11. Étiquettes partielles K x K (théorème 16 à proposition 18, théorème 19) [exact]")


def equilibre(K, r, Q):
    return all(sum(1 for w in K if w[t] == gl) <= F(2 * len(K), r) for t in range(Q) for gl in range(r))


def c_X_bornes(K, R):
    """Renvoie (|X|, |X inter B'|, borne inf grappes, rang de l'échange)."""
    X = [(a, d) for a in K for d in K]
    idx = {u: i for i, u in enumerate(X)}
    Bp = [i for i, (a, d) in enumerate(X) if dist(a, d) >= R]
    rows = []
    sB = set(Bp)
    for i, (a, d) in enumerate(X):
        if i not in sB:
            rows.append({})
        else:
            k = idx[(d, a)]
            rows.append({i: F(1), k: F(-1)})                      # M[u, swap u] = 1, admissible
    return X, Bp, rang(rows)


# (a) code de distance >= R : code ternaire x1+x2+x3 = 0, R = 2
K = [w for w in itertools.product(range(3), repeat=3) if sum(w) % 3 == 0]
assert min(dist(a, b) for a in K for b in K if a != b) >= 2
X, Bp, rg = c_X_bornes(K, 2)
lam = {w: i for i, w in enumerate(K)}
S = [(a, d) for a in K for d in K if lam[a] < lam[d]]
for u in S:
    for w in S:
        if u != w and dist(u[1], w[0]) <= 1:
            assert lam[w[0]] > lam[u[0]]
assert rg == len(S) == 36 == len(K) * (len(K) - 1) // 2
print(f"  code ternaire de distance 2, R = 2 : c_X = {rg} = |K|(|K|-1)/2 (acyclique {len(S)}, échange de rang {rg})")

# (b) grappes : r = 4, Q = 5, R = 3, K = C1 u C2
Q, R, r = 5, 3, 4
C1 = [w for w in itertools.product((0, 1), repeat=Q) if sum(w) <= 1]
C2 = [tuple(1 - c for c in w) for w in C1]
K = C1 + C2
assert equilibre(K, r, Q)
assert max(dist(a, b) for a in C1 for b in C1) <= R - 1 and max(dist(a, b) for a in C2 for b in C2) <= R - 1
assert min(dist(a, b) for a in C1 for b in C2) >= R
X, Bp, rg = c_X_bornes(K, R)
cl = {w: (0 if w in C1 else 1) for w in K}
S = [(a, d) for a in K for d in K if cl[a] < cl[d]]
for u in S:
    for w in S:
        if u != w and dist(u[1], w[0]) <= R - 1:
            assert cl[w[0]] > cl[u[0]]
form = (len(K) ** 2 - len(C1) ** 2 - len(C2) ** 2) // 2
assert rg == len(S) == form == 36
print(f"  grappes r=4, Q=5, R=3 : K équilibré, |X| = {len(X)}, c_X = {rg} = |K|^2 (1 - somme w_i^2)/2")

# (c) contre-exemples : X inter B' vide, donc c_X = 0
for Q, R in [(3, 3), (4, 3), (5, 5), (6, 5)]:
    rad = (R - 1) // 2
    K = [w for w in itertools.product((0, 1), repeat=Q) if sum(w) <= rad]
    assert equilibre(K, 2, Q)
    assert all(dist(a, b) <= R - 1 for a in K for b in K)
    assert compte_potentiel(2, Q, R) >= 1
print("  r = 2, boule de rayon floor((R-1)/2), (Q,R) = (3,3),(4,3),(5,5),(6,5) : équilibrée, c_X = 0 < c(2,Q,R)")
for Q in (3, 6, 9):
    K = [tuple(1 + b for b in w) for w in itertools.product((0, 1), repeat=Q) if sum(w) == Q // 3]
    assert equilibre(K, 3, Q)
    assert max(dist(a, b) for a in K for b in K) == 2 * Q // 3
    assert compte_potentiel(3, Q, 2 * Q // 3 + 1) >= 1
print("  r = 3, tranche {1,2}^Q avec Q/3 lettres 2, Q = 3, 6, 9 : équilibrée, diamètre 2Q/3, c_X = 0 pour R > 2Q/3")
K = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
assert equilibre(K, 4, 3) and max(dist(a, b) for a in K for b in K) == 2
print("  r = 4, code pair {000,110,101,011}, R = 3 : équilibré, diamètre 2, c_X = 0")
K = [w for w in itertools.product((0, 1), repeat=4) if sum(w) == 2]
assert equilibre(K, 4, 4)
X, Bp, rg = c_X_bornes(K, 3)
assert len(Bp) == 6
for i in Bp:
    for j in Bp:
        if i != j:
            assert dist(X[i][1], X[j][0]) <= 2                    # graphe complet : une clique
rows = []
sB = set(Bp)
for i in range(len(X)):
    rows.append({j: F(1) for j in Bp} if i in sB else {})
assert rang(rows) == 1
assert F(1, 36) < F(compte_potentiel(4, 4, 3), 4 ** 8) == F(9, 256)
print("  r = 4, tranche de poids 2 de {0,1}^4, R = 3 : c_X = 1, c_X/|X| = 1/36 < 9/256 <= c(4,4,3)/D")

# (d) produit : K = {0,1}^3 dans [3]^3, R = 2 : même graphe que (2,3,2)
K = list(itertools.product((0, 1), repeat=3))
labK = [(a, d) for a in K for d in K]
BpK, succK = graphe(labK, 2)
mK, _, exK = mais_exact(succK)
assert mK == 8 and exK
print("  produit K = {0,1}^3 dans [3]^3, R = 2 : plus grand acyclique 8 = c(2,3,2)")


# (e) borne partielle sous équilibre (théorème 19) : existence de xi avec le compte voulu
def compte_xi(K, Q, R, xi):
    hist = {}
    for w in K:
        v = sum(1 for t in range(Q) if w[t] in xi[t])
        hist[v] = hist.get(v, 0) + 1
    vals = sorted(hist)
    return sum(hist[va] * hist[vd] for va in vals for vd in vals if vd - va >= R)


for r, Q, R, nom, K in [
    (3, 12, 1, "multitranche 4/4/4", [w for w in itertools.product(range(3), repeat=12)
                                      if w.count(0) == 4 and w.count(1) == 4]),
    (3, 100, 2, "aléatoire équilibré, 400 mots", None),
    (5, 64, 2, "aléatoire équilibré, 400 mots", None),
]:
    if K is None:
        while True:
            K = list({tuple(random.randrange(r) for _ in range(Q)) for _ in range(400)})
            if equilibre(K, r, Q):
                break
    assert equilibre(K, r, Q)
    assert R <= 0.5 * sqrt(Q * (1 - 2 / r))
    cible = F(r - 2, r) * len(K) ** 2 / (16 * Q)
    meilleur = 0
    for _ in range(30):
        xi = [set(gl for gl in range(r) if random.random() < 0.5) for _ in range(Q)]
        meilleur = max(meilleur, compte_xi(K, Q, R, xi))
    assert meilleur >= cible
    print(f"  théorème 19, r={r}, Q={Q}, R={R}, {nom} (|K| = {len(K)}) : meilleur compte {meilleur} >= "
          f"(1-2/r)|K|^2/(16Q) = {float(cible):.1f}")

# --------------------------------------------------------------------------
titre("Fin")
print(f"  tous les contrôles passent ; durée {time.time() - T0:.1f} s ; Python {sys.version.split()[0]}")
