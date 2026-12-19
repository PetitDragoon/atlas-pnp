"""Contradicteur CYC-0089 : petits cas, valeurs exactes, matrices admissibles.
Bibliotheque standard seulement. Rangs exacts sur Q (Fraction) et sur F_p."""
import itertools, random, sys
from fractions import Fraction
from math import comb

def mots(r, Q):
    return list(itertools.product(range(r), repeat=Q))

def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)

def etiquettes(r, Q):
    W = mots(r, Q)
    return [(a, d) for a in W for d in W]

def rang_Q(M):
    A = [[Fraction(x) for x in ligne] for ligne in M]
    n = len(A); m = len(A[0]) if n else 0
    rg = 0
    for c in range(m):
        piv = None
        for i in range(rg, n):
            if A[i][c] != 0:
                piv = i; break
        if piv is None: continue
        A[rg], A[piv] = A[piv], A[rg]
        pv = A[rg][c]
        for i in range(n):
            if i != rg and A[i][c] != 0:
                f = A[i][c] / pv
                Ai = A[i]; Ar = A[rg]
                for k in range(c, m):
                    if Ar[k] != 0:
                        Ai[k] -= f * Ar[k]
        rg += 1
    return rg

def rang_p(M, p):
    A = [[x % p for x in ligne] for ligne in M]
    n = len(A); m = len(A[0]) if n else 0
    rg = 0
    for c in range(m):
        piv = None
        for i in range(rg, n):
            if A[i][c]:
                piv = i; break
        if piv is None: continue
        A[rg], A[piv] = A[piv], A[rg]
        inv = pow(A[rg][c], p - 2, p)
        Ar = A[rg]
        for k in range(m): Ar[k] = Ar[k] * inv % p
        for i in range(n):
            if i != rg and A[i][c]:
                f = A[i][c]; Ai = A[i]
                for k in range(c, m):
                    if Ar[k]: Ai[k] = (Ai[k] - f * Ar[k]) % p
        rg += 1
    return rg

