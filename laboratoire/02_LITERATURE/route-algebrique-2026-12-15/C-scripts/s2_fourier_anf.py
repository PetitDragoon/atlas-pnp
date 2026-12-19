"""Explorateur C - mesures sur la representation multilineaire et de Fourier.

Pour chaque fonction : degre reel et nombre de monomes du representant
multilineaire sur Z (transformee de Moebius), degre et nombre de monomes de la
forme normale algebrique sur F2, norme L1 de Fourier de (-1)^f.
Lancer : python3 -I s2_fourier_anf.py
"""
import random

def mobius_Z(t, n):
    a = t[:]
    for i in range(n):
        for x in range(2**n):
            if x >> i & 1:
                a[x] -= a[x ^ (1 << i)]
    return a

def walsh(t, n):
    a = [1 - 2 * v for v in t]
    for i in range(n):
        for x in range(2**n):
            if not x >> i & 1:
                u, w = a[x], a[x | 1 << i]
                a[x], a[x | 1 << i] = u + w, u - w
    return a  # 2^n * coefficients

def funcs(n):
    k = n // 2
    b = lambda x, i: (x >> i) & 1
    rnd = random.Random(1)
    return {
        'PAR': [bin(x).count('1') % 2 for x in range(2**n)],
        'IP': [sum(b(x, i) * b(x, k + i) for i in range(k)) % 2 for x in range(2**n)],
        'DISJ': [int(all(not (b(x, i) and b(x, k + i)) for i in range(k))) for x in range(2**n)],
        'EQ': [int(all(b(x, i) == b(x, k + i) for i in range(k))) for x in range(2**n)],
        'MAJ': [int(bin(x).count('1') > n // 2) for x in range(2**n)],
        'CYC2CNF': [int(all(b(x, i) or b(x, (i + 1) % n) for i in range(n))) for x in range(2**n)],
        'RAND': [rnd.randrange(2) for _ in range(2**n)],
    }

for n in (8, 12, 16):
    print(f"n = {n}")
    for name, t in funcs(n).items():
        z = mobius_Z(t, n)
        nzZ = [x for x in range(2**n) if z[x] != 0]
        degZ = max((bin(x).count('1') for x in nzZ), default=0)
        f2 = [v % 2 for v in z]  # Moebius sur Z reduit mod 2 = ANF sur F2
        nz2 = [x for x in range(2**n) if f2[x]]
        deg2 = max((bin(x).count('1') for x in nz2), default=0)
        w = walsh(t, n)
        L1 = sum(abs(v) for v in w) / 2**n
        print(f"  {name:8s} degR={degZ:2d} monomesZ={len(nzZ):6d}  degF2={deg2:2d} monomesF2={len(nz2):6d}  L1Fourier={L1:10.2f}  log2 L1={__import__('math').log2(L1):6.2f}")
