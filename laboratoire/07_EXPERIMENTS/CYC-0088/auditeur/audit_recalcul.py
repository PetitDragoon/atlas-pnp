"""CYC-0088 · auditeur · recalcul indépendant (bibliothèque standard seule, n'importe rien du cycle).

Contrôle : lemme A (A1-A5, seuil), lemme B (B0-B4, B1 par Möbius, formule (3)), corollaire (case juste
<=> défaut nul), témoins (une porte sur m_(0..0), T1, C0, T2 = C + (Z^2 - Z)Z...Z, contre-témoin T3) pour
n = 2, 3 sur Z et F_2 (et F_3), lemme R (réciproque), (R-b) et per(M_x) pour Q4, identité de Frobenius
g^(q-1) = prod_k (sum w^(p^k))^(p-1) dans GF(2^4), GF(3^2), GF(5^2), et morphisme de la représentation
régulière.
Variables : Z_(i,b) a l'indice 2i + b (i = 0..n-1, b = 0, 1).
"""
import itertools, random, sys, time

T0 = time.time()
NB = 0


def ok(cond, msg):
    global NB
    if not cond:
        print("ÉCHEC :", msg)
        sys.exit(1)
    NB += 1


# ---------- polynômes : dict exposant(tuple) -> coefficient ; mod = None (Z) ou p ----------
def norm(P, mod):
    Q = {}
    for e, c in P.items():
        c = c % mod if mod else c
        if c:
            Q[e] = c
    return Q


def add(P, Q, mod, s=1):
    R = dict(P)
    for e, c in Q.items():
        R[e] = R.get(e, 0) + s * c
    return norm(R, mod)


def mul(P, Q, mod):
    R = {}
    for e, a in P.items():
        for f, b in Q.items():
            g = tuple(x + y for x, y in zip(e, f))
            R[g] = R.get(g, 0) + a * b
    return norm(R, mod)


def var(N, k):
    return {tuple(1 if j == k else 0 for j in range(N)): 1}


def const(N, c):
    return {tuple([0] * N): c}


def ev(P, a, mod):
    s = 0
    for e, c in P.items():
        t = c
        for x, k in zip(a, e):
            if k:
                t *= x ** k
        s += t
    return s % mod if mod else s


def deg(P):
    return max((sum(e) for e in P), default=-1)


def hom(P, d):
    return {e: c for e, c in P.items() if sum(e) == d}


def gen(N, k, mod):  # Z_k^2 - Z_k
    return add(mul(var(N, k), var(N, k), mod), var(N, k), mod, -1)


def ml(P, mod):  # représentant multilinéaire (réduction modulo I)
    R = {}
    for e, c in P.items():
        f = tuple(1 if k else 0 for k in e)
        R[f] = R.get(f, 0) + c
    return norm(R, mod)


