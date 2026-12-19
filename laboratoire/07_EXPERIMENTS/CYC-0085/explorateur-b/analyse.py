"""CYC-0084, explorateur B : contrôles des obligations O2 à O6 (et O1 en petit).

Lit les coûts exacts produits par couts.py (couts_n{n}.bin), puis :
  1. |E_j| exact ;
  2. coût k d'une modification de valeur (O3) : k_j et k = max_j k_j ;
  3. O4 : N|E_{j-k}| <= |E_j| log2|E_j| pour tout j et k = 1..n,
     et la forme renforcée |S|(2N - log2|S|) <= |T| log2|T| ;
     arêtes internes e(E_j) face à (1/2)|E_j| log2|E_j| ;
  4. O2 : isopérimétrie des arêtes, énumération exhaustive de tous les
     S de {0,1}^N pour N <= 4 (sans la condition |S| <= 2^(N-1)) ;
  5. courbe |E_{j-k}|/|E_j| ;
  6. O6 : log2|E_b| <= (2b+1) log2(n+b+2) + 4b ;
  7. O1 en petit : profil pi des coefficients ANF de degrés 2 et 3 ;
     theta_j = |E_{j-d}|/|E_j|, theta'_j = |E_{j-d} + P|/|E_j|,
     theta*_j = |{F in E_j : F + P inclus dans E_j}|/|E_j|,
     kappa_j = 2^(p+t) min_s nu_j(s) (meilleure constante de domination).
Usage : python3 analyse.py
"""
import array
import itertools
import math
from fractions import Fraction
from math import comb, log2


def charger(n):
    C = array.array('b')
    with open(f"couts_n{n}.bin", 'rb') as fh:
        C.frombytes(fh.read())
    assert len(C) == 1 << (1 << n)
    return C


def ligne(*xs):
    print(" | ".join(str(x) for x in xs))


def moebius(f, N):
    """Coefficients ANF (bit S = coefficient du monome x^S)."""
    a = [(f >> x) & 1 for x in range(N)]
    i = 1
    while i < N:
        for x in range(N):
            if x & i:
                a[x] ^= a[x ^ i]
        i <<= 1
    r = 0
    for x in range(N):
        if a[x]:
            r |= 1 << x
    return r


