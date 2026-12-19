"""CYC-0098 · expérimentateur · la loi F de C face à toutes les bornes démontrées, pour n <= NMAX.

On travaille avec e = D/2 (D_p(n) = 2 e_p(n)).
Loi F (conjecture de C) : e_p(n) = 1 + max{ sum_j c_j p^j : 0 <= c_j <= p-1, sum_j c_j (2 p^j - 1) <= n }.

Bornes démontrées utilisées (chacune avec sa source) :
  minorants de e :
    (m1) e = n + 1 si n < p                       [E1 de A, théorème 2 de B, § 3 de C]
    (m2) e >= p si n >= p - 1                      [monotonie + m1]
    (m3) e >= ceil((n + 2)/4)                      [Galesi et al. 2023, th. 3.5, cité : D >= n/2 + 1]
    (m4) valeurs exactes de la table n <= 6, e_2(7) >= 5 (témoin de C, contrôlé ici)
    (m5) borne par blocs de C : e(n1 + n2) >= N_p(e(n1), e(n2)), appliquée récursivement
         aux minorants (N_p est croissante en ses deux arguments)
    + monotonie : e(n) >= e(n') pour n' <= n
  majorants de e :
    (M1) e <= n + 1                                 [certificat déterminantiel]
    (M2) e <= n si p | n                            [Cayley–Hamilton, B et C]
    (M3) e <= tete_p(n + 1) si n + 1 >= p n'est pas de la forme m p^T   [théorème B de A]
    (M4) valeurs exactes de la table n <= 6, e_5(7) = 5 (A), e_2(7) <= 5 (certificat d27 de l'expérimentateur)
    + monotonie : e(n) <= e(n') pour n' >= n
Deux versions du minorant par blocs :
  « C3 » : comme C l'écrit, avec e(n_i) pris pour n_i + 1 lignes. Or le morphisme X -> [X_1 | X_2]
           exige que les deux facteurs aient le MÊME nombre de lignes m = n_1 + n_2 + 1 ; e(n_i, m) est
           décroissant en m. Cette version suppose donc la conjecture C3 (indépendance en m).
  « stricte » : minorants de e(n, m) pour chaque m, n'utilisant que des faits valables à m lignes :
           (m1), (m2) pour tout m (témoins indépendants de m : E1 de A, corollaire 2.2 de B) ;
           (m3) et la table à m = n + 1 seulement ; témoins de A vérifiés ici pour m > n + 1 :
           e_2(4, 8) >= 4 et e_3(5, 10) >= 4 ; témoin de C : e_2(7, 8) >= 5 ;
           monotonies : e(n, m) >= e(n', m) pour n' <= n, e(n, m) >= e(n - 1, m - 1),
           et e(n, m) >= e(n, m') pour m' >= m ;
           blocs : e(n_1 + n_2, m) >= N_p(e(n_1, m), e(n_2, m)) pour m >= n_1 + n_2 + 1.
Usage : python3 -I loiF.py [NMAX]
"""
import json
import sys
from math import comb


