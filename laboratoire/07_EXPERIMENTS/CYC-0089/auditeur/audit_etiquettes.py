"""CYC-0089 -- contrôles indépendants de l'auditeur : question 3 (étiquettes partielles).

E1  Théorème 19, cœur : E_xi Var_K(phi_xi) = sum_t (1 - sum_g p_tg^2)/4, en Fraction exacte,
    par énumération de TOUS les xi, sur des K aléatoires (r = 3, Q = 3 ; r = 4, Q = 3) ;
    puis existence d'un xi avec Var_K >= V et la conclusion du théorème sur une instance.
E2  Théorème 17 (grappes) : un exemple nouveau, valeur exacte par ensemble acyclique et rang de la
    matrice d'échange sur Q.
E3  Proposition 18 (ii), (iv) : équilibre, diamètre, clique et rang exact.
E4  Théorème 16 (iv) : K = {0,1} x {1,2} dans [3]^2, R = 2 : c_X = c(2,2,2) = 1.
"""
from fractions import Fraction
from itertools import product, combinations
import random
import sys



def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)


def rang(rows):
    """rang exact sur Q (élimination de Gauss en Fraction)"""
    m = [[Fraction(v) for v in r] for r in rows]
    rk = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(rk, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk

random.seed(2026)


def ok(c, msg):
    if not c:
        print("ÉCHEC :", msg)
        sys.exit(1)


def equilibre(K, r, Q):
    for t in range(Q):
        for g in range(r):
            if sum(1 for x in K if x[t] == g) * r > 2 * len(K):
                return False
    return True


print("E1. Théorème 19 : espérance de la variance sur tous les xi")
for (r, Q) in [(3, 3), (4, 3), (3, 4)]:
    W = list(product(range(r), repeat=Q))
    for essai in range(3):
        while True:
            K = random.sample(W, random.randint(r, len(W) // 2))
            if equilibre(K, r, Q):
                break
        n = len(K)
        tot = Fraction(0)
        nb = 0
        best = Fraction(-1)
        for xi in product(range(2), repeat=r * Q):
            S = [{g for g in range(r) if xi[t * r + g]} for t in range(Q)]
            phi = [sum(1 for t in range(Q) if x[t] in S[t]) for x in K]
            m = Fraction(sum(phi), n)
            var = Fraction(sum(v * v for v in phi), n) - m * m
            tot += var
            best = max(best, var)
            nb += 1
        esp = tot / nb
        attendu = sum((1 - sum(Fraction(sum(1 for x in K if x[t] == g), n) ** 2 for g in range(r))) / 4
                      for t in range(Q))
        ok(esp == attendu, f"identité de variance {r,Q}")
        V = Fraction(Q * (r - 2), 4 * r)
        ok(attendu >= V and best >= V, "minoration de la variance")
    print(f"  (r,Q)=({r},{Q}) : 3 K équilibrés, identité exacte sur {nb} xi, max Var >= V")
# instance du théorème : r = 4, Q = 8, V = Q(1-2/r)/4 = 1, R = 1 <= sqrt(V)
r, Q, R = 4, 8, 1
W = list(product(range(r), repeat=Q))
while True:
    K = random.sample(W, 400)
    if equilibre(K, r, Q):
        break
V = Fraction(Q * (r - 2), 4 * r)
trouve = False
for _ in range(200):
    S = [{g for g in range(r) if random.random() < 0.5} for t in range(Q)]
    phi = [sum(1 for t in range(Q) if x[t] in S[t]) for x in K]
    n = len(K)
    m = Fraction(sum(phi), n)
    var = Fraction(sum(v * v for v in phi), n) - m * m
    if var >= V:
        cnt = sum(1 for a in phi for d in phi if d - a >= R)
        ok(Fraction(cnt) >= Fraction(r - 2, r) * n * n / (16 * Q), "conclusion du théorème 19")
        trouve = True
        break
ok(trouve, "aucun xi")
print(f"  instance r=4, Q=8, |K|=400, R=1 : xi avec Var >= V trouvé, compte >= (1-2/r)|K|^2/(16Q)")

print("E2. Théorème 17 : grappes")
# r = 3, Q = 4, R = 2 : grappes = boules de rayon 0 ou paires à distance 1, séparées d'au moins 2
K1 = [(0, 0, 0, 0), (0, 0, 0, 1)]
K2 = [(1, 1, 1, 1), (1, 1, 2, 1), (1, 1, 0, 1)]
K3 = [(2, 2, 0, 2)]
grappes = [K1, K2, K3]
K = [x for g in grappes for x in g]
R = 2
for i, g in enumerate(grappes):
    for x, y in combinations(g, 2):
        ok(dist(x, y) <= R - 1, "diamètre interne")
    for h in grappes[i + 1:]:
        for x in g:
            for y in h:
                ok(dist(x, y) >= R, "séparation")
X = [(a, d) for a in K for d in K]
Bp = [u for u in X if dist(*u) >= R]
gid = {x: i for i, g in enumerate(grappes) for x in g}
S = sorted([u for u in Bp if gid[u[0]] < gid[u[1]]], key=lambda u: gid[u[0]], reverse=True)
avant = sum(1 for i in range(len(S)) for j in range(i + 1, len(S)) if dist(S[i][1], S[j][0]) <= R - 1)
ok(avant == 0, "acyclique grappes")
idx = {u: i for i, u in enumerate(X)}
IM = [[0] * len(X) for _ in X]
for u in Bp:
    IM[idx[u]][idx[u]] += 1
    IM[idx[u]][idx[(u[1], u[0])]] -= 1
rq = rang(IM)
attendu = (len(K) ** 2 - sum(len(g) ** 2 for g in grappes)) // 2
ok(len(S) == attendu and rq == attendu, "valeur des grappes")
print(f"  |K| = {len(K)}, grappes 2/3/1 : acyclique {len(S)} = rang de l'échange {rq} = (|K|^2 - sum |K_i|^2)/2")

print("E3. Proposition 18")
# (ii) r = 3, Q = 6
r, Q = 3, 6
K = [x for x in product((1, 2), repeat=Q) if x.count(2) == Q // 3]
Kz = [tuple(c - 1 for c in x) for x in K]  # lettres 0..2 : 1 -> 0, 2 -> 1, lettre 2 absente
ok(equilibre(Kz, r, Q), "équilibre (ii)")
diam = max(dist(x, y) for x in K for y in K)
ok(diam == 2 * Q // 3, "diamètre (ii)")
print(f"  (ii) r=3, Q=6 : |K| = {len(K)}, équilibré, diamètre {diam} = 2Q/3")
# (iv)
r, Q, R = 4, 4, 3
K = [x for x in product((0, 1), repeat=4) if sum(x) == 2]
ok(equilibre(K, r, Q), "équilibre (iv)")
X = [(a, d) for a in K for d in K]
Bp = [u for u in X if dist(*u) >= R]
ok(len(Bp) == 6 and all(all(p + q == 1 for p, q in zip(*u)) for u in Bp), "B' = complements")
ok(all(dist(u[1], w[0]) <= R - 1 for u in Bp for w in Bp if u != w), "clique")
idx = {u: i for i, u in enumerate(X)}
IM = [[0] * len(X) for _ in X]
for u in Bp:
    for w in Bp:
        IM[idx[u]][idx[w]] = 1  # I - M avec M = -1 hors diagonale dans la clique
ok(rang(IM) == 1, "rang 1")
print(f"  (iv) X ∩ B' = 6 compléments, clique, c_X = 1 ; 1/36 = {1/36:.4f} < 9/256 = {9/256:.4f}")

print("E4. Théorème 16 (iv)")
K = [x for x in product((0, 1), (1, 2))]
R = 2
X = [(a, d) for a in K for d in K]
Bp = [u for u in X if dist(*u) >= R]
ok(len(Bp) > 0 and all(dist(u[1], w[0]) <= R - 1 for u in Bp for w in Bp if u != w), "clique produit")
print(f"  K = {{0,1}} x {{1,2}}, R = 2 : X ∩ B' a {len(Bp)} étiquettes formant une clique bidirigée : c_X = 1 = c(2,2,2)")
print("FIN : tous les contrôles de l'auditeur (étiquettes) passent")