def etude(n):
    N = 1 << n
    C = charger(n)
    J = max(C)
    tailles = [sum(1 for c in C if c <= j) for j in range(J + 1)]
    E = lambda j: 0 if j < 0 else (tailles[j] if j <= J else 1 << N)
    print(f"\n===== n = {n}, N = {N}, cout maximal {J} =====")
    print("|E_j| :", {j: E(j) for j in range(J + 1)})

    # 2. coût d'une modification de valeur
    delta_max = 0
    kj = {}
    pire = {}
    for f in range(1 << N):
        cf = C[f]
        m = max(C[f ^ (1 << x)] for x in range(N))
        delta_max = max(delta_max, m - cf)
        # f est dans E_j pour j >= cf ; besoin m <= j + k
        for j in range(cf, J + 1):
            if m - j > kj.get(j, -99):
                kj[j] = m - j
                pire[j] = f
    k_mes = max(max(kj.values()), 0)
    print(f"O3 : max_F max_x C(F xor e_x) - C(F) = {delta_max} ; "
          f"k_j = {dict((j, max(v, 0)) for j, v in sorted(kj.items()))} ; "
          f"k mesure = {k_mes} ; borne prouvee k = n = {n}")

    # 3. O4 et arêtes internes
    print("O4 (k = n) : j | |E_(j-k)| | |E_j| | N|E_(j-k)| <= |E_j|log2|E_j| ? | "
          "rapport | borne log2|E_j|/N | borne renforcee")
    viol = []
    for k in range(1, n + 1):
        for j in range(0, J + k + 1):
            S, T = E(j - k), E(j)
            if S == 0:
                continue
            ok = N * S <= T * log2(T) + 1e-9
            ok2 = S * (2 * N - log2(S)) <= T * log2(T) + 1e-9
            if not ok or not ok2:
                viol.append((k, j, S, T, ok, ok2))
            if k == n:
                print(f"   {j} | {S} | {T} | {ok} | {S/T:.4f} | "
                      f"{log2(T)/N:.4f} | {log2(T)/(2*N-log2(S)):.4f}")
    print("   echecs pour k = 1..n (k, j, |S|, |T|, forme simple, forme renforcee) :", viol)

    print("Aretes internes : j | |E_j| | e(E_j) | (1/2)|E_j|log2|E_j| | ok")
    for j in range(J + 1):
        e = 0
        for f in range(1 << N):
            if C[f] <= j:
                for x in range(N):
                    g = f ^ (1 << x)
                    if g > f and C[g] <= j:
                        e += 1
        T = E(j)
        print(f"   {j} | {T} | {e} | {0.5*T*log2(T):.1f} | {e <= 0.5*T*log2(T)+1e-9}")

    # 6. O6
    print("O6 : b | log2|E_b| exact | (2b+1)log2(n+b+2)+4b")
    for b in range(J + 1):
        borne = (2 * b + 1) * log2(n + b + 2) + 4 * b
        print(f"   {b} | {log2(E(b)):.3f} | {borne:.3f} | {log2(E(b)) <= borne}")

    # 7. O1 en petit
    p, t = comb(n, 2), comb(n, 3)
    d = 2 * p + 3 * t
    mon = [x for x in range(N) if bin(x).count('1') in (2, 3)]
    assert len(mon) == p + t
    idx = {x: i for i, x in enumerate(mon)}
    prof = array.array('l', [0]) * (1 << N)
    for f in range(1 << N):
        a = moebius(f, N)
        s = 0
        for x in mon:
            if (a >> x) & 1:
                s |= 1 << idx[x]
        prof[f] = s
    # espace P des polynomes de monomes de degre 2 et 3 (tables)
    Ptab = []
    for bits in range(1 << (p + t)):
        h = 0
        for i, x in enumerate(mon):
            if (bits >> i) & 1:
                # table du monome x^S
                h ^= sum(1 << y for y in range(N) if y & x == x)
        Ptab.append(h)
    print(f"O1 en petit : p={p}, t={t}, d={d}, |P|=2^{p+t}")
    print("   j | |E_j| | theta_j | theta'_j | theta*_j | kappa_j | nb profils atteints")
    for j in range(J + 1):
        T = E(j)
        cnt = {}
        for f in range(1 << N):
            if C[f] <= j:
                cnt[prof[f]] = cnt.get(prof[f], 0) + 1
        mn = min(cnt.get(s, 0) for s in range(1 << (p + t)))
        kappa = Fraction(mn * (1 << (p + t)), T)
        theta = Fraction(E(j - d), T)
        # theta' : |E_{j-d} + P|
        Sd = set()
        if j - d >= 0:
            for f in range(1 << N):
                if C[f] <= j - d:
                    for h in Ptab:
                        Sd.add(f ^ h)
        thetap = Fraction(len(Sd), T)
        # theta* : F avec F + P inclus dans E_j
        nst = 0
        for f in range(1 << N):
            if C[f] <= j and all(C[f ^ h] <= j for h in Ptab):
                nst += 1
        thetas = Fraction(nst, T)
        print(f"   {j} | {T} | {theta} | {thetap} | {thetas} | {kappa} ({float(kappa):.4f}) | "
              f"{len(cnt)}/{1 << (p+t)}")
    # même chose avec un d mesuré : plus petit d' tel que E_{j-d'} + P inclus dans E_j pour tout j
    dmes = 0
    for f in range(1 << N):
        cf = C[f]
        dmes = max(dmes, max(C[f ^ h] for h in Ptab) - cf)
    print(f"   cout mesure d'une translation par P : max_F max_H C(F+H)-C(F) = {dmes} (d = {d})")
    return tailles, k_mes


def iso_exhaustif():
    print("\n===== O2 : |dS| >= |S|(N - log2|S|) pour tout S de {0,1}^N, N <= 4 =====")
    for N in range(1, 5):
        V = 1 << N
        pires = None
        nb = 0
        egal = 0
        for S in range(1, 1 << V):
            s = bin(S).count('1')
            bd = 0
            for i in range(N):
                for v in range(V):
                    if (S >> v) & 1 and not (S >> (v ^ (1 << i))) & 1:
                        bd += 1
            borne = s * (N - log2(s))
            marge = bd - borne
            nb += 1
            if abs(marge) < 1e-9:
                egal += 1
            if pires is None or marge < pires[0]:
                pires = (marge, S, s, bd)
        print(f"   N={N} : {nb} ensembles non vides, marge minimale {pires[0]:.4f}, "
              f"cas d'egalite {egal}, aucune violation : {pires[0] > -1e-9}")


def parametres(c, beta, n):
    """a = floor(2^(beta n)/(c n)) exact pour beta, c rationnels (Fraction)."""
    beta = Fraction(beta)
    c = Fraction(c)
    P, Q = beta.numerator, beta.denominator
    # a = max entier avec (a c n)^Q <= 2^(P n)
    lo, hi = 0, 1
    while (hi * c * n) ** Q <= 2 ** (P * n):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if (mid * c * n) ** Q <= 2 ** (P * n):
            lo = mid
        else:
            hi = mid
    a = lo
    m = a - n - 1
    p = comb(n, 2)
    d = 2 * p + 3 * comb(n, 3)
    assert d == n * p
    return a, m, p, d