def m_x(n, x):
    return tuple(1 if (j % 2) == x[j // 2] else 0 for j in range(2 * n))


def S_x(n, x):
    return tuple(bool(v) for v in m_x(n, x))


def supp(e):
    return tuple(bool(k) for k in e)


def f_n(n, c):
    return {m_x(n, x): c[x] for x in itertools.product((0, 1), repeat=n) if c[x]}


def e_xT(n, x, T):
    a = [0] * (2 * n)
    for i in T:
        a[2 * i + x[i]] = 1
    return a


def moebius(F, n, x, mod):  # sum_T (-1)^(n-|T|) F(e_(x,T))
    s = 0
    for r in range(n + 1):
        for T in itertools.combinations(range(n), r):
            s += (-1) ** (n - r) * F(e_xT(n, x, T))
    return s % mod if mod else s


def cube(N):
    return itertools.product((0, 1), repeat=N)


def fonctionnel(P, f, N, mod):
    return all(ev(P, a, mod) == ev(f, a, mod) for a in cube(N))


def case(P, n, x, mod):
    v = P.get(m_x(n, x), 0)
    return v % mod if mod else v


def defaut(P, n, x, mod):
    S = S_x(n, x)
    s = sum(c for e, c in P.items() if supp(e) == S and e != m_x(n, x))
    return s % mod if mod else s


def rand_poly(N, dmax, mod, rng, nterms):
    P = {}
    for _ in range(nterms):
        d = rng.randint(0, dmax)
        e = [0] * N
        for _ in range(d):
            e[rng.randrange(N)] += 1
        c = rng.randint(-3, 3)
        P[tuple(e)] = P.get(tuple(e), 0) + c
    return norm(P, mod)


rng = random.Random(20261207)
CORPS = [(None, "Z"), (2, "F2"), (3, "F3")]

# ---------- lemme A ----------
for n in (2, 3):
    N = 2 * n
    for mod, nom in CORPS:
        for _ in range(15):
            # (A1)/(A2) : H homogène de degré n aléatoire, élément de I^m de composante H, termes de degré >= n
            H = {}
            for _ in range(5):
                e = [0] * N
                for _ in range(n):
                    e[rng.randrange(N)] += 1
                H[tuple(e)] = H.get(tuple(e), 0) + rng.randint(1, 5)
            H = norm(H, mod)
            m = rng.randint(1, n)
            G = {}
            for e, c in H.items():
                idx = [k for k in range(N) for _ in range(e[k])]
                ks = rng.sample(idx, m)
                q = list(e)
                for k in ks:
                    q[k] -= 1
                g = {tuple(q): c * (-1) ** m}
                for k in ks:
                    g = mul(g, gen(N, k, mod), mod)
                G = add(G, g, mod)
            ok(hom(G, n) == H, f"A2 n={n} {nom}")
            ok(all(sum(e) >= n for e in G), f"A2 degrés >= n, n={n} {nom}")
            ok(all(ev(G, a, mod) == 0 for a in cube(N)), f"A2 nul sur le cube n={n} {nom}")
            # (A3) seuil : produit de n+1 générateurs par un polynôme quelconque
            Q = rand_poly(N, n, mod, rng, 4) or const(N, 1)
            g = Q
            for _ in range(n + 1):
                g = mul(g, gen(N, rng.randrange(N), mod), mod)
            ok(all(sum(e) >= n + 1 for e in g), f"A3 n={n} {nom}")
            # (A5) sens direct : g = P - ML(P) de degré <= n ne touche aucun monôme multilinéaire de degré n
            P = rand_poly(N, n, mod, rng, 8)
            g = add(P, ml(P, mod), mod, -1)
            ok(deg(g) <= n and all(ev(g, a, mod) == 0 for a in cube(N)), "A5 construction")
            ok(all(c == 0 or not (sum(e) == n and max(e) <= 1) for e, c in g.items()), f"A5 direct n={n} {nom}")
        # (A4)
        g = const(N, -1)
        g = mul(g, gen(N, 0, mod), mod)
        for i in range(1, n):
            g = mul(g, var(N, 2 * i), mod)
        ok(hom(g, n) == {m_x(n, (0,) * n): 1}, f"A4 n={n} {nom}")
        # (A5) réciproque : chaque monôme non multilinéaire de degré n
        for e in itertools.product(range(n + 1), repeat=N):
            if sum(e) == n and max(e) >= 2:
                k = e.index(max(e))
                q = list(e)
                q[k] -= 2
                g = mul({tuple(q): 1}, gen(N, k, mod), mod)
                ok(deg(g) == n and hom(g, n) == {e: 1}, f"A5 réciproque n={n} {nom}")

# ---------- lemme B, formule (3), corollaire, lemme R ----------
for n in (2, 3):
    N = 2 * n
    X = list(itertools.product((0, 1), repeat=n))
    for mod, nom in CORPS:
        for essai in range(20):
            c = {x: rng.randint(0, 9) for x in X}
            if mod:
                c = {x: v % mod for x, v in c.items()}
            f = f_n(n, c)
            R = rand_poly(N, 2 * n + 2, mod, rng, 10)
            P = add(f, add(R, ml(R, mod), mod, -1), mod)  # P = f + élément de I, degré quelconque
            ok(fonctionnel(P, f, N, mod), "B fonctionnel")
            for x in X:
                v4 = moebius(lambda a: ev(P, a, mod), n, x, mod)
                ok(v4 == c[x], f"B4 n={n} {nom}")  # B1 par Möbius sur les seules valeurs
                s1 = sum(cc for e, cc in P.items() if supp(e) == S_x(n, x))
                s1 = s1 % mod if mod else s1
                ok(s1 == c[x], f"B1 n={n} {nom}")
                d = defaut(P, n, x, mod)
                cx = case(P, n, x, mod)
                ok((cx - (c[x] - d)) % (mod or 10 ** 30) == 0, f"B2 n={n} {nom}")
                ok(all(sum(e) >= n + 1 for e, cc in P.items() if supp(e) == S_x(n, x) and e != m_x(n, x)),
                   "B2 degrés")
                ok((cx == c[x]) == (d == 0), f"corollaire 1 n={n} {nom}")
                v3 = moebius(lambda a: ev(hom(P, n), a, mod), n, x, mod)
                ok(v3 == cx, f"formule (3) n={n} {nom}")
            if deg(P) <= n:
                ok(all(case(P, n, x, mod) == c[x] for x in X), "B3")
        # B3 sur des P de degré <= n
        for _ in range(10):
            c = {x: rng.randint(0, 9) % (mod or 100) for x in X}
            f = f_n(n, c)
            R = rand_poly(N, n, mod, rng, 8)
            P = add(f, add(R, ml(R, mod), mod, -1), mod)
            ok(deg(P) <= n and all(case(P, n, x, mod) == c[x] for x in X), f"B3 deg<=n n={n} {nom}")
        # lemme R, réciproque : F(y) = (y_nu - Y_nu)/(c_nu - Y_nu), degré 1, F(c) - F(Y) = 1
        if mod:
            for _ in range(10):
                c = [rng.randrange(mod) for _ in X]
                Y = [rng.randrange(mod) for _ in X]
                diff = [i for i in range(len(X)) if c[i] != Y[i]]
                if diff:
                    nu = diff[0]
                    inv = pow((c[nu] - Y[nu]) % mod, mod - 2, mod)
                    F = lambda y: ((y[nu] - Y[nu]) * inv) % mod
                    ok((F(c) - F(Y)) % mod == 1, "lemme R")


# ---------- témoins ----------
def sq_input(P, k):  # entrée Z_k remplacée par la porte Z_k * Z_k : double l'exposant de Z_k
    return {tuple(2 * v if j == k else v for j, v in enumerate(e)): c for e, c in P.items()}


for n in (2, 3):
    N = 2 * n
    X = list(itertools.product((0, 1), repeat=n))
    zero = (0,) * n
    for mod, nom in [(None, "Z"), (2, "F2")]:
        # témoin de petite taille : g = m_(0..0), circuit de n-1 portes ; T1 : n portes
        g = {m_x(n, zero): 1}
        t = sq_input(g, 0)
        ok(fonctionnel(t, g, N, mod), f"une porte : fonctionnel n={n} {nom}")
        ok(case(t, n, zero, mod) == 0, f"une porte : case nulle n={n} {nom}")
        ok(deg(t) == n + 1, "une porte : degré n+1")
        for mode in ("tirés", "uns"):
            c = {x: (rng.randint(1, 8) if mode == "tirés" else 1) for x in X}
            if mod:
                c = {x: v % mod for x, v in c.items()}
            f = f_n(n, c)
            T1 = sq_input(f, 0)
            C0 = sq_input(sq_input(f, 0), 1)
            q2 = {m_x(n, zero): 1}
            q2 = {tuple(0 if j == 0 else v for j, v in enumerate(m_x(n, zero))): 1}  # Z_(2,0)...Z_(n,0)
            T2 = add(f, mul(gen(N, 0, mod), q2, mod), mod)
            ok(deg(T2) == n + 1, "T2 degré n+1")
            q3 = {tuple(0 if j in (0, 2 * (n - 1)) else v for j, v in enumerate(m_x(n, zero))): 1}
            T3 = add(f, mul(gen(N, 0, mod), q3, mod), mod)
            ok(deg(T3) == n, "T3 degré n")
            for P, nomP in ((T1, "T1"), (C0, "C0"), (T2, "T2"), (T3, "T3")):
                ok(fonctionnel(P, f, N, mod), f"{nomP} fonctionnel n={n} {nom}")
            for x in X:
                ok(case(T1, n, x, mod) == (c[x] if x[0] == 1 else 0), f"T1 cases n={n} {nom}")
                ok(case(C0, n, x, mod) == 0, f"C0 cases n={n} {nom}")
                attendu = (c[x] - 1) if x == zero else c[x]
                ok(case(T2, n, x, mod) == (attendu % mod if mod else attendu), f"T2 cases n={n} {nom}")
                ok(case(T3, n, x, mod) == c[x], f"T3 cases justes n={n} {nom}")
            ok(hom(T3, n) != f, "T3 : hom_n différent de f_n")
            ok(case(T2, n, zero, mod) != c[zero], f"T2 case fausse n={n} {nom}")
        # écart du formaliseur : [C] = f + 1 a la bonne composante de degré n mais n'est pas fonctionnel
        c = {x: 1 for x in X}
        f = f_n(n, c)
        C = add(f, const(N, 1), mod)
        ok(hom(C, n) == f and not fonctionnel(C, f, N, mod), "écart 1 du formaliseur")

# ---------- Q4 : (R-b) et cases d'un produit de formes linéaires = permanents ----------
def perm(M):
    k = len(M)
    return sum(eval_prod(M, s) for s in itertools.permutations(range(k)))


def eval_prod(M, s):
    p = 1
    for j, i in enumerate(s):
        p *= M[j][i]
    return p


for n in (2, 3):
    N = 2 * n
    for _ in range(5):
        L = [[rng.randint(-3, 3) for _ in range(N)] for _ in range(n)]
        P = const(N, 1)
        for j in range(n):
            P = mul(P, {tuple(1 if t == k else 0 for t in range(N)): L[j][k] for k in range(N) if L[j][k]}, None)
        for x in itertools.product((0, 1), repeat=n):
            M = [[L[j][2 * i + x[i]] for i in range(n)] for j in range(n)]
            ok(case(P, n, x, None) == perm(M), "Q4 per(M_x)")
        # (R-b) : SML(P) = sum_S (-1)^(n-|S|) hom_n(P)|blocs hors de S à 0, pour P quelconque
        Q = rand_poly(N, n + 2, None, rng, 12)
        sml = {e: c for e, c in Q.items() if all(e[2 * i] + e[2 * i + 1] == 1 for i in range(n))}
        tot = {}
        for r in range(n + 1):
            for S in itertools.combinations(range(n), r):
                Hs = {e: c for e, c in hom(Q, n).items() if all(e[2 * i] + e[2 * i + 1] == 0 for i in range(n) if i not in S)}
                tot = add(tot, Hs, None, (-1) ** (n - r))
        ok(tot == sml, "Q4 (R-b)")


# ---------- corps finis GF(p^k) et identité de Frobenius ----------
class GF:
    def __init__(self, p, k, modpoly):  # modpoly : coefficients de x^0..x^k, unitaire
        self.p, self.k, self.m = p, k, modpoly
        self.q = p ** k

    def elts(self):
        return list(itertools.product(range(self.p), repeat=self.k))

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def mul(self, a, b):
        p, k = self.p, self.k
        r = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        for d in range(2 * k - 2, k - 1, -1):
            c = r[d]
            if c:
                for t in range(k + 1):
                    r[d - k + t] = (r[d - k + t] - c * self.m[t]) % p
        return tuple(r[:k])

    def pow(self, a, e):
        r = tuple([1] + [0] * (self.k - 1))
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def zero(self):
        return tuple([0] * self.k)


def est_corps(F):
    un = tuple([1] + [0] * (F.k - 1))
    nz = [a for a in F.elts() if any(a)]
    return all(F.pow(a, F.q - 1) == un for a in nz) and len({F.pow(a, 1) for a in nz}) == F.q - 1 and \
        all(any(F.mul(a, b) == un for b in nz) for a in nz)


CORPS_FINIS = [GF(2, 4, [1, 1, 0, 0, 1]), GF(3, 2, [1, 0, 1]), GF(5, 2, [2, 0, 1])]  # x^4+x+1, x^2+1, x^2+2
for F in CORPS_FINIS:
    ok(est_corps(F), f"GF({F.p}^{F.k}) est un corps")
    for u in (1, 2, 3):
        q = F.p ** u
        for _ in range(30):
            A = [tuple(rng.randrange(F.p) for _ in range(F.k)) for _ in range(rng.randint(2, 5))]
            g = F.zero()
            for w in A:
                g = F.add(g, w)
            gauche = F.pow(g, q - 1)
            droite = tuple([1] + [0] * (F.k - 1))
            for kk in range(u):
                s = F.zero()
                for w in A:
                    s = F.add(s, F.pow(w, F.p ** kk))
                droite = F.mul(droite, F.pow(s, F.p - 1))
            ok(gauche == droite, f"Frobenius GF({F.p}^{F.k}) q={q}")
        # développement explicite en chemins de u(p-1) indices, petit A
        A = [tuple(rng.randrange(F.p) for _ in range(F.k)) for _ in range(2)]
        expos = [F.p ** kk for kk in range(u) for _ in range(F.p - 1)]
        if len(A) ** len(expos) <= 5000:
            tot = F.zero()
            for chemin in itertools.product(range(len(A)), repeat=len(expos)):
                t = tuple([1] + [0] * (F.k - 1))
                for idx, ex in zip(chemin, expos):
                    t = F.mul(t, F.pow(A[idx], ex))
                tot = F.add(tot, t)
            g = F.add(A[0], A[1])
            ok(tot == F.pow(g, q - 1), f"chemins GF({F.p}^{F.k}) q={q}")

# représentation régulière rho : GF(p^k) -> M_k(F_p), morphisme d'algèbres (proposition C')
for F in CORPS_FINIS[1:]:
    base = [tuple(1 if j == i else 0 for j in range(F.k)) for i in range(F.k)]

    def rho(a, F=F, base=base):
        return [list(F.mul(a, b)) for b in base]  # ligne i = coordonnées de a*b_i

    def mm(A, B, p):
        k = len(A)
        return [[sum(A[i][t] * B[t][j] for t in range(k)) % p for j in range(k)] for i in range(k)]

    for a in F.elts():
        for b in F.elts():
            ok(mm(rho(a), rho(b), F.p) == rho(F.mul(a, b)) or mm(rho(b), rho(a), F.p) == rho(F.mul(a, b)),
               "rho multiplicatif")
            ok([[(x + y) % F.p for x, y in zip(r, s)] for r, s in zip(rho(a), rho(b))] == rho(F.add(a, b)),
               "rho additif")

print(f"Recalcul indépendant de l'auditeur : {NB} contrôles passés, {time.time() - T0:.2f} s.")
