#!/usr/bin/env python3
"""Contrôles du contradicteur CYC-0088 (bibliothèque standard).
1. SML(P) = sum_S (-1)^(n-|S|) hom_n(P)|_{groupes hors de S mis à 0}   (P quelconque, degré > n permis)
2. [m_x]P = sum_T (-1)^(n-|T|) hom_n(P)(e_{x,T})                       (cases par valeurs aux points partiels)
   et la somme sans hom_n donne c_x - delta_x ... (sum sur support S_x, lemme B1)
3. Motif « permutation » en blocs binaires : SML(prod_j sum_i prod_k Z_{(i,k), j_k}) = indicatrice des
   codages binaires de permutations (N = 4, n = 8 groupes).
4. Frobenius : dans GF(2^k), (sum w)^(q-1) = prod_{k<u} sum w^(2^k) pour q = 2^u ; dans GF(3), la forme
   prod_k (sum w^(3^k))^2.
5. Algèbre de carré nul : les produits eps_S sont indépendants (dimension >= 2^n), vérifié pour n <= 4
   sur un modèle explicite minimal.
"""
import itertools, random, sys

random.seed(7)
OK = 0
def check(c, msg):
    global OK
    OK += 1
    if not c:
        print("ECHEC", msg); sys.exit(1)

def norm(P, p):
    return {m: (a % p if p else a) for m, a in P.items() if (a % p if p else a)}
def add(P, Q, p, s=1):
    R = dict(P)
    for m, a in Q.items(): R[m] = R.get(m, 0) + s * a
    return norm(R, p)
def mul(P, Q, p):
    R = {}
    for m1, a1 in P.items():
        for m2, a2 in Q.items():
            m = tuple(u + v for u, v in zip(m1, m2)); R[m] = R.get(m, 0) + a1 * a2
    return norm(R, p)
def hom(P, k): return {m: a for m, a in P.items() if sum(m) == k}
def ev(P, pt, p):
    s = 0
    for m, a in P.items():
        t = a
        for e, v in zip(m, pt): t *= v ** e
        s += t
    return s % p if p else s

def var(n, i, b):
    e = [0] * (2 * n); e[2 * i + b] = 1; return {tuple(e): 1}

def rand_poly(n, p, nterms, maxdeg):
    P = {}
    for _ in range(nterms):
        d = random.randint(0, maxdeg)
        e = [0] * (2 * n)
        for _ in range(d): e[random.randrange(2 * n)] += 1
        P[tuple(e)] = P.get(tuple(e), 0) + random.randint(-3, 3)
    return norm(P, p)

def sml(P, n):
    out = {}
    for m, a in P.items():
        if all(m[2 * i] + m[2 * i + 1] == 1 for i in range(n)): out[m] = a
    return out

def mx(n, x):
    e = [0] * (2 * n)
    for i, b in enumerate(x): e[2 * i + b] = 1
    return tuple(e)

for p in (0, 2, 3):
    for n in (2, 3):
        for _ in range(40):
            P = rand_poly(n, p, 25, 2 * n + 2)
            H = hom(P, n)
            # 1
            R = {}
            for S in itertools.product((0, 1), repeat=n):
                HS = {m: a for m, a in H.items()
                      if all(S[i] or (m[2 * i] == 0 and m[2 * i + 1] == 0) for i in range(n))}
                R = add(R, HS, p, (-1) ** (n - sum(S)))
            check(norm(R, p) == norm(sml(P, n), p), "identite 1")
            # 2
            for x in itertools.product((0, 1), repeat=n):
                tot = 0; tot_raw = 0
                for T in itertools.product((0, 1), repeat=n):
                    pt = [0] * (2 * n)
                    for i in range(n):
                        if T[i]: pt[2 * i + x[i]] = 1
                    s = (-1) ** (n - sum(T))
                    tot += s * ev(H, pt, p); tot_raw += s * ev(P, pt, p)
                case = P.get(mx(n, x), 0)
                supp = sum(a for m, a in P.items()
                           if all((m[2 * i + x[i]] > 0) and m[2 * i + 1 - x[i]] == 0 for i in range(n)))
                if p:
                    tot %= p; tot_raw %= p; case %= p; supp %= p
                check(tot == case, "identite 2 (avec hom_n)")
                check(tot_raw == supp, "identite 2' (sans hom_n : somme de support, lemme B1)")
