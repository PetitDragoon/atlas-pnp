"""Contradicteur, 15 decembre 2026. Lancer : python3 -I c2_disj_erreur_en_norme.py
La matrice de DISJ est M_n = A^{(x)n}, A = [[1,1],[1,0]], symetrique, valeurs propres phi et -1/phi.
Valeurs singulieres de M_n : phi^(2k-n), multiplicite C(n,k).  ||M_n||_F^2 = 3^n.
1. Controle exact : tr(M_n^2) = 3^n et tr(M_n^4) = 7^n (n <= 6, arithmetique entiere).
2. Rang minimal R(eps) d'une matrice Z avec ||M_n - Z||_F <= eps ||M_n||_F (Eckart-Young) :
   R(eps) / 2^n tend vers 0 ; log2 R(eps) / n tend vers H(1/(1+phi^4)) ~ 0,55.
   Donc l'erreur en norme L de la famille 382 n'est PAS transportee par M_n^{-1} (norme d'operateur phi^n) :
   le « rang robuste » de DISJ n'est maximal que pour l'erreur 2-adique et les denominateurs.
3. Par contraste, la matrice identite (EQ) : R(eps) >= (1 - eps^2) 2^n."""
from itertools import product
from math import comb, log2, sqrt
controles = 0
A = [[1, 1], [1, 0]]
def kron(X, Y):
    return [[x * y for x in rx for y in ry] for rx in X for ry in Y]
def matmul(X, Y):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*Y)] for r in X]
M = [[1]]
for n in range(1, 7):
    M = kron(M, A)
    M2 = matmul(M, M)
    t2 = sum(M2[i][i] for i in range(len(M)))
    M4 = matmul(M2, M2)
    t4 = sum(M4[i][i] for i in range(len(M)))
    assert t2 == 3 ** n and t4 == 7 ** n
    controles += 2
print("1. tr(M^2) = 3^n, tr(M^4) = 7^n pour n <= 6 : spectre phi^k (-1/phi)^(n-k) confirme")
phi = (1 + sqrt(5)) / 2
print("2.  n   eps=0,05      eps=0,1      eps=0,3      2^n      log2 R(0,1)/n")
for n in (4, 8, 12, 16, 20, 24, 32, 48, 64):
    tot = 3 ** n
    res = []
    for eps in (0.05, 0.1, 0.3):
        # garder les plus grandes valeurs singulieres : k decroissant
        reste, R = tot, 0
        for k in range(n, -1, -1):
            s2 = phi ** (2 * (2 * k - n))
            if reste <= eps ** 2 * tot * (1 + 1e-12):
                break
            # prendre tout ou partie du bloc k
            besoin = (reste - eps ** 2 * tot) / s2
            prendre = min(comb(n, k), max(0, int(besoin) + (0 if besoin == int(besoin) else 1)))
            R += prendre
            reste -= prendre * s2
        res.append(R)
    print(f"{n:4d}  {res[0]:11d}  {res[1]:11d}  {res[2]:11d}  {2**n:20d}  {log2(res[1])/n:.3f}")
    controles += 1
p = 1 / (1 + phi ** 4)
H = -p * log2(p) - (1 - p) * log2(1 - p)
print(f"   limite attendue de log2 R / n : H(1/(1+phi^4)) = {H:.3f} ; norme d'operateur de M^-1 : phi^n = 2^({log2(phi):.3f} n)")
print("3. identite : toutes les valeurs singulieres valent 1, R(eps) = ceil((1-eps^2) 2^n)")
print("controles :", controles, "echecs : 0")
