"""CYC-0085, explorateur A : contrôles exacts aux petites longueurs (n = 3, 4).

Lit le tableau des coûts exacts C[F] produit par couts.py (CYC-0084, B),
modèle de CYC-0011. Calcule, pour chaque j, en arithmétique rationnelle :
  - |E_j|, rho = nu(x1 inessentielle), nu(une variable inessentielle) ;
  - Delta = TV(nu_pi, U_pi), kappa, et la borne par classes
    Delta <= 1 - E_nu[|E_j ∩ (F + H)| / 2^(p+t)]  (H = formes homogènes de degrés 2 et 3) ;
  - fragilité aux mintermes : E_x nu(F + e_x dans E_j) contre log2|E_j| / N ;
  - frontières des monômes h : nu(F + h hors de E_j), biais du caractère
    a_S et contrôle de l'identité  E chi = sum_{F in B_h} chi(F) / |E_j| ;
  - part de la sphère 1 - |E_{j-1}|/|E_j|.
Usage : python3 -B analyse_a.py couts_n4.bin 4
"""
import sys
import array
import itertools
import math
from fractions import Fraction as Fr


def charger(path, n):
    C = array.array('b')
    with open(path, 'rb') as fh:
        C.frombytes(fh.read())
    assert len(C) == 1 << (1 << n)
    return C


def anf_coeff(F, S, n):
    """a_S(F) = xor_{T subset S} F(1_T)."""
    s = 0
    idx = [i for i in range(n) if (S >> i) & 1]
    for r in range(len(idx) + 1):
        for T in itertools.combinations(idx, r):
            x = sum(1 << i for i in T)
            s ^= (F >> x) & 1
    return s


def monome(S, n):
    N = 1 << n
    t = 0
    for x in range(N):
        if x & S == S:
            t |= 1 << x
    return t


def main():
    path, n = sys.argv[1], int(sys.argv[2])
    C = charger(path, n)
    N = 1 << n
    NF = 1 << N
    cmax = max(C)
    Ssets = [S for S in range(N) if bin(S).count('1') in (2, 3)]
    q = len(Ssets)  # p + t
    mon = [monome(S, n) for S in Ssets]
    # profil : on le calcule par la transformée de Möbius (rapide)
    def profil(F):
        v = 0
        for k, S in enumerate(Ssets):
            # a_S = xor des F(x) pour x sous-ensemble de S
            s = 0
            sub = S
            while True:
                s ^= (F >> sub) & 1
                if sub == 0:
                    break
                sub = (sub - 1) & S
            v |= s << k
        return v
    # base H : espace engendré par les monômes de degrés 2 et 3
    # représentant de classe : réduire F modulo H via le profil
    # F + sum_{S: a_S(F)=1} x_S a un profil nul ; c'est un représentant canonique
    # (dans F + H, il est l'unique élément de profil nul).
    prof = array.array('l', [0]) * NF
    rep = array.array('q', [0]) * NF
    for F in range(NF):
        v = profil(F)
        prof[F] = v
        r = F
        k = 0
        w = v
        while w:
            if w & 1:
                r ^= mon[k]
            w >>= 1
            k += 1
        rep[F] = r
    ess_mask = []
    for F in range(NF):
        m = 0
        for i in range(n):
            # x_i essentielle ?
            for x in range(N):
                if not (x >> i) & 1:
                    if ((F >> x) & 1) != ((F >> (x | (1 << i))) & 1):
                        m |= 1 << i
                        break
        ess_mask.append(m)
    print(f"n = {n}, N = {N}, p + t = {q}, coût maximal = {cmax}")
    prev = None
    for j in range(cmax + 1):
        E = [F for F in range(NF) if C[F] <= j]
        sz = len(E)
        inE = bytearray(NF)
        for F in E:
            inE[F] = 1
        rho = Fr(sum(1 for F in E if not ess_mask[F] & 1), sz)
        nex = Fr(sum(1 for F in E if ess_mask[F] != (1 << n) - 1), sz)
        # loi du profil
        cnt = {}
        for F in E:
            cnt[prof[F]] = cnt.get(prof[F], 0) + 1
        Q = 1 << q
        tv = Fr(0)
        for y in range(Q):
            tv += abs(Fr(cnt.get(y, 0), sz) - Fr(1, Q))
        tv /= 2
        kappa = Fr(Q * min(cnt.get(y, 0) for y in range(Q)), sz)
        # classes modulo H
        cl = {}
        for F in E:
            cl[rep[F]] = cl.get(rep[F], 0) + 1
        borne = 1 - sum(Fr(c * c, sz * Q) for c in cl.values())
        pleines = sum(c for c in cl.values() if c == Q)
        # fragilité aux mintermes
        tot = 0
        for F in E:
            for x in range(N):
                tot += inE[F ^ (1 << x)]
        frag = Fr(tot, sz * N)
        isop = math.log2(sz) / N
        # monômes x1x2 et x1x2x3
        lignes = []
        for S in [3, 7]:
            if S >= N:
                continue
            h = monome(S, n)
            k = Ssets.index(S)
            B = [F for F in E if not inE[F ^ h]]
            chiE = Fr(sum(1 - 2 * ((prof[F] >> k) & 1) for F in E), sz)
            chiB = Fr(sum(1 - 2 * ((prof[F] >> k) & 1) for F in B), sz)
            assert chiE == chiB, (S, chiE, chiB)
            lignes.append(f"S={S:b}: nu(B_h)={float(Fr(len(B), sz)):.4f}, E chi={float(chiE):+.4f}")
        sph = 1 - Fr(prev, sz) if prev else Fr(1)
        print(f"j={j}: |E|={sz}, rho={float(rho):.4f}, nu(exist iness)={float(nex):.4f}, "
              f"Delta={float(tv):.4f}, kappa={kappa} ({float(kappa):.4f}), "
              f"borne classes={float(borne):.4f}, part classes pleines={float(Fr(pleines, sz)):.4f}, "
              f"frag minterme={float(frag):.4f} <= log2|E|/N={isop:.4f}, sphère={float(sph):.4f}")
        print("      " + " ; ".join(lignes) + "  [identité E chi = somme sur B_h vérifiée]")
        assert tv <= borne
        assert frag <= Fr(isop).limit_denominator(10**9) + Fr(1, 10**6)
        prev = sz


if __name__ == '__main__':
    main()
