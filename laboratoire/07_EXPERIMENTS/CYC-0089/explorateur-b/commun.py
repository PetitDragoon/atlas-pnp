"""CYC-0089, explorateur B : objets communs (bibliotheque standard seulement).

Etiquette u = (a, d), a et d mots de [r]^Q (codes ici par des tuples de 0..r-1).
E(u, w) = { t : a_w(t) != d_u(t) }.  M admissible : M[u,w] != 0 => |E(u,w)| <= R-1.
Le probleme du rang minimal de I - M est le "minrank" (Haemers) du graphe oriente
G : u -> w (u != w) ssi dist(d_u, a_w) <= R-1, la diagonale etant libre ssi
dist(a_u, d_u) <= R-1.
"""
from fractions import Fraction
from itertools import product
from math import comb


def mots(r, Q):
    return list(product(range(r), repeat=Q))


def dist(x, y):
    return sum(1 for s, t in zip(x, y) if s != t)


def etiquettes(r, Q):
    W = mots(r, Q)
    return [(a, d) for a in W for d in W]


def graphe(lab, R):
    """Renvoie (Bp, succ) : Bp = indices des etiquettes a diagonale imposee
    (dist(a,d) >= R), succ[i] = masque des j de Bp avec arc i -> j."""
    Bp = [i for i, (a, d) in enumerate(lab) if dist(a, d) >= R]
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


def rang_fractions(rows):
    """Rang exact sur Q d'une liste de lignes (listes de Fraction ou int)."""
    A = [list(map(Fraction, r)) for r in rows]
    if not A:
        return 0
    n, m = len(A), len(A[0])
    rk = 0
    col = 0
    for col in range(m):
        piv = None
        for i in range(rk, n):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        p = A[rk][col]
        for i in range(rk + 1, n):
            if A[i][col] != 0:
                f = A[i][col] / p
                Ai, Ar = A[i], A[rk]
                for k in range(col, m):
                    if Ar[k] != 0:
                        Ai[k] -= f * Ar[k]
        rk += 1
        if rk == n:
            break
    return rk


def rang_mod(rows, p):
    A = [[x % p for x in r] for r in rows]
    n, m = len(A), len(A[0])
    rk = 0
    for col in range(m):
        piv = None
        for i in range(rk, n):
            if A[i][col]:
                piv = i
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], p - 2, p)
        for i in range(n):
            if i != rk and A[i][col]:
                f = A[i][col] * inv % p
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk


# ---------- ensembles acycliques (borne L2') et independants (borne L2) ----------

def _acyclique_avec(S, v, succ):
    """S masque acyclique ; S + v reste-t-il acyclique ?  (cycle passant par v)"""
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
            k = b.bit_length() - 1
            nouv |= succ[k]
            f ^= b
        front = nouv & (S | cible) & ~vus
    return True


def mais_exact(succ, limite_noeuds=5_000_000):
    """Plus grand sous-ensemble induit acyclique (branch and bound).
    Renvoie (taille, ensemble, exact?)."""
    n = len(succ)
    pred = [0] * n
    for i in range(n):
        m = succ[i]
        while m:
            b = m & -m
            pred[b.bit_length() - 1] |= 1 << i
            m ^= b
    deux = [succ[i] & pred[i] for i in range(n)]  # 2-cycles
    best = [0, 0]
    noeuds = [0]

    def borne(cands):
        # cands - couplage glouton des 2-cycles parmi cands
        c = cands
        k = 0
        tot = bin(cands).count("1")
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            m = deux[i] & c
            if m:
                bb = m & -m
                c ^= bb
                k += 1
        return tot - k

    def rec(S, taille, cands):
        noeuds[0] += 1
        if noeuds[0] > limite_noeuds:
            return
        if taille > best[0]:
            best[0], best[1] = taille, S
        if cands == 0:
            return
        if taille + borne(cands) <= best[0]:
            return
        # choisir le sommet de plus fort degre parmi cands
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
        # branche 1 : prendre v
        S2 = S | (1 << v)
        c2 = cands & ~(1 << v)
        nc = 0
        c = c2
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            if _acyclique_avec(S2, i, succ):
                nc |= b
        rec(S2, taille + 1, nc)
        # branche 2 : exclure v
        rec(S, taille, cands & ~(1 << v))

    rec(0, 0, (1 << n) - 1)
    return best[0], best[1], noeuds[0] <= limite_noeuds


