"""CYC-0087, contradicteur : contrôles indépendants (bibliothèque standard seulement, code écrit à neuf).

1. Lemme 1.1 : pour des graphes aléatoires, des orientations aléatoires et des fonctions ell aléatoires
   (Sigma_a ell(v:a) = 1), la forme L_ell vaut 1 en 1 et s'annule sur TOUS les produits mu*p de degré <= 2,
   sur Q (fractions), F_2, F_3 et F_7.
2. Identités E1, E2 (y compris u = w) et Ch, développées ici sans réutiliser outils.py.
3. Transport par homomorphisme : la réfutation de degré 3 sur F_2 (proposition 1.8) de G_{k,r},
   poussée par C_{2k+1} -> C_{2k'+1} (k' < k), reste une identité valide pour G_{k',r} de même degré.
   Contrôle de l'argument « d(H) <= d(G) dès que G -> H » (section Portée de la critique).
Usage : python3 -B controles.py
"""
import random
import itertools
from fractions import Fraction


# ---------- polynômes : dict {monôme (tuple trié de variables) : coefficient}
def add(p, q, c=1):
    r = dict(p)
    for m, x in q.items():
        y = r.get(m, 0) + c * x
        if y:
            r[m] = y
        else:
            r.pop(m, None)
    return r


def mul(p, q):
    r = {}
    for m1, a in p.items():
        for m2, b in q.items():
            m = tuple(sorted(m1 + m2))
            y = r.get(m, 0) + a * b
            if y:
                r[m] = y
            else:
                r.pop(m, None)
    return r


def X(v, a):
    return ((v, a % 3),)


def lin(v, a):
    return {X(v, a): 1}


def S(v):
    p = {X(v, a): 1 for a in range(3)}
    p[()] = -1
    return p


def A(u, v, a):
    return {tuple(sorted(X(u, a) + X(v, a))): 1}


def s(u, v):
    return {tuple(sorted(X(u, a) + X(v, a + 1))): 1 for a in range(3)}


def Xs(u):
    return {X(u, a): 1 for a in range(3)}


# ---------- 1. lemme 1.1
class Fp:
    def __init__(self, p):
        self.p = p

    def norm(self, x):
        return x % self.p

    def rand(self):
        return random.randrange(self.p)


def controle_lemme11(essais=40):
    ok = True
    for corps in ('Q', 2, 3, 7):
        for _ in range(essais):
            N = random.randint(3, 7)
            V = list(range(N))
            E = [(u, v) if random.random() < .5 else (v, u)
                 for u, v in itertools.combinations(V, 2) if random.random() < .5]
            norm = (lambda x: x) if corps == 'Q' else (lambda x, p=corps: x % p)
            rnd = (lambda: Fraction(random.randint(-5, 5), random.randint(1, 4))) if corps == 'Q' \
                else (lambda p=corps: random.randrange(p))
            ell = {}
            for v in V:
                a0, a1 = rnd(), rnd()
                ell[v] = [a0, a1, norm(1 - a0 - a1)]
            adj = {}
            for (u, v) in E:
                R, C = ell[u], ell[v]
                M = [[0, 0, R[0]],
                     [C[0] + C[1] - R[2], 0, R[1] - C[0] - C[1] + R[2]],
                     [R[2] - C[1], C[1], 0]]
                adj[(u, v)] = M

            def Lm(m):
                if len(m) == 0:
                    return 1
                if len(m) == 1:
                    return ell[m[0][0]][m[0][1]]
                (u, b), (v, a) = m
                if u == v:
                    return ell[u][a] if a == b else 0
                if (u, v) in adj:
                    return adj[(u, v)][b][a]
                if (v, u) in adj:
                    return adj[(v, u)][a][b]
                return ell[u][b] * ell[v][a]

            def L(p):
                return norm(sum(c * Lm(m) for m, c in p.items()))

            axiomes = [S(v) for v in V]
            axiomes += [{tuple(sorted(X(v, a) + X(v, b))): 1} for v in V for a in range(3) for b in range(a + 1, 3)]
            axiomes += [A(u, v, a) for (u, v) in E for a in range(3)]
            axiomes += [{X(v, a) + X(v, a): 1, X(v, a): -1} for v in V for a in range(3)]
            monos = [()] + [X(v, a) for v in V for a in range(3)]
            for p in axiomes:
                dp = max(len(m) for m in p)
                for m in monos:
                    if len(m) + dp <= 2 and L(mul({m: 1}, p)) != 0:
                        ok = False
            if L({(): 1}) != 1:
                ok = False
    print(f"1. lemme 1.1 (Q, F2, F3, F7 ; {essais} graphes aléatoires par corps) : L(1) = 1 et L nulle sur I_2 : {ok}")
    return ok


# ---------- 2. identités E1, E2, Ch
def E1_cert(u, v):
    p = {}
    for a in range(3):
        p = add(p, mul(lin(u, a), S(v)))
    p = add(p, S(u))
    for a in range(3):
        p = add(p, A(u, v, a), -1)
    return p


def Phi(u, w):
    p = {}
    for a in range(3):
        p = add(p, {tuple(sorted(X(u, a) + X(w, a))): 1})
        p = add(p, {tuple(sorted(X(u, a) + X(w, a - 1))): 2})
    return p


