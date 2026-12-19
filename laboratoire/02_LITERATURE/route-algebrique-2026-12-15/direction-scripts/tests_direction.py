"""Tests discriminants de la direction (étude de faisabilité du 15 décembre 2026).
1. Rangs de coupure de DISJ et IP sur F2 et Q (n <= 6).
2. Relèvement de IP modulo 2^q de rang <= somme_{k<=q} C(n,k) (construction explicite, contrôlée).
3. Matrice de DISJ unimodulaire : équivalente à l'identité par des applications locales entières.
4. Idempotents de (Z/2^q)[y] de degré <= 3 à coefficients < 2^q : seulement 0 et 1 (q = 2, 3)."""
from fractions import Fraction
from itertools import product
from math import comb

def rang(M, p=None):
    M = [[(x % p) if p else Fraction(x) for x in r] for r in M]
    r, lignes, cols = 0, len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, lignes) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p) if p else 1 / M[r][c]
        M[r] = [(x * inv) % p if p else x * inv for x in M[r]]
        for i in range(lignes):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [((a - f * b) % p) if p else a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def matrice(n, f):
    pts = list(product((0, 1), repeat=n))
    return [[f(x, y) for y in pts] for x in pts], pts

disj = lambda x, y: int(all(not (a and b) for a, b in zip(x, y)))
ip = lambda x, y: sum(a * b for a, b in zip(x, y)) % 2
controles = 0
print("n  DISJ(F2) DISJ(Q)  IP(F2) IP(Q)")
for n in range(1, 7):
    D, _ = matrice(n, disj); I, _ = matrice(n, ip)
    rd2, rdq, ri2, riq = rang(D, 2), (rang(D) if n <= 5 else None), rang(I, 2), (rang(I) if n <= 5 else None)
    assert rd2 == 2 ** n and ri2 == n
    controles += 2
    print(n, rd2, rdq, ri2, riq)

# 2. Relèvement de IP mod 2^q : Z = somme_{1<=|S|<=q} (-2)^{|S|-1} x^S y^S
for n in range(2, 6):
    for q in range(1, 4):
        I, pts = matrice(n, ip)
        def z(x, y):
            tot = 0
            for k in range(1, q + 1):
                for S in __import__("itertools").combinations(range(n), k):
                    if all(x[i] and y[i] for i in S):
                        tot += (-2) ** (k - 1)
            return tot
        Z = [[z(x, y) for y in pts] for x in pts]
        assert all((Z[i][j] - I[i][j]) % (2 ** q) == 0 for i in range(len(pts)) for j in range(len(pts)))
        borne = sum(comb(n, k) for k in range(1, q + 1))
        rz = rang(Z)
        assert rz <= borne
        controles += 2
        print(f"IP n={n} q={q} : rang_Q du relèvement = {rz} <= {borne} (contre 2^n = {2**n})")

# 3. DISJ = produit tensoriel de [[1,1],[1,0]], de déterminant -1 : unimodulaire
for n in range(1, 6):
    D, _ = matrice(n, disj)
    assert rang(D) == 2 ** n and all(rang(D, p) == 2 ** n for p in (2, 3, 5, 7))
    controles += 1
print("DISJ : rang plein sur Q, F2, F3, F5, F7 pour n <= 5 (déterminant ±1)")

# 4. Idempotents de (Z/2^q)[y], degré <= 3
def mul(a, b, m):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] = (c[i + j] + u * v) % m
    return c
for q in (2, 3):
    m = 2 ** q
    trouves = []
    for coeffs in product(range(m), repeat=4):
        a = list(coeffs)
        sq = mul(a, a, m)
        if all((sq[i] - (a[i] if i < 4 else 0)) % m == 0 for i in range(len(sq))):
            trouves.append(coeffs)
    assert trouves == [(0, 0, 0, 0), (1, 0, 0, 0)], trouves
    controles += 1
    print(f"(Z/{m})[y], deg <= 3 : idempotents {trouves}")
print("contrôles :", controles, "échecs : 0")
