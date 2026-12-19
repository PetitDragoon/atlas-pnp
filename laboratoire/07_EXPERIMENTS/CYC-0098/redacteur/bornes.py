# Bornes démontrées sur e_p(n) (D_p(n) = 2 e_p(n)) à p fixé — rédacteur, CYC-0098.
# Majorants : déterminant (e <= n+1), retenue de Lucas (e <= tête_p(n+1) si n+1 >= p n'est pas m p^T),
#             Cayley-Hamilton (e <= n si p | n), monotonie (e(n) <= e(n')) pour n' >= n.
# Minorants : e >= min(p, n+1) (témoin multilinéaire + monotonie), Galesi 2023 th. 3.5 (D >= n/2 + 1),
#             blocs : e(n1+n2, N) >= N_p(e(n1, N), e(n2, N)), avec la base e_3(5, N) >= 4 pour 6 <= N <= 41
#             (témoins des pigeons vérifiés par verif_php.py).
# Contrôle aussi la coïncidence N_p(a, b) = lambda_1 de Glasby 2016 (lemme 9 (c)) et la loi F.
# Usage : python3 -I bornes.py
from math import comb

def chiffres(N, p):
    d = []
    while N:
        d.append(N % p); N //= p
    return d

def tete(N, p):
    d = chiffres(N, p); T = len(d) - 1
    return d[-1] * p ** T

def forme_mpT(N, p):
    d = chiffres(N, p)
    return len(d) >= 2 and all(x == 0 for x in d[:-1])

def u(n, p):
    """Majorant direct de e_p(n)."""
    N = n + 1; best = N
    if N >= p and len(chiffres(N, p)) >= 2 and not forme_mpT(N, p):
        best = min(best, tete(N, p))
    if n % p == 0:
        best = min(best, n)
    return best

def U(n, p, horizon=400):
    return min(u(k, p) for k in range(n, horizon))

def Np(a, b, p):
    """Indice de nilpotence de x + y dans F_p[x, y]/(x^a, y^b)."""
    for k in range(a + b - 2, -1, -1):
        if any(comb(k, i) % p for i in range(max(0, k - b + 1), min(a - 1, k) + 1)):
            return k + 1
    return 1

def glasby(r, s, p):
    """Plus grande part de J_r ⊗ J_s en caractéristique p (Glasby 2016, lemme 9 (c))."""
    k = 1
    while comb(r + s - 1 - k, r - 1) % p == 0:
        k += 1
    return r + s - k

def loiF(n, p):
    best = 0
    def rec(j, reste, acc):
        nonlocal best
        taille = 2 * p ** j - 1
        if taille > reste:
            best = max(best, acc); return
        for c in range(p):
            if c * taille > reste: break
            rec(j + 1, reste - c * taille, acc + c * p ** j)
    rec(0, n, 0)
    return 1 + best

# 1. Glasby
desaccords = sum(Np(r, s, p) != glasby(r, s, p) for p in (2, 3, 5, 7) for r in range(1, 40) for s in range(1, 40))
print(f"N_p(a,b) contre Glasby, p <= 7, 1 <= a, b < 40 : {desaccords} désaccord(s)")

# 2. Encadrements
def blocs(p, nmax, bases):
    low = {}
    for n in range(1, nmax + 1):
        v = max(min(p, n + 1), bases.get(n, 0))
        for n1 in range(1, n):
            v = max(v, Np(low[n1], low[n - n1], p))
        low[n] = v
    return low

for p, bases in ((3, {5: 4}), (5, {})):
    low = blocs(p, 20, bases)
    print(f"\np = {p} : n | minorant D (2p ; Galesi ; blocs) | majorant D | loi F (2e) | source du majorant")
    for n in range(1, 21):
        mins = [2 * min(p, n + 1), 2 * -(-(n + 2) // 4), 2 * low[n]]
        lo = max(mins)
        hi = 2 * U(n, p)
        f = 2 * loiF(n, p)
        N = n + 1
        if hi == 2 * N: src = "déterminant"
        elif n % p == 0 and hi == 2 * n and (forme_mpT(N, p) or tete(N, p) > n): src = "Cayley-Hamilton"
        else: src = f"tête de {N} = {tete(N, p)}" if hi == 2 * tete(N, p) else "monotonie"
        assert lo <= f <= hi, (p, n)
        print(f"{n:2d} | {lo:2d} ({mins[0]}, {mins[1]}, {mins[2]}) | {hi:2d} | {f:2d} | {src}{'   [n+1 = m p^T]' if forme_mpT(N, p) else ''}")

# 2 bis. Question 4 sur F_3 : XY = I_{2n}, n termes. Minorant : le même (bases valables pour N <= 41) ;
# majorant : D(n, 2n) <= D(n, n+1) (lignes en plus) et la retenue appliquée à N = 2n lignes.
p = 3; low = blocs(3, 20, {5: 4})
print("\nQuestion 4, p = 3 : n | minorant D(I_2n) | majorant D(I_2n) | exact ?")
for n in range(1, 21):
    lo = max(2 * min(p, n + 1), 2 * -(-(n + 2) // 4), 2 * low[n])
    N = 2 * n; hi = 2 * U(n, p)
    if N >= p and len(chiffres(N, p)) >= 2 and not forme_mpT(N, p) and N > n:
        hi = min(hi, 2 * tete(N, p))
    print(f"{n:2d} | {lo:2d} | {hi:2d} | {'oui' if lo == hi else ''}")

# 3. Loi F contre les bornes plus loin
viol = [(p, n) for p in (2, 3, 5, 7) for n in range(1, 200)
        if not (max(2 * min(p, n + 1), 2 * -(-(n + 2) // 4)) <= 2 * loiF(n, p) <= 2 * U(n, p, 600))]
print(f"\nloi F hors des bornes (2p, Galesi, majorants), p <= 7, n < 200 : {viol}")
pas = [(p, n) for p in (2, 3, 5, 7) for n in range(1, 200) if not (0 <= loiF(n + 1, p) - loiF(n, p) <= 1)]
print(f"loi F : sauts hors de {{0, 1}} sur e, p <= 7, n < 200 : {pas}")
