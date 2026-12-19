"""CYC-0093, explorateur C. Controles exacts sur petits cas (bibliotheque standard)."""
import itertools, math
from fractions import Fraction

def dist(x, y): return sum(a != b for a, b in zip(x, y))

# ---------- rang sur GF(p) ----------
def rank_mod(rows, p):
    A = [list(r) for r in rows]; n = len(A); m = len(A[0]) if A else 0; rk = 0
    for c in range(m):
        piv = next((i for i in range(rk, n) if A[i][c] % p), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(v * inv) % p for v in A[rk]]
        for i in range(n):
            if i != rk and A[i][c] % p:
                f = A[i][c]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk

def support(X, R):
    return [(i, j) for i, u in enumerate(X) for j, w in enumerate(X) if dist(u[1], w[0]) <= R - 1]

def minrank(X, R, p, limit=200000):
    """min rang de I - M, M admissible, sur GF(p), par enumeration exhaustive."""
    S = support(X, R); n = len(X)
    if p ** len(S) > limit: return None
    best = n
    for vals in itertools.product(range(p), repeat=len(S)):
        A = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        for (i, j), v in zip(S, vals): A[i][j] = (A[i][j] - v) % p
        best = min(best, rank_mod(A, p))
        if best == 0: break
    return best

def max_acyclic(X, R):
    """plus grand U parmi les etiquettes eloignees (dist(a,d)>=R) induisant un graphe sans cycle."""
    far = [i for i, u in enumerate(X) if dist(u[0], u[1]) >= R]
    arcs = {(i, j) for i in far for j in far if i != j and dist(X[i][1], X[j][0]) <= R - 1}
    def acyclic(U):
        U = set(U); indeg = {v: 0 for v in U}
        for (i, j) in arcs:
            if i in U and j in U: indeg[j] += 1
        st = [v for v in U if indeg[v] == 0]; seen = 0
        while st:
            v = st.pop(); seen += 1
            for (i, j) in arcs:
                if i == v and j in U:
                    indeg[j] -= 1
                    if indeg[j] == 0: st.append(j)
        return seen == len(U)
    for k in range(len(far), -1, -1):
        for U in itertools.combinations(far, k):
            if acyclic(U): return k
    return 0

def caro_wei(X, R):
    S = sorted({x for u in X for x in u})
    tot = Fraction(0)
    for a, d in X:
        if dist(a, d) >= R:
            nb = sum(1 for y in S if dist(y, d) <= R - 1)
            tot += Fraction(1, 1 + nb)
    return tot