def loi_F(p, n):
    # énumère les vecteurs (c_j) avec sum c_j (2p^j - 1) <= n
    tailles = []
    j = 0
    while 2 * p ** j - 1 <= n:
        tailles.append(j)
        j += 1
    best = 0

    def rec(idx, reste, val):
        nonlocal best
        if idx < 0:
            best = max(best, val)
            return
        j = tailles[idx]
        t = 2 * p ** j - 1
        for c in range(min(p - 1, reste // t), -1, -1):
            rec(idx - 1, reste - c * t, val + c * p ** j)

    rec(len(tailles) - 1, n, 0)
    return 1 + best


def N_p(p, a, b):
    best = -1
    for k in range(a + b - 1):
        for i in range(0, min(a - 1, k) + 1):
            if k - i <= b - 1 and comb(k, i) % p:
                best = max(best, k)
    return best + 1


def tete(p, N):
    T = 0
    while p ** (T + 1) <= N:
        T += 1
    m = N // p ** T
    return m * p ** T, N - m * p ** T, T


TABLE = {  # D_p(n) exact, n = 2..6
    2: {2: 4, 3: 6, 4: 8, 5: 8, 6: 8},
    3: {2: 6, 3: 6, 4: 6, 5: 8, 6: 10},
    5: {2: 6, 3: 8, 4: 10, 5: 10, 6: 10},
    7: {2: 6, 3: 8, 4: 10, 5: 12, 6: 14},
}


TEMOINS_M = {  # (p, n, m) -> e minorant, témoins vérifiés à m lignes (m > n + 1), puis vers le bas en m
    (2, 4, 8): 4, (3, 5, 10): 4,
}


def minorant_strict(p, NMAX):
    M = NMAX + 1
    lo = {}
    for m in range(2, M + 1):
        for n in range(1, m):
            l = [p] if n >= p - 1 else []
            if n < p:
                l.append(n + 1)
            if m == n + 1:
                l.append(-(-(n + 2) // 4))
                if n in TABLE[p]:
                    l.append(TABLE[p][n] // 2)
                if p == 2 and n == 7:
                    l.append(5)
            for (q, nn, mm), v in TEMOINS_M.items():
                if q == p and nn == n and n + 1 <= m <= mm:
                    l.append(v)
            lo[(n, m)] = max(l) if l else 1
    change = True
    while change:
        change = False
        for m in range(2, M + 1):
            for n in range(1, m):
                v = lo[(n, m)]
                if n >= 2:
                    v = max(v, lo[(n - 1, m)])          # X -> [X | 0] (C, § 2 d)
                    v = max(v, lo[(n - 1, m - 1)])      # XY = diag(X'Y', 1) (A, E2 ; B, lemme 0.4)
                if m + 1 <= M:
                    v = max(v, lo[(n, m + 1)])
                for n1 in range(1, n // 2 + 1):
                    v = max(v, N_p(p, lo[(n1, m)], lo[(n - n1, m)]))
                if v > lo[(n, m)]:
                    lo[(n, m)] = v
                    change = True
    return {n: lo[(n, n + 1)] for n in range(1, NMAX + 1)}


def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    rapport = {}
    for p in (2, 3, 5, 7):
        lo = {}
        hi = {}
        for n in range(1, NMAX + 1):
            l = []
            if n < p:
                l.append(n + 1)
            if n >= p - 1:
                l.append(p)
            l.append(-(-(n + 2) // 4))
            if n in TABLE[p]:
                l.append(TABLE[p][n] // 2)
            if p == 2 and n == 7:
                l.append(5)
            lo[n] = max(l)
            h = [n + 1]
            if n % p == 0:
                h.append(n)
            N = n + 1
            if N >= p:
                K, c, T = tete(p, N)
                if c >= 1 and T >= 1:
                    h.append(K)
            if n in TABLE[p]:
                h.append(TABLE[p][n] // 2)
            if p == 5 and n == 7:
                h.append(5)
            if p == 2 and n == 7:
                h.append(5)   # D_2(7) <= 10 : certificat de l'expérimentateur (d27/), vérifié sans le groupe
            hi[n] = min(h)
        # borne par blocs, itérée jusqu'au point fixe, avec la monotonie
        change = True
        while change:
            change = False
            for n in range(2, NMAX + 1):
                v = lo[n - 1]
                for n1 in range(1, n // 2 + 1):
                    v = max(v, N_p(p, lo[n1], lo[n - n1]))
                if v > lo[n]:
                    lo[n] = v
                    change = True
        for n in range(NMAX - 1, 0, -1):
            hi[n] = min(hi[n], hi[n + 1])
        strict = minorant_strict(p, NMAX)
        viol_strict = [(n, strict[n], loi_F(p, n), hi[n]) for n in range(1, NMAX + 1)
                       if not (strict[n] <= loi_F(p, n) <= hi[n])]
        viol = []
        egal_table = []
        F = {n: loi_F(p, n) for n in range(1, NMAX + 1)}
        for n in range(1, NMAX + 1):
            if not (lo[n] <= F[n] <= hi[n]):
                viol.append((n, lo[n], F[n], hi[n]))
            if n in TABLE[p]:
                egal_table.append(F[n] * 2 == TABLE[p][n])
        mono = all(F[n] <= F[n + 1] for n in range(1, NMAX))
        saut = max(F[n + 1] - F[n] for n in range(1, NMAX))
        if lo[NMAX] > hi[NMAX]:
            viol.append(("incohérence des bornes", NMAX))
        rapport[p] = dict(violations_version_C3=viol, violations_version_stricte=viol_strict,
                          cases_exactes_strictes=[n for n in range(1, NMAX + 1) if strict[n] == hi[n]],
                          extrait_strict={n: (2 * strict[n], 2 * loi_F(p, n), 2 * hi[n]) for n in range(1, 21)}, table_reproduite=all(egal_table) and len(egal_table) == 5,
                          F_croissante=mono, saut_max_de_e=saut,
                          ecart_max_hi_lo=max(hi[n] - lo[n] for n in range(1, NMAX + 1)),
                          cases_exactes=[n for n in range(1, NMAX + 1) if lo[n] == hi[n]],
                          extrait={n: (2 * lo[n], 2 * F[n], 2 * hi[n]) for n in range(1, 21)})
    print(json.dumps(rapport, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