print("identités 1, 2, 2' : conformes")

# 3. motif permutation, N = 4 lignes, K = 2 bits de colonne, n = 8 groupes (i,k)
N, K = 4, 2
n = N * K
def zv(i, k, b):
    e = [0] * (2 * n); e[2 * (i * K + k) + b] = 1; return {tuple(e): 1}
C = {tuple([0] * (2 * n)): 1}
for j in range(N):
    bits = [(j >> k) & 1 for k in range(K)]
    fac = {}
    for i in range(N):
        t = {tuple([0] * (2 * n)): 1}
        for k in range(K): t = mul(t, zv(i, k, bits[k]), 0)
        fac = add(fac, t, 0)
    C = mul(C, fac, 0)
S = sml(C, n)
expect = {}
for sig in itertools.permutations(range(N)):
    x = []
    for i in range(N):
        for k in range(K): x.append((sig[i] >> k) & 1)
    expect[mx(n, x)] = 1
check(S == expect, "motif permutation")
print("motif permutation : SML du produit de", N, "facteurs =", len(S), "monômes de coefficient 1 (attendu", len(expect), ") ; taille du produit O(N^2 log N)")

# 4. Frobenius en caractéristique 2 et 3
def gf2_mul(a, b, mod, k):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> k: a ^= mod
    return r
def gf2_pow(a, e, mod, k):
    r = 1
    while e:
        if e & 1: r = gf2_mul(r, a, mod, k)
        a = gf2_mul(a, a, mod, k); e >>= 1
    return r
mod8, k8 = 0x11B, 8
for _ in range(200):
    w = [random.randrange(256) for _ in range(random.randint(1, 9))]
    u = random.randint(1, 6); q = 2 ** u
    s = 0
    for v in w: s ^= v
    lhs = gf2_pow(s, q - 1, mod8, k8)
    rhs = 1
    for kk in range(u):
        t = 0
        for v in w: t ^= gf2_pow(v, 2 ** kk, mod8, k8)
        rhs = gf2_mul(rhs, t, mod8, k8)
    check(lhs == rhs, "Frobenius car. 2")
p = 3
for _ in range(200):
    w = [random.randrange(3) for _ in range(random.randint(1, 9))]
    u = random.randint(1, 5); q = 3 ** u
    lhs = pow(sum(w) % 3, q - 1, 3)
    rhs = 1
    for kk in range(u):
        rhs = rhs * pow(sum(pow(v, 3 ** kk, 3) for v in w) % 3, 2, 3) % 3
    check(lhs == rhs, "Frobenius car. 3")
print("Frobenius : (somme)^(q-1) = produit de log_p q sommes de puissances p^k, puissance p-1 : conforme")

# 5. algèbre de carré nul : modèle F[eps]/(eps_i^2), base des eps_S ; contrôle de l'argument
# d'indépendance : pour toute combinaison non nulle sum a_S eps_S, il existe T avec
# (sum a_S eps_S) * eps_{T^c} = a_T eps_[n] != 0 (T minimal dans le support).
for n5 in range(1, 5):
    subsets = list(itertools.product((0, 1), repeat=n5))
    for _ in range(100):
        a = {S: random.randint(-2, 2) for S in subsets}
        if all(v == 0 for v in a.values()): continue
        Tmin = min((S for S in subsets if a[S]), key=sum)
        comp = tuple(1 - t for t in Tmin)
        prod = {}
        for S, v in a.items():
            if v and all(not (s and c) for s, c in zip(S, comp)):
                U = tuple(s | c for s, c in zip(S, comp))
                prod[U] = prod.get(U, 0) + v
        full = tuple([1] * n5)
        # seuls les S inclus dans Tmin survivent ; par minimalité seul Tmin donne eps_[n]
        check(prod.get(full, 0) == a[Tmin], "carré nul")
print("algèbre de carré nul : argument d'indépendance des eps_S conforme pour n <= 4")
print("contrôles passés :", OK)
