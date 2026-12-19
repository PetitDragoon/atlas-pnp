"""CYC-0085, explorateur A : contrôles exacts des propositions 1 et 5 (n = 3, 4).

Proposition 1 : avec eta = loi de F + q, F ~ nu (uniforme sur E_j), q uniforme dans
H = formes homogènes de degrés 2 et 3, on a
   TV(nu, eta) = 1 - eta(E_j) = sum_c w_c (1 - |S_c|/|H|)   et   Delta <= TV(nu, eta).
Contrôle : TV(nu, eta) calculée directement sur les 2^N tables.

Proposition 5 : Psi(G, j) = G(x avec x_j remplacé par x_j + x_1), pour G dans E_{j-1}
ignorant x_1, sans direction double (G non invariante par e_a + e_b, 2 <= a < b),
x_j essentielle dans G, est injective à valeurs dans E_j privé de E_j(n-1).
Contrôle : injectivité, appartenance, et l'inégalité de comptage.
Usage : python3 -B verif_lemmes.py couts_n4.bin 4
"""
import sys
import array
from fractions import Fraction as Fr

path, n = sys.argv[1], int(sys.argv[2])
N = 1 << n
NF = 1 << N
C = array.array('b')
with open(path, 'rb') as fh:
    C.frombytes(fh.read())
Ssets = [S for S in range(N) if bin(S).count('1') in (2, 3)]
q = len(Ssets)
Q = 1 << q


def monome(S):
    t = 0
    for x in range(N):
        if x & S == S:
            t |= 1 << x
    return t


MON = [monome(S) for S in Ssets]
H = [0]
for h in MON:
    H = H + [u ^ h for u in H]
assert len(set(H)) == Q


def permuter(F, f):
    """table de x -> F(f(x))."""
    r = 0
    for x in range(N):
        if (F >> f(x)) & 1:
            r |= 1 << x
    return r


def ess(F, i):
    return permuter(F, lambda x: x & ~(1 << i)) != permuter(F, lambda x: x | (1 << i))


cmax = max(C)
for j in range(1, cmax + 1):
    E = [F for F in range(NF) if C[F] <= j]
    inE = bytearray(NF)
    for F in E:
        inE[F] = 1
    # eta exacte : eta(G) = #{F in E : G + F in H} / (|E| Q)
    eta = {}
    for F in E:
        for h in H:
            eta[F ^ h] = eta.get(F ^ h, 0) + 1
    tot = len(E) * Q
    tv = Fr(0)
    for G, c in eta.items():
        nu = Fr(1, len(E)) if inE[G] else Fr(0)
        tv += abs(nu - Fr(c, tot))
    tv /= 2
    etaE = Fr(sum(c for G, c in eta.items() if inE[G]), tot)
    assert tv == 1 - etaE
    # Delta exacte
    def prof(F):
        v = 0
        for k, S in enumerate(Ssets):
            s, sub = 0, S
            while True:
                s ^= (F >> sub) & 1
                if sub == 0:
                    break
                sub = (sub - 1) & S
            v |= s << k
        return v
    cnt = {}
    for F in E:
        y = prof(F)
        cnt[y] = cnt.get(y, 0) + 1
    delta = sum(abs(Fr(cnt.get(y, 0), len(E)) - Fr(1, Q)) for y in range(Q)) / 2
    assert delta <= tv
    # Proposition 5
    nb_img, somme = 0, 0
    imgs = set()
    if j >= 1:
        for G in range(NF):
            if C[G] > j - 1 or ess(G, 0):
                continue
            double = False
            for a in range(1, n):
                for b in range(a + 1, n):
                    m = (1 << a) | (1 << b)
                    if permuter(G, lambda x, m=m: x ^ m) == G:
                        double = True
            if double:
                continue
            for jj in range(1, n):
                if not ess(G, jj):
                    continue
                F = permuter(G, lambda x, jj=jj: x ^ (((x & 1)) << jj))
                assert inE[F] and ess(F, 0), (G, jj)
                assert F not in imgs
                imgs.add(F)
                somme += 1
    hors = sum(1 for F in E if ess(F, 0))
    assert somme <= hors
    print(f"n={n} j={j}: TV(nu, eta23) = {float(tv):.4f} = 1 - eta(E_j) [exact], Delta = {float(delta):.4f} <= TV ; "
          f"prop. 5 : {somme} images distinctes <= |E_j hors E_j(n-1)| = {hors}")