def independant_exact(succ, limite_noeuds=5_000_000):
    """Plus grand U sans arc dans aucun sens (hypothese de L2)."""
    n = len(succ)
    adj = [0] * n
    for i in range(n):
        adj[i] |= succ[i]
        m = succ[i]
        while m:
            b = m & -m
            adj[b.bit_length() - 1] |= 1 << i
            m ^= b
    best = [0]
    noeuds = [0]

    def rec(taille, cands):
        noeuds[0] += 1
        if noeuds[0] > limite_noeuds:
            return
        if taille > best[0]:
            best[0] = taille
        if taille + bin(cands).count("1") <= best[0]:
            return
        if cands == 0:
            return
        b = cands & -cands
        v = b.bit_length() - 1
        rec(taille + 1, cands & ~adj[v] & ~b)
        rec(taille, cands & ~b)

    rec(0, (1 << n) - 1)
    return best[0], noeuds[0] <= limite_noeuds


def est_acyclique(S, succ):
    n = len(succ)
    reste = S
    while reste:
        # chercher un puits dans reste
        c = reste
        trouve = False
        while c:
            b = c & -c
            i = b.bit_length() - 1
            c ^= b
            if succ[i] & reste == 0:
                reste ^= b
                trouve = True
                break
        if not trouve:
            return False
    return True


# ---------- lois ----------

def loi_binom(Q, p):
    return [comb(Q, j) * p ** j * (1 - p) ** (Q - j) for j in range(Q + 1)]


def poids_espaces(r, Q):
    """multiplicite de la valeur propre j de W0 : C(Q,j) (r(r-1)/2)^j (r(r+1)/2)^(Q-j)"""
    return [comb(Q, j) * (r * (r - 1) // 2) ** j * (r * (r + 1) // 2) ** (Q - j)
            for j in range(Q + 1)]


def pr_potentiel(r, Q, R):
    """Pr[Z' - Z >= R], Z, Z' iid Bin(Q, k/r), k = floor(r/2), en Fraction exacte.
    c(r,Q,R) >= D * cette probabilite (theoreme de l'explorateur B)."""
    k = r // 2
    p = Fraction(k, r)
    b = [comb(Q, j) * p ** j * (1 - p) ** (Q - j) for j in range(Q + 1)]
    return sum(b[i] * b[j] for i in range(Q + 1) for j in range(Q + 1) if j - i >= R)


def agrement_possible(J, R):
    """Existe-t-il f de degre <= R-1 avec f(j) = (-1)^j pour j dans J ?"""
    J = sorted(J)
    if len(J) <= R:
        return True
    base = J[:R]

    def lag(x):
        s = Fraction(0)
        for i, xi in enumerate(base):
            t = Fraction((-1) ** xi)
            for k, xk in enumerate(base):
                if k != i:
                    t *= Fraction(x - xk, xi - xk)
            s += t
        return s

    return all(lag(x) == (-1) ** x for x in J[R:])


def meilleur_J_symetrique(r, Q, R, enumerer=True):
    """max sur les ensembles d'accord J du poids sum_{j in J} mult(j).
    Renvoie (rang = D - poids, J)."""
    w = poids_espaces(r, Q)
    D = r ** (2 * Q)
    best = (D, None)
    cands = []
    # pair / impair
    cands.append([j for j in range(Q + 1) if j % 2 == 0])
    cands.append([j for j in range(Q + 1) if j % 2 == 1])
    # fenetres
    for s in range(Q + 1):
        cands.append(list(range(s, min(Q, s + R - 1) + 1)))
    if enumerer and Q <= 14:
        for m in range(1, 1 << (Q + 1)):
            J = [j for j in range(Q + 1) if m >> j & 1]
            cands.append(J)
    for J in cands:
        if agrement_possible(J, R):
            rg = D - sum(w[j] for j in J)
            if rg < best[0]:
                best = (rg, J)
    return best