def log2_majorants(c, beta, n):
    a, m, p, d = parametres(c, beta, n)
    N = 2 ** n
    L = (2 * m + 1) * log2(a + 1) + 4 * m
    if m < d:
        return None
    simple = p * (log2(L) - n)                       # (L/N)^p
    renf = p * (log2(L) - log2(2 * N - L)) if L < N else None   # (L/(2N-L))^p
    # Harper sommets : r* = min r avec r log2(N/r) > L ; theta <= N/(N-2r*) prod_{i=r*+1}^{r*+p-1} (i+1)/(N-i)
    lo, hi = 1, int(L) + 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * (n - log2(mid)) > L:
            hi = mid
        else:
            lo = mid
    r = hi
    if 2 * (r + p) < N:
        harper = log2(N / (N - 2 * r)) + sum(log2(i + 1) - log2(N - i) for i in range(r + 1, r + p))
    else:
        harper = float('nan')
    t = comb(n, 3)
    Lp = L - math.lgamma(m + 1) / math.log(2)
    fact = p * (log2(Lp) - log2(2 * N - Lp))
    return dict(n=n, a=a, m=m, d=d, p=p, t=t, L=L, simple=simple, renf=renf, harper=harper, r=r,
                fact=fact)


def asymptotique():
    print("\n===== O5-O7 : premier n et majorants de log2 theta_n =====")
    for c, beta in [(1, Fraction(1, 4)), (1, Fraction(1, 2)), (1, Fraction(3, 4)),
                    (1, Fraction(9, 10)), (1, Fraction(99, 100)), (100, Fraction(1, 4)), (1000, Fraction(1, 2)),
                    (2, Fraction(1, 4))]:
        prem = None
        for n in range(2, 4000):
            a, m, p, d = parametres(c, beta, n)
            def ok_(n2):
                a2, m2, p2, d2 = parametres(c, beta, n2)
                L2 = (2 * m2 + 1) * log2(a2 + 1) + 4 * m2
                return m2 >= d2 and L2 <= 2 ** n2 - 1
            if m >= d and ok_(n):
                # vérifier que les deux conditions persistent sur une fenêtre
                if all(ok_(n2) for n2 in range(n, n + 30)):
                    prem = n
                    break
        if prem is None:
            print(f"   c={c}, beta={beta} : pas de n <= 4000 avec m >= d")
            continue
        r = log2_majorants(c, beta, prem)
        print(f"   c={c}, beta={beta} : premier n avec m>=d et L<=N-1 : {prem} (a={r['a']}, m={r['m']}, d={r['d']}); "
              f"L={r['L']:.4g}, L<=N-1 : {r['L'] <= 2**prem - 1}")
        for n in [prem, prem + 10, prem + 50, 2 * prem]:
            r = log2_majorants(c, beta, n)
            asym = -r['p'] * ((1 - float(beta)) * n - log2(2 * float(beta) / c))
            print(f"      n={n}: log2 theta <= {r['simple']:.6g} (L/N)^p ; "
                  f"{(r['renf'] if r['renf'] is not None else float('nan')):.6g} (L/(2N-L))^p ; {r['fact']:.6g} (L'/(2N-L'))^p avec m! ; {r['harper']:.6g} Harper ; "
                  f"forme asymptotique -p[(1-b)n - log2(2b/c)] = {asym:.6g} ; "
                  f"log2 theta' <= p+t+min = {r['p']+r['t']+min(r['simple'], r['harper'] if r['harper']==r['harper'] else 0):.6g}")
    beta_un()
    # précédent : n = 102 pour (1, 1/4)
    for n in (101, 102, 103):
        a, m, p, d = parametres(1, Fraction(1, 4), n)
        print(f"   (1,1/4) n={n}: a={a}, m={m}, d={d}, m>=d : {m >= d}")


def beta_un():
    """beta = 1 : comptage raffine par m! (portes etiquetees a fonctions deux a deux distinctes)."""
    print("   beta = 1 : L = (2m+1)log2(n+m+2)+4m, L' = L - log2(m!) ; borne (L'/N)^p si L' < N")
    for c in (1, Fraction(3, 2), 2, 3):
        prem = None
        for n in range(4, 400):
            a, m, p, d = parametres(c, 1, n)
            N = 2 ** n
            if m < 1:
                continue
            L = (2 * m + 1) * log2(n + m + 2) + 4 * m
            Lp = L - math.lgamma(m + 1) / math.log(2)
            if m >= d and Lp < N:
                if prem is None:
                    prem = n
                if n in (prem, prem + 10, 64, 100, 200):
                    print(f"      c={c} n={n}: m={m} d={d} L/N={L/N:.4f} L'/N={Lp/N:.4f} "
                          f"log2 theta <= {p*log2(Lp/N):.6g} ; renforcee {p*(log2(Lp)-log2(2*N-Lp)):.6g}")
            elif prem is not None and n < prem + 30:
                print(f"      c={c} n={n}: condition perdue (m>=d {m>=d}, L'/N={Lp/N:.4f})")
        print(f"      c={c} : premier n avec m>=d et L'<N : {prem}")


if __name__ == '__main__':
    for n in (2, 3, 4):
        etude(n)
    iso_exhaustif()
    asymptotique()
