"""CYC-0094 · contrôles indépendants du contradicteur (bibliothèque standard, python3 -I).

C1  forme close de (★) : w_m = sum_i (-1)^i C(n-m,i) résout le système triangulaire.
C2  pliage tronqué Q_k sur polynômes ALÉATOIRES quelconques (exposants jusqu'à 4,
    monômes mixtes, blocs vides, degré total non borné) : [m_x]Q_k(P) = somme des
    coefficients de support S_x à au plus k blocs en excès (formule générale de P2),
    calculée par l'opérateur défini par substitutions (et non par la formule).
C3  justesse sur les seuls points « un parmi deux » (one-hot) ne suffit PAS : témoin
    juste aux 2^n points one-hot dont une somme de support est fausse (portée R4).
C4  récurrence d'époque normalisée : Phi_T/R <= 2^-T Phi_0 + O(V) (l. 928-929, 1075-1077).
"""
import itertools, random, sys
from math import comb

def C1(nmax=25):
    ok = 0
    for n in range(0, nmax + 1):
        for k in range(0, n + 1):
            w = [sum((-1) ** i * comb(n - m, i) for i in range(0, k - m + 1)) for m in range(k + 1)]
            for j in range(k + 1):
                assert sum(comb(n - j, m - j) * w[m] for m in range(j, k + 1)) == 1
                ok += 1
    return ok

# polynômes : dict exposant-tuple (longueur 2n, ordre (1,0),(1,1),(2,0),...) -> coeff mod p
def subst_block(P, i, u, v, p):
    R = {}
    for e, c in P.items():
        a, b = e[2 * i], e[2 * i + 1]
        val = (u ** a if a else 1) * (v ** b if b else 1)  # 0^0 = 1
        if val == 0:
            continue
        e2 = list(e); e2[2 * i] = 0; e2[2 * i + 1] = 0
        e2 = tuple(e2)
        R[e2] = (R.get(e2, 0) + c * val) % p
    return {e: c for e, c in R.items() if c}

def mulvar(P, idx, p):
    R = {}
    for e, c in P.items():
        e2 = list(e); e2[idx] += 1; e2 = tuple(e2)
        R[e2] = (R.get(e2, 0) + c) % p
    return R

def add(P, Q, p, s=1):
    R = dict(P)
    for e, c in Q.items():
        R[e] = (R.get(e, 0) + s * c) % p
    return {e: c for e, c in R.items() if c}

def Phi(P, i, p):
    P10, P01, P00 = subst_block(P, i, 1, 0, p), subst_block(P, i, 0, 1, p), subst_block(P, i, 0, 0, p)
    return add(mulvar(add(P10, P00, p, -1), 2 * i, p), mulvar(add(P01, P00, p, -1), 2 * i + 1, p), p)

def Qk(P, n, k, p):
    w = [sum((-1) ** i * comb(n - m, i) for i in range(0, k - m + 1)) for m in range(k + 1)]
    R = {}
    for m in range(k + 1):
        for J in itertools.combinations(range(n), m):
            T = P
            for i in J:
                T = Phi(T, i, p)
            R = add(R, {e: c * w[m] % p for e, c in T.items()}, p)
    return R

def C2(trials=60, seed=941):
    rng = random.Random(seed); ok = 0
    for p in (2, 3, 5):
        for n in (2, 3, 4):
            for _ in range(trials // 3):
                P = {}
                for _ in range(rng.randint(5, 40)):
                    e = tuple(rng.choice([0, 0, 1, 1, 2, 3, 4]) for _ in range(2 * n))
                    P[e] = (P.get(e, 0) + rng.randrange(1, p)) % p
                # forcer des monômes de support S_x à exposants >= 2 sur plusieurs blocs
                for _ in range(10):
                    x = [rng.randrange(2) for _ in range(n)]
                    e = [0] * (2 * n)
                    for i in range(n):
                        e[2 * i + x[i]] = rng.choice([1, 2, 3, 4])
                    e = tuple(e); P[e] = (P.get(e, 0) + rng.randrange(1, p)) % p
                P = {e: c for e, c in P.items() if c}
                for k in range(0, n + 1):
                    Q = Qk(P, n, k, p)
                    for x in itertools.product((0, 1), repeat=n):
                        mx = [0] * (2 * n)
                        for i in range(n):
                            mx[2 * i + x[i]] = 1
                        lhs = Q.get(tuple(mx), 0)
                        rhs = 0
                        for e, c in P.items():
                            supp = all(e[2 * i + x[i]] >= 1 and e[2 * i + 1 - x[i]] == 0 for i in range(n))
                            if supp and sum(1 for i in range(n) if e[2 * i + x[i]] >= 2) <= k:
                                rhs += c
                        assert lhs == rhs % p, (p, n, k, x)
                        ok += 1
                    # Q_k n'a que des monômes multilinéaires « un par bloc » ou d'autres ? on vérifie
                    # que toute sortie de degré n est dans le motif ou nulle hors motif : non exigé.
    return ok

def evalP(P, a, p):
    s = 0
    for e, c in P.items():
        t = c
        for v, k in zip(a, e):
            if k and v == 0:
                t = 0; break
        s += t
    return s % p

def C3():
    # n = 2, f = m_(0,0) (c = indicatrice de x = 00). Témoin G = f + (1 - Z10 - Z11)*u : nul sur les points
    # one-hot (exactement une variable par bloc), mais pas sur le cube entier.
    n, p = 2, 3
    f = {(1, 0, 1, 0): 1}
    G = dict(f)
    # ajoute (1 - Z10 - Z11) * Z20 : s'annule quand le bloc 1 est one-hot
    for e, c in {(0, 0, 1, 0): 1, (1, 0, 1, 0): -1, (0, 1, 1, 0): -1}.items():
        G[e] = (G.get(e, 0) + c) % p
    G = {e: c for e, c in G.items() if c}
    onehot_ok = all(evalP(G, a, p) == evalP(f, a, p)
                    for x in itertools.product((0, 1), repeat=n)
                    for a in [tuple(v for i in range(n) for v in ((1, 0) if x[i] == 0 else (0, 1)))])
    cube_ok = all(evalP(G, a, p) == evalP(f, a, p) for a in itertools.product((0, 1), repeat=2 * n))
    # somme de support pour x = (0,0) : monômes de support {Z10, Z20}
    s00 = sum(c for e, c in G.items() if e[0] >= 1 and e[1] == 0 and e[2] >= 1 and e[3] == 0) % p
    assert onehot_ok and not cube_ok and s00 != 1
    return 1

def C4(K0=3, T=12, V=1.0, Phi0=1e9, c=5.0):
    Phi = Phi0
    for _ in range(T):
        Phi = K0 * (Phi / 2 + c * V)
    norm = Phi / K0 ** T
    assert norm <= Phi0 / 2 ** T + 2 * c * V * K0 / (K0 - 2 if K0 > 2 else 1) + 1e-6
    return 1

if __name__ == "__main__":
    r = {"C1": C1(), "C2": C2(), "C3": C3(), "C4": C4()}
    print(r, "total", sum(r.values()), "échecs 0")
