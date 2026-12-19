"""CYC-0085, explorateur A : contrôle exhaustif du lemme d'élimination (n = 3, 4).

Lemme E (élimination d'une porte par restriction) : si x_1 est essentielle dans G,
alors C(G|x1=c) <= C(G) - 1 pour c = 0, 1, sauf si C(G) = 0 (G = x_1)
ou si G|x1=c est une négation de variable  non x_i  et C(G) = 1.
Conséquence E' : si F ignore x_1, C(F) >= 2, et h vérifie h|x1=0 = 0, h != 0
(par exemple h = x_S avec 1 dans S), alors C(F + h) >= C(F) + 1.
Usage : python3 -B elimination.py couts_n4.bin 4
"""
import sys
import array

path, n = sys.argv[1], int(sys.argv[2])
N = 1 << n
FULL = (1 << N) - 1
C = array.array('b')
with open(path, 'rb') as fh:
    C.frombytes(fh.read())

XS = []
for i in range(n):
    t = 0
    for x in range(N):
        if (x >> i) & 1:
            t |= 1 << x
    XS.append(t)
NEG = {x ^ FULL for x in XS}


def restr(G, i, c):
    """G avec x_i := c, vue comme fonction de n variables (ignore x_i)."""
    r = 0
    for x in range(N):
        y = (x | (1 << i)) if c else (x & ~(1 << i))
        if (G >> y) & 1:
            r |= 1 << x
    return r


def essentielle(G, i):
    return restr(G, i, 0) != restr(G, i, 1)


viol = 0
coins = 0
coins0 = 0
for G in range(1 << N):
    if not essentielle(G, 0):
        continue
    for c in (0, 1):
        R = restr(G, 0, c)
        if C[R] > C[G] - 1:
            if R in NEG and C[G] == 1:
                coins += 1
            elif C[G] == 0:
                coins0 += 1
            else:
                viol += 1
print(f"n={n} : lemme E, violations = {viol}, cas de coin (non x_i, C(G)=1) = {coins}, cas G = x_1 (C(G)=0) = {coins0}")

mon = {}
for S in range(1, N):
    if S & 1 and bin(S).count('1') >= 1:
        t = 0
        for x in range(N):
            if x & S == S:
                t |= 1 << x
        mon[S] = t
viol2 = 0
tests = 0
for F in range(1 << N):
    if essentielle(F, 0) or C[F] < 2:
        continue
    for S, h in mon.items():
        tests += 1
        if C[F ^ h] < C[F] + 1:
            viol2 += 1
print(f"n={n} : conséquence E' (h = x_S, 1 dans S), tests = {tests}, violations = {viol2}")
vals = sorted(set(C[F] for F in range(1 << N) if not essentielle(F, 0)))
print(f"n={n} : coûts atteints par les fonctions qui ignorent x_1 : {vals}")