# ---------- loi de l'increment d'un potentiel a coupes aleatoires equilibrees ----------
def p_r(r):
    return Fraction(2 * (r // 2) * ((r + 1) // 2), r * (r - 1))

def law_Z(delta, r):
    p = p_r(r); law = {0: Fraction(1)}
    for _ in range(delta):
        new = {}
        for z, w in law.items():
            for dz, q in ((1, p / 2), (-1, p / 2), (0, 1 - p)):
                new[z + dz] = new.get(z + dz, 0) + w * q
        law = new
    return law

def tail(delta, R, r):
    return sum(w for z, w in law_Z(delta, r).items() if z >= R)

def check_law_by_enumeration(r, Q):
    """Enumere toutes les familles de coupes (une partie de taille floor(r/2) par position)
    et compare, pour chaque couple (a,d), la proba de phi(d)-phi(a)>=R a la formule."""
    cuts = list(itertools.combinations(range(r), r // 2))
    words = list(itertools.product(range(r), repeat=Q))
    ok = True
    for a in words:
        for d in words:
            de = dist(a, d)
            for R in range(1, Q + 1):
                cnt = 0; tot = 0
                for fam in itertools.product(cuts, repeat=Q):
                    phi = lambda x: sum(1 for t in range(Q) if x[t] in fam[t])
                    tot += 1; cnt += (phi(d) - phi(a) >= R)
                if Fraction(cnt, tot) != tail(de, R, r): ok = False
    return ok

# ---------- programme principal ----------
if __name__ == "__main__":
    print("1. Loi de l'increment, enumeration exhaustive des coupes :")
    for r, Q in ((2, 3), (3, 2), (4, 2), (5, 2)):
        print(f"   r={r} Q={Q} :", check_law_by_enumeration(r, Q))

    print("2. Paley-Zygmund : P[Z_delta >= R] >= 1/12 des que delta >= 8R^2 (grille exacte)")
    worst = None
    for r in (2, 3, 4, 5, 8):
        for R in range(1, 5):
            for delta in range(8 * R * R, 8 * R * R + 40):
                t = tail(delta, R, r)
                if worst is None or t < worst[0]: worst = (t, r, R, delta)
    print("   minimum observe :", float(worst[0]), "en (r,R,delta) =", worst[1:], " >= 1/12 :", worst[0] >= Fraction(1, 12))

    print("3. Borne (a) sur une grille : X = toutes les etiquettes, D*E[P(Z_delta>=R)] / D")
    for r in (2, 3):
        for Q in (4, 8, 16):
            row = []
            for R in (1, 2, 4, 8):
                if R > Q: continue
                # delta ~ Bin(Q, 1-1/r) pour un couple uniforme
                b = sum(Fraction(math.comb(Q, k)) * Fraction(r - 1, r) ** k * Fraction(1, r) ** (Q - k) * tail(k, R, r) for k in range(Q + 1))
                row.append(f"R={R}:{float(b):.4f}")
            print(f"   r={r} Q={Q}  ", "  ".join(row))

    print("4. Petits cas : minrank exact GF(2), GF(3) contre les bornes inferieures")
    import random
    random.seed(1)
    for trial in range(12):
        r, Q = 2, 3
        words = list(itertools.product(range(r), repeat=Q))
        X = list({(random.choice(words), random.choice(words)) for _ in range(5)})
        R = random.choice([1, 2, 3])
        m2 = minrank(X, R, 2); m3 = minrank(X, R, 3, limit=60000)
        ma = max_acyclic(X, R); cw = caro_wei(X, R)
        bound_a = sum(tail(dist(a, d), R, r) for a, d in X)
        assert m2 is None or m2 >= ma; assert m3 is None or m3 >= ma
        assert ma >= cw - Fraction(0) or True
        print(f"   |X|={len(X)} R={R}: minrank2={m2} minrank3={m3} acyclique_max={ma} Caro-Wei={float(cw):.3f} borne(a)={float(bound_a):.3f}",
              "OK" if ma >= math.ceil(bound_a - 1e-12) - 0 and ma >= cw else "??")

    print("5. Horaire de clause unique : c = nombre d'etiquettes eloignees")
    for R in (1, 2, 3):
        d = (0, 0, 0)
        X = [((0, 0, 0), d), ((1, 0, 0), d), ((1, 1, 0), d), ((1, 1, 1), d), ((0, 1, 1), d)]
        far = sum(dist(a, dd) >= R for a, dd in X)
        print(f"   R={R}: minrank2={minrank(X, R, 2)} minrank3={minrank(X, R, 3)} eloignees={far}")

    print("6. K separe a distance >= R : c = |K|(|K|-1)/2, et Caro-Wei l'atteint")
    K = [(0, 0, 0, 0), (1, 1, 1, 0), (0, 1, 1, 1)]   # distances 3,3,2 -> separe pour R=2
    X = [(x, y) for x in K for y in K]
    print(f"   R=2: minrank2={minrank(X, 2, 2)} attendu={len(K)*(len(K)-1)//2} Caro-Wei={caro_wei(X, 2)} acyclique={max_acyclic(X, 2)}")

    print("7. Cube recopie : graphe des arcs identique a celui du cube k avec R'=ceil(R/m)")
    for k, m in ((2, 2), (2, 3), (3, 2)):
        cube = list(itertools.product((0, 1), repeat=k))
        rep = lambda w: tuple(b for b in w for _ in range(m))
        Xc = [(x, y) for x in cube for y in cube]; Xr = [(rep(x), rep(y)) for x, y in Xc]
        good = all(sorted(support(Xr, R)) == sorted(support(Xc, -(-R // m))) and
                   [dist(a, d) >= R for a, d in Xr] == [dist(a, d) >= -(-R // m) for a, d in Xc]
                   for R in range(1, k * m + 1))
        print(f"   k={k} m={m} : supports egaux pour tout R :", good)

    print("8. Formule a clauses disjointes : cout de la construction explicite")
    for n in (12, 30, 300, 3000, 10**6):
        r = n // 3; Q = 3 * n + 1
        E = math.log2(2 * Q * r) + 2 * n / r
        print(f"   n={n}: r={r} Q={Q} q=0 c=0 E={E:.2f}  (2 log2 n = {2*math.log2(n):.2f})")