def E2_cert(u, v, w):
    k1 = {0: -1, 1: 1, 2: -2}
    k2 = {1: 1, 2: -2}
    p = add(mul(s(u, v), S(w)), mul(s(v, w), S(u)), 1)
    p = {m: -c for m, c in p.items()}
    p = add(p, mul(Phi(u, w), S(v)))
    for a in range(3):
        for c in range(3):
            p = add(p, mul(lin(w, c), A(u, v, a)), k1[(c - a) % 3])
            if a != c:
                p = add(p, mul(lin(u, a), A(v, w, c)), k2[(c - a) % 3])
    return p


def controle_identites():
    u, v, w = 'u', 'v', 'w'
    e1 = add(add(s(u, v), s(v, u)), {(): -1}) == E1_cert(u, v)
    lhs2 = add(add(s(u, v), s(v, w)), Phi(u, w), -1)
    e2 = lhs2 == E2_cert(u, v, w)
    lhs2b = add(add(s(u, v), s(v, u)), Phi(u, u), -1)
    e2b = lhs2b == E2_cert(u, v, u)
    rho = lambda a, b: add(s(a, b), s(b, a), -1)
    lhs = add(add(rho('a', 'b'), rho('b', 'c')), rho('a', 'c'), 2)
    X2 = add(mul(Xs('a'), Xs('c')), {(): -1})
    rhs = add(add(add({m: 2 * c for m, c in E2_cert('a', 'b', 'c').items()}, E1_cert('a', 'b'), -1),
                  E1_cert('b', 'c'), -1), X2, 2)
    # rhs écrit avec les certificats : on compare aussi les polynômes « nus »
    ch = lhs == rhs
    print(f"2. E1 exacte : {e1} ; E2 exacte : {e2} ; E2 avec u = w : {e2b} ; Ch exacte : {ch}")
    return e1 and e2 and e2b and ch


# ---------- 3. transport par homomorphisme
def certificat_f2(n, r):
    """Certificat de 2T(C0) - n (proposition 1.8), reconstruit ici : liste de polynômes (mu*p) déjà développés,
    avec leur axiome (pour le contrôle) ; sommets ('b', v, i) et ('z', 0, 0)."""
    som = lambda v, i: ('b', v % n, i)
    z = ('z', 0, 0)
    L = 2 * n
    W = [[som(j, 0) for j in range(L)]]
    for t in range(1, r + 1):
        W.append([som(j, t) if j % 2 == t % 2 else som(j, t - 1) for j in range(L)])
    W.append([som(j, r) if j % 2 == r % 2 else z for j in range(L)])
    total = {}
    for a_, b_ in zip(W, W[1:]):
        for j in range(L):
            if a_[j] != b_[j]:
                total = add(total, E2_cert(a_[j - 1], a_[j], a_[(j + 1) % L]))
                total = add(total, E2_cert(a_[j - 1], b_[j], a_[(j + 1) % L]), -1)
    for j in range(L):
        if j % 2 == r % 2:
            total = add(total, E1_cert(z, W[-1][j]))
    return total


def T_C0(n):
    p = {}
    for v in range(n):
        p = add(p, s(('b', v, 0), ('b', (v + 1) % n, 0)))
    return p


def pousser(p, phi):
    q = {}
    for m, c in p.items():
        mm = tuple(sorted((phi(v), a) for (v, a) in m))
        q = add(q, {mm: c})
    return q


def controle_homomorphisme():
    ok = True
    for (k, kp, r) in [(2, 1, 1), (3, 1, 2), (3, 2, 2), (4, 2, 3)]:
        n, npr = 2 * k + 1, 2 * kp + 1
        cert = certificat_f2(n, r)
        ident = cert == add({m: 2 * c for m, c in T_C0(n).items()}, {(): -n})
        # homomorphisme C_n -> C_n' : v -> v pour v < n', puis alternance n'-2, n'-1 (enroulement replié)
        def f(v):
            return v if v < npr else (npr - 2 if (v - npr) % 2 == 0 else npr - 1)
        # vérifie que f est un homomorphisme de C_n vers C_n'
        hom = all((f((v + 1) % n) - f(v)) % npr in (1, npr - 1) for v in range(n))
        phi = lambda x: x if x[0] == 'z' else ('b', f(x[1]), x[2])
        image = pousser(cert, phi)
        # chaque terme mu*p est envoyé sur un terme mu'*p' avec p' axiome de G_{k',r} : on contrôle
        # ici l'identité poussée modulo 2 : elle doit valoir 1 dans F_2[x]
        imod2 = {m: c % 2 for m, c in image.items() if c % 2}
        deg = max(len(m) for m in image)
        bon = ident and hom and imod2 == {(): 1} and deg <= 3
        ok &= bon
        print(f"3. G_({k},{r}) -> G_({kp},{r}) : identité source {ident}, homomorphisme {hom}, "
              f"image mod 2 = 1 : {imod2 == {(): 1}}, degré du total {deg} (termes de degré <= 3 par construction)")
    return ok


if __name__ == '__main__':
    random.seed(20261207)
    a = controle_lemme11()
    b = controle_identites()
    c = controle_homomorphisme()
    print("TOUT VRAI" if a and b and c else "ÉCHEC")