def rho(r, Q, R):
    """P[X - X' >= R], X, X' iid Bin(Q, pH), exact Fraction."""
    pH = Fraction(r // 2, r)
    b = [comb(Q, k) * pH**k * (1 - pH)**(Q - k) for k in range(Q + 1)]
    return sum(b[i] * b[j] for i in range(Q + 1) for j in range(Q + 1) if i - j >= R)

def mult(r, Q, j):
    return comb(Q, j) * (r*(r-1)//2)**j * (r*(r+1)//2)**(Q-j)

def acyclique(B, ens, R):
    """ens : liste ordonnee ; verifie B' et l'absence d'arc u_i -> u_j pour i < j."""
    for (a, d) in ens:
        if dist(a, d) < R: return False
    for i in range(len(ens)):
        for j in range(i+1, len(ens)):
            if dist(ens[i][1], ens[j][0]) <= R - 1: return False
    return True

def admissible(B, M, R):
    for i, u in enumerate(B):
        for j, w in enumerate(B):
            if M[i][j] != 0 and dist(u[1], w[0]) > R - 1: return False
    return True

def I_moins(M):
    n = len(M)
    return [[(1 if i == j else 0) - M[i][j] for j in range(n)] for i in range(n)]

def matrice_cliques(B, R, groupe):
    """groupe : fonction u -> cle de clique (u dans B') ; hors B' : M[u,u] = 1."""
    idx = {u: i for i, u in enumerate(B)}
    n = len(B); M = [[0]*n for _ in range(n)]
    cles = {}
    for u in B:
        if dist(u[0], u[1]) >= R:
            cles.setdefault(groupe(u), []).append(u)
        else:
            M[idx[u]][idx[u]] = 1
    for cl in cles.values():
        for u in cl:
            for w in cl:
                if u != w: M[idx[u]][idx[w]] = -1
    return M, len(cles)

def V0fW0(r, Q, coeffs):
    """M = V0 f(W0) construite explicitement par produit de matrices (Fraction)."""
    B = etiquettes(r, Q); idx = {u: i for i, u in enumerate(B)}; n = len(B)
    def Pi(s):
        P = [[0]*n for _ in range(n)]
        for u in B:
            a, d = list(u[0]), list(u[1])
            a[s], d[s] = d[s], a[s]
            P[idx[u]][idx[(tuple(a), tuple(d))]] = 1
        return P
    def mul(X, Y):
        Yt = list(zip(*Y))
        return [[sum(x*y for x, y in zip(row, col) if x and y) for col in Yt] for row in X]
    Pis = [Pi(s) for s in range(Q)]
    W = [[Fraction(0)]*n for _ in range(n)]
    for P in Pis:
        for i in range(n):
            for j in range(n):
                W[i][j] += Fraction((1 if i == j else 0) - P[i][j], 2)
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for P in Pis: V = mul(V, P)
    F = [[Fraction(0)]*n for _ in range(n)]
    Wk = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in coeffs:
        for i in range(n):
            for j in range(n):
                F[i][j] += c * Wk[i][j]
        Wk = mul(Wk, W)
    return B, mul(V, F)

def meilleur_famille(r, Q, R):
    """min sur f de degre <= R-1 du rang de I - V0 f(W0) via la formule spectrale :
    D - max sum_{j in A} mult(j), A interpolable par un polynome de degre <= R-1."""
    D = r**(2*Q)
    best = 0
    for k in range(1, Q+2):
        for A in itertools.combinations(range(Q+1), k):
            if k > R:
                # differences divisees d'ordre R sur A doivent s'annuler
                xs = list(A); ys = [Fraction((-1)**j) for j in A]
                # interpolation sur les R premiers points puis test
                def lag(x):
                    s = Fraction(0)
                    for i in range(R):
                        t = ys[i]
                        for m in range(R):
                            if m != i: t *= Fraction(x - xs[m], xs[i] - xs[m])
                        s += t
                    return s
                if any(lag(xs[i]) != ys[i] for i in range(R, k)): continue
            best = max(best, sum(mult(r, Q, j) for j in A))
    return D - best

def main():
    random.seed(20261207)
    out = []
    P = lambda *a: (print(*a), out.append(" ".join(str(x) for x in a)))
    # --- 1. R = 1 : valeur exacte N(N-1)/2
    for (r, Q) in [(2,1),(2,2),(3,1),(2,3),(4,1),(3,2)]:
        B = etiquettes(r, Q); N = r**Q
        W = mots(r, Q); mu = {x: i for i, x in enumerate(W)}
        S = sorted([(a, d) for (a, d) in B if mu[a] < mu[d]], key=lambda u: -mu[u[0]])
        # ordre : puits d'abord => a decroissant ? on verifie directement par tri topologique
        ok_ac = acyclique(B, sorted(S, key=lambda u: -mu[u[0]]), 1) or acyclique(B, sorted(S, key=lambda u: mu[u[0]]), 1)
        idx = {u: i for i, u in enumerate(B)}
        M = [[0]*len(B) for _ in B]
        for u in B: M[idx[u]][idx[(u[1], u[0])]] = 1
        rk = rang_Q(I_moins(M))
        P("R=1", (r, Q), "acyclique", len(S), ok_ac, "rang(I-V0)", rk, "N(N-1)/2", N*(N-1)//2, "admissible", admissible(B, M, 1))
    # --- 2. r = 2, R = Q : c = 1 (cliques par paires non ordonnees)
    for Q in [1,2,3,4]:
        B = etiquettes(2, Q)
        M, k = matrice_cliques(B, Q, lambda u: tuple(frozenset((u[0][t], u[1][t])) for t in range(Q)))
        P("r=2,R=Q", Q, "cliques", k, "admissible", admissible(B, M, Q), "rang", rang_Q(I_moins(M)), "D*rho", rho(2,Q,Q)*4**Q)
    for (r, Q) in [(3,1),(3,2),(4,2)]:
        B = etiquettes(r, Q)
        M, k = matrice_cliques(B, Q, lambda u: tuple(frozenset((u[0][t], u[1][t])) for t in range(Q)))
        P("R=Q", (r, Q), "cliques", k, "(r(r-1)/2)^Q", (r*(r-1)//2)**Q, "admissible", admissible(B, M, Q), "rang", rang_Q(I_moins(M)), "borne inf", ((r//2)*((r+1)//2))**Q)
    # --- 3. (2,3,2), (2,4,3) : codes ; ensembles acycliques annonces
    def groupe_code(Q, R, codes):
        def g(u):
            a, d = u; v = tuple(x ^ y for x, y in zip(a, d)); T = [t for t in range(Q) if v[t]]
            m = len(T); hors = tuple(a[t] for t in range(Q) if not v[t])
            aT = tuple(a[t] for t in T)
            cls = codes[m](aT)
            return (v, hors, cls)
        return g
    # classe modulo F_2^m : triviale (k=m) ; modulo code pair (k=m-1) : parite
    cl_triv = lambda aT: 0  # quotient par F_2^m : une seule classe
    cl_pair = lambda aT: sum(aT) % 2
    for (Q, R, codes) in [(3, 2, {2: cl_triv, 3: cl_pair}), (4, 3, {3: cl_triv, 4: cl_pair})]:
        B = etiquettes(2, Q)
        M, k = matrice_cliques(B, R, groupe_code(Q, R, codes))
        P("code r=2", (Q, R), "groupes", k, "admissible", admissible(B, M, R), "rang Q", rang_Q(I_moins(M)) if Q == 3 else rang_p(I_moins(M), 1000003), "D*rho", rho(2, Q, R)*4**Q)
    lit = lambda s: tuple(int(c) for c in s)
    E232 = [(lit(x.split("|")[0]), lit(x.split("|")[1])) for x in "000|110 001|110 011|110 101|110 000|101 011|101 000|011 000|111".split()]
    E243 = [(lit(x.split("|")[0]), lit(x.split("|")[1])) for x in "0000|1110 0001|1110 0011|1110 0101|1110 1001|1110 0000|1101 0011|1101 0000|0111 0000|1011 0000|1111".split()]
    E322 = [(lit(x.split("|")[0]), lit(x.split("|")[1])) for x in "00|11 00|12 00|21 00|22 01|12 01|22 10|22 11|22".split()]
    P("acyclique (2,3,2) ordre annonce", acyclique(None, E232, 2), "taille", len(set(E232)))
    P("acyclique (2,4,3) ordre annonce", acyclique(None, E243, 3), "taille", len(set(E243)))
    # (3,2,2) : l'ordre n'est pas donne -> chercher un ordre topologique
    def acyc_sans_ordre(ens, R):
        if any(dist(a, d) < R for a, d in ens): return False
        reste = list(ens)
        while reste:
            puits = [u for u in reste if not any(w != u and dist(u[1], w[0]) <= R-1 for w in reste)]
            if not puits: return False
            reste.remove(puits[0])
        return True
    P("acyclique (3,2,2) (tri topologique)", acyc_sans_ordre(E322, 2), "taille", len(set(E322)))
    B = etiquettes(3, 2)
    M, k = matrice_cliques(B, 2, lambda u: tuple(frozenset((u[0][t], u[1][t])) for t in range(2)))
    P("(3,2,2) cliques", k, "rang", rang_Q(I_moins(M)), "D*rho", rho(3,2,2)*81)
    # --- 4. famille V0 f(W0) : formule spectrale et construction explicite
    for (r, Q, R) in [(2,3,2),(2,4,3),(3,2,2),(2,4,2),(2,3,1),(2,2,2)]:
        P("meilleur famille", (r, Q, R), meilleur_famille(r, Q, R))
    for (r, Q) in [(2,2),(2,3),(3,1),(3,2)]:
        for R in range(1, Q+1):
            for essai in range(3):
                coeffs = [Fraction(random.randint(-3, 3), random.randint(1, 3)) for _ in range(R)]
                B, M = V0fW0(r, Q, coeffs)
                rk = rang_Q(I_moins(M))
                f = lambda j: sum(c * j**i for i, c in enumerate(coeffs))
                pred = sum(mult(r, Q, j) for j in range(Q+1) if f(j) != (-1)**j)
                ok = admissible(B, M, R)
                if rk != pred or not ok or rk < rho(r,Q,R)*r**(2*Q):
                    P("ECHEC famille", (r,Q,R), coeffs, rk, pred, ok)
            # interpolant exact sur une fenetre centree
        P("famille V0f(W0) aleatoire verifiee", (r, Q))
    # --- 5. matrices admissibles aleatoires (Q et F_p) : rang >= D*rho et >= acyclique connu
    cas = [(2,2,1),(2,2,2),(2,3,1),(2,3,2),(2,3,3),(3,1,1),(3,2,1),(3,2,2),(4,1,1)]
    minimum = {}
    for (r, Q, R) in cas:
        B = etiquettes(r, Q); n = len(B)
        supp = [[dist(u[1], w[0]) <= R-1 for w in B] for u in B]
        bas = rho(r, Q, R) * n
        for essai in range(40):
            dens = random.choice([0.05, 0.2, 0.5, 1.0])
            M = [[(random.randint(-2, 2) if (supp[i][j] and random.random() < dens) else 0) for j in range(n)] for i in range(n)]
            # forcer souvent M[u,u] = 1 quand c'est permis (diagonale libre)
            for i in range(n):
                if supp[i][i] and random.random() < 0.8: M[i][i] = 1
            for p in [2, 3, 5, None]:
                rk = rang_Q(I_moins(M)) if p is None else rang_p(I_moins(M), p)
                minimum[(r,Q,R,p)] = min(minimum.get((r,Q,R,p), 10**9), rk)
                if rk < bas: P("CONTRE-EXEMPLE", (r,Q,R), p, rk, bas)
        P("aleatoire", (r,Q,R), "D*rho", bas, "min rangs Q,F2,F3,F5", [minimum[(r,Q,R,p)] for p in [None,2,3,5]])
    with open(__file__.replace(".py", "_sortie.txt"), "w") as fh:
        fh.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
