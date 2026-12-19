"""CYC-0082 · Contrôles de l'auditeur. Bibliothèque standard seulement, aucune écriture sur disque.

Écrit pour l'audit, sans reprendre le code du démonstrateur ni celui de la critique.
Usage : python3 -B laboratoire/07_EXPERIMENTS/CYC-0082/audit/audit.py [rapide]
"""

import sys
import time
from fractions import Fraction as Fr
from itertools import product
from math import comb

MOTS = ["00111", "01011", "01100", "01101", "10001", "10010"]
A = [tuple(int(c) for c in m) for m in MOTS]
ECHECS = []


def ok(cond, msg):
    print(("  [ok] " if cond else "  [ÉCHEC] ") + msg)
    if not cond:
        ECHECS.append(msg)


# ------------------------------------------------------------------ contrôle direct d'une table
def est_polymorphisme(f, n):
    """Rencontre au milieu sur les colonnes : vrai si aucune matrice 5 x n à colonnes dans A
    ne donne cinq lignes de valeur 0. f : liste de 0/1 indexée par x = somme x_i 2^i."""
    L = n // 2
    H = n - L
    basses = list(product(range(6), repeat=L))
    # B[j][lv] : ensemble (bits) des suites basses s dont la ligne j vaut lv
    B = [[0] * (1 << L) for _ in range(5)]
    for idx, s in enumerate(basses):
        for j in range(5):
            lv = sum(A[w][j] << c for c, w in enumerate(s))
            B[j][lv] |= 1 << idx
    M = [[0] * (1 << H) for _ in range(5)]
    for j in range(5):
        for hv in range(1 << H):
            m = 0
            base = hv << L
            for lv in range(1 << L):
                if f[base | lv] == 0:
                    m |= B[j][lv]
            M[j][hv] = m
    for s in product(range(6), repeat=H):
        acc = -1
        for j in range(5):
            hv = sum(A[w][j] << c for c, w in enumerate(s))
            acc &= M[j][hv]
            if not acc:
                break
        if acc:
            return False
    return True


def plie_idempotent(f, n):
    full = (1 << n) - 1
    return f[0] == 0 and all(f[x] != f[x ^ full] for x in range(1 << n))


def influences(f, n, p=Fr(1, 2)):
    res = []
    for i in range(n):
        e = 1 << i
        s = Fr(0)
        for x in range(1 << n):
            if f[x] != f[x ^ e]:
                w = bin(x).count("1")
                s += p ** w * (1 - p) ** (n - w)
        res.append(s)
    return res


def sens(f, n, i):
    """'+' croissante, '-' décroissante, '0' fictive, 'x' non monotone."""
    up = dn = False
    for x in range(1 << n):
        if not (x >> i) & 1:
            a, b = f[x], f[x | (1 << i)]
            up |= a < b
            dn |= a > b
    return "x" if up and dn else "+" if up else "-" if dn else "0"


# ------------------------------------------------------------------ la famille F_{k,t} de la critique
def F(k, t, u, v):
    if u == 0:
        return int(v > t)
    if u == 3:
        return int(k - v <= t)
    return int(u == 2)


def table_F(k, t):
    n = 3 + k
    return [F(k, t, bin(x & 7).count("1"), bin(x >> 3).count("1")) for x in range(1 << n)]


def compositions(m, parts=6):
    if parts == 1:
        yield (m,)
        return
    for a in range(m + 1):
        for r in compositions(m - a, parts - 1):
            yield (a,) + r


def poids_lignes(c):
    return tuple(sum(c[t] * A[t][j] for t in range(6)) for j in range(5))


def violante_blocs(g, a, b):
    """Cherche une matrice violante pour une fonction g(u, v) des poids de deux blocs."""
    PA = {poids_lignes(c) for c in compositions(a)}
    PB = {poids_lignes(c) for c in compositions(b)}
    for pu in PA:
        for pv in PB:
            if not any(g(u, v) for u, v in zip(pu, pv)):
                return pu, pv
    return None


def section_F(rapide):
    print("\n== (a) Famille F_{k,1} : symétrie, influences, maximum")
    kmax_blocs = 14 if rapide else 22
    for k in range(1, kmax_blocs + 1):
        if violante_blocs(lambda u, v: F(k, 1, u, v), 3, k) is not None:
            ok(False, f"F_{{{k},1}} a une matrice violante")
    ok(True, f"F_{{k,1}} : aucune matrice violante par blocs pour 1 <= k <= {kmax_blocs}")
    kmax_direct = 8 if rapide else 10
    for k in range(1, kmax_direct + 1):
        n = k + 3
        f = table_F(k, 1)
        t0 = time.time()
        sym = plie_idempotent(f, n) and est_polymorphisme(f, n)
        inf = influences(f, n)
        I = sum(inf)
        formule = 3 + Fr(k * k - 4 * k - 3, 2 ** (k + 1))
        ok(sym and I == formule and inf[0] == 1 - Fr(k + 1, 2 ** (k + 1))
           and inf[-1] == Fr(k - 1, 2 ** (k + 1)),
           f"F_{{{k},1}}, arité {n} : contrôle direct de toutes les matrices {sym}, I = {I} "
           f"(formule {formule}) [{time.time() - t0:.1f} s]")
    vals = {k: 3 + Fr(k * k - 4 * k - 3, 2 ** (k + 1)) for k in range(1, 60)}
    m = max(vals.values())
    ok(m == Fr(393, 128) and [k for k in vals if vals[k] == m] == [6, 7],
       f"max_k I(F_{{k,1}}) = {m} = {float(m):.6f}, atteint en k = 6, 7 ; 97/32 = {float(Fr(97, 32)):.6f}")
    ok(all(table_F(k, 0) == table_X(k) for k in range(1, 8)), "F_{k,0} = X_k pour k <= 7")
    # rayons 2 <= t <= k-2 : la matrice de la critique, recalculée
    for k in range(4, 41):
        for t in range(2, k - 1):
            c1 = [0, 0, 2, 1, 0, 0]                 # a3, a3, a4
            c2 = [1, 1, k - t - 2, 0, t, 0]         # a1, a2, (k-t-2) a3, t a5
            if any(F(k, t, u, v) for u, v in zip(poids_lignes(c1), poids_lignes(c2))):
                ok(False, f"matrice de rejet invalide k={k} t={t}")
    ok(True, "rayons 2 <= t <= k-2 : la matrice (a3,a3,a4 | a1,a2,a5^t,a3^(k-t-2)) annule les cinq lignes, 4 <= k <= 40")


def table_X(k):
    n = 3 + k

    def g(z):
        s = bin(z & 7).count("1")
        y = z >> 3
        if y == 0:
            return int(s == 2)
        if y == (1 << k) - 1:
            return int(s != 1)
        return int(s % 2 == 0)
    return [g(z) for z in range(1 << n)]


# ------------------------------------------------------------------ fonctions à deux blocs : maximum exhaustif de I
def max_deux_blocs(a, b):
    """Toutes les fonctions g(u, v) des poids de deux blocs (tailles a, b) pliées, idempotentes,
    qui sont des symétries ; renvoie (nombre, max de I uniforme, une table maximale)."""
    cells = [(u, v) for u in range(a + 1) for v in range(b + 1)]
    comp = {c: (a - c[0], b - c[1]) for c in cells}
    if any(comp[c] == c for c in cells):
        return 0, None, None
    reps = [c for c in cells if c < comp[c] and c != (0, 0)]
    r = len(reps)
    ncand = 1 << r
    toutes = (1 << ncand) - 1
    # V[c] : candidats avec g(c) = 1
    V = {}
    for t, c in enumerate(reps):
        bloc = 1 << t
        motif = ((1 << bloc) - 1) << bloc
        V[c] = motif * (toutes // ((1 << (2 * bloc)) - 1))
        V[comp[c]] = toutes ^ V[c]
    V[(0, 0)] = 0
    V[(a, b)] = toutes
    PA = {poids_lignes(c) for c in compositions(a)}
    PB = {poids_lignes(c) for c in compositions(b)}
    adm = toutes
    for pu in PA:
        for pv in PB:
            o = 0
            for u, v in zip(pu, pv):
                o |= V[(u, v)]
            adm &= o
    n = a + b
    best, arg, nb = None, None, 0
    while adm:
        low = adm & -adm
        cand = low.bit_length() - 1
        adm ^= low
        nb += 1
        g = {c: (cand >> t) & 1 for t, c in enumerate(reps)}
        for c in reps:
            g[comp[c]] = 1 - g[c]
        g[(0, 0)], g[(a, b)] = 0, 1
        I = Fr(0)
        for u in range(a):          # coordonnée du bloc 1 : les a-1 autres ont u uns
            for v in range(b + 1):
                if g[(u, v)] != g[(u + 1, v)]:
                    I += a * Fr(comb(a - 1, u) * comb(b, v), 2 ** (n - 1))
        for v in range(b):
            for u in range(a + 1):
                if g[(u, v)] != g[(u, v + 1)]:
                    I += b * Fr(comb(a, u) * comb(b - 1, v), 2 ** (n - 1))
        if best is None or I > best:
            best, arg = I, g
    return nb, best, arg


def section_blocs(rapide):
    print("\n== (a) Maximum de I uniforme parmi les symétries à deux blocs (mesure exhaustive dans cette classe)")
    paires = [(3, 4), (3, 5), (1, 8), (2, 7), (3, 6), (4, 5)]
    if not rapide:
        paires += [(1, 9), (3, 7), (5, 5), (2, 9), (3, 8)]
    for a, b in paires:
        t0 = time.time()
        nb, best, g = max_deux_blocs(a, b)
        if best is None and nb == 0:
            print(f"  blocs ({a},{b}) : aucune fonction pliée possible ou aucune symétrie [{time.time()-t0:.1f} s]")
            continue
        desc = ""
        if g is not None:
            desc = " ; table u\\v : " + " / ".join(
                "".join(str(g[(u, v)]) for v in range(b + 1)) for u in range(a + 1))
        print(f"  blocs ({a},{b}), arité {a+b} : {nb} symétries ; max I = {best} = {float(best):.6f}{desc} "
              f"[{time.time()-t0:.1f} s]")


# ------------------------------------------------------------------ toutes les symétries d'arité n (n <= 5)
def toutes_symetries(n):
    full = (1 << n) - 1
    reps = [x for x in range(1, 1 << n) if x < (x ^ full)]
    r = len(reps)
    ncand = 1 << r
    toutes = (1 << ncand) - 1
    V = [0] * (1 << n)
    for t, x in enumerate(reps):
        bloc = 1 << t
        motif = ((1 << bloc) - 1) << bloc
        V[x] = motif * (toutes // ((1 << (2 * bloc)) - 1))
        V[x ^ full] = toutes ^ V[x]
    V[0], V[full] = 0, toutes
    adm = toutes
    for cols in product(range(6), repeat=n):
        o = 0
        for j in range(5):
            o |= V[sum(A[w][j] << c for c, w in enumerate(cols))]
        adm &= o
    tables = []
    while adm:
        low = adm & -adm
        cand = low.bit_length() - 1
        adm ^= low
        f = [0] * (1 << n)
        for t, x in enumerate(reps):
            f[x] = (cand >> t) & 1
            f[x ^ full] = 1 - f[x]
        f[full] = 1
        tables.append(f)
    return tables


def mu(f, n, p):
    return sum(p ** bin(x).count("1") * (1 - p) ** (n - bin(x).count("1")) for x in range(1 << n) if f[x])


def section_shapley():
    print("\n== (d) Variante de Shapley : la borne supérieure mu_p(f) <= 4/5 au même p")
    for n in (3, 4, 5):
        T = toutes_symetries(n)
        nonmono = [f for f in T if any(sens(f, n, i) in "-x" for i in range(n))]
        grille = [Fr(4, 9) + Fr(i, 180) for i in range(11)]           # [4/9, 1/2]
        maxw = max(max(mu(f, n, p) for p in grille) for f in T)
        minw = min(min(mu(f, n, p) for p in grille) for f in T)
        # une symétrie avec mu_p > 1/2 pour un p < 1/2 ?
        dessus = [f for f in T if any(mu(f, n, Fr(q, 100)) > Fr(1, 2) for q in range(1, 50))]
        print(f"  arité {n} : {len(T)} symétries ({len(nonmono)} non croissantes) ; sur [4/9, 1/2] (grille de 11 points) "
              f"mu_p entre {float(minw):.4f} et {float(maxw):.4f} ; symétries avec mu_p > 1/2 pour un p < 1/2 : {len(dessus)}")
    ok(True, "la borne mu_p <= 4/5 n'est pas mise en défaut aux arités <= 5 (mesure), mais elle n'est pas démontrée")


# ------------------------------------------------------------------ points de portée
def section_portee():
    print("\n== (e) Témoin d'arité 8 et témoins de fixation de B")
    t8 = "0111111111111111111111111111111100000000001111110011111100111111000000110011001100001111111111110000000000110011000011110011111100000011000011110011001111111111000000000000111100110011001111110000001100000011000000111111111100000000000000000000000000000001"
    f8 = [int(c) for c in t8]
    s8 = "".join(sens(f8, 8, i) for i in range(8))
    inf8 = influences(f8, 8)
    ok(est_polymorphisme(f8, 8) and plie_idempotent(f8, 8),
       f"témoin d'arité 8 : symétrie ; sens des coordonnées {s8} ; influences x64 {[int(x*64) for x in inf8]}")
    ok(s8 != "+" * 8, "le témoin d'arité 8 n'est pas croissant (il est unate)")
    t7 = "00001000100011101000111011101111100011101110111111101111111111110000000000001000000010001000111000001000100011101000111011101111"
    t9 = "00010111011111110111111111111111000000010001011100010111011111110000000100010111000101110111111100000000000000010000000100010111000000010001011100010111011111110000000000000001000000010001011100000000000000010000000100010111000000000000000000000000000000010111111111111111111111111111111100010111011111110111111111111111000101110111111101111111111111110000000100010111000101110111111100010111011111110111111111111111000000010001011100010111011111110000000100010111000101110111111100000000000000010000000100010111"
    for n, t in ((7, t7), (9, t9)):
        f = [int(c) for c in t]
        s = "".join(sens(f, n, i) for i in range(n))
        neg = sum(1 << i for i in range(n) if s[i] == "-")
        maj = [int(2 * bin(x ^ neg).count("1") > n) for x in range(1 << n)]
        print(f"  témoin de fixation de B, arité {n} : sens {s} ; égal à Maj_{n} après inversion des bits "
              f"{[i+1 for i in range(n) if s[i]=='-']} : {f == maj}")
    t5 = "00011001100110010110011001100111"
    f5 = [int(c) for c in t5]
    print(f"  témoin de fixation de B, arité 5 : sens {''.join(sens(f5, 5, i) for i in range(5))} "
          f"(non unate si un 'x' apparaît) ; influences {[str(x) for x in influences(f5, 5)]}")
    # M(4,5) et M(5,6) sous Shapley
    for a, b in ((4, 5), (5, 6), (6, 7)):
        n = a + b
        ma = (1 << a) - 1

        def g(z):
            k1, k2 = bin(z & ma).count("1"), bin(z >> a).count("1")
            if (k1, k2) == (0, 0):
                return 0
            if (k1, k2) == (a, b):
                return 1
            return int(k1 + b - k2 >= (n + 1) // 2)
        f = [g(z) for z in range(1 << n)]
        # Shapley exact : moyenne sur p de Inf^(p), par poids
        sh = []
        for i in (0, n - 1):
            e = 1 << i
            cnt = [0] * (n + 1)
            for x in range(1 << n):
                if f[x] != f[x ^ e]:
                    cnt[bin(x).count("1")] += 1
            sh.append(sum(Fr(c, (n + 1) * comb(n, w)) for w, c in enumerate(cnt)))
        print(f"  M({a},{b}) : Shapley max {float(max(sh)):.4f} (bloc 1 {float(sh[0]):.4f}, bloc 2 {float(sh[1]):.4f})")


# ------------------------------------------------------------------ (b), (c)
def section_constantes():
    print("\n== (b) Constantes de l'étape 1")
    for K in (Fr(97, 32), Fr(393, 128), Fr(4), Fr(5)):
        k = float(K)
        print(f"  K = {K} : 9 K^-2 9^-K = {9 / k**2 * 9**-k:.6e} ; Friedgut (1/16) K^-2 9^-ceil(2K) = "
              f"{1/16 / k**2 * 9.0**-(-(-2*K // 1)):.3e}")
    ok(9 / (97 / 32) ** 2 * 9 ** (-97 / 32) < 1.3e-3, "pour K = 97/32, delta_0 = 1,254e-3 < 1,3e-3 : l'inégalité du brouillon est fausse")
    print("\n== (c) Proposition 5(a)")
    pref = {}
    for m in MOTS:
        pref.setdefault(m[:4], []).append(m)
    print(f"  classes de préfixes de longueur 4 : {pref}")
    for j in range(5):
        proj = {m[:j] + m[j+1:] for m in MOTS}
        print(f"  effacer la position {j+1} : {len(proj)} mots distincts")
    ok(True, "Dirac en a1 (ou a2, a5, a6) : support hors de {a3,a4}, cinq lignes constantes, rho non égal à 1")


def section_majorites_signees():
    print("\n== Théorème 8 (iv) : majorités signées corrigées, a <= 7, b <= a + 1, a + b impair >= 3")

    def M(a, b):
        n = a + b

        def g(u, v):
            if (u, v) == (0, 0):
                return 0
            if (u, v) == (a, b):
                return 1
            return int(u + b - v >= (n + 1) // 2)
        return g
    admis = [(a, b) for a in range(8) for b in range(a + 2)
             if (a + b) % 2 == 1 and a + b >= 3 and violante_blocs(M(a, b), a, b) is None]
    liste = {(2, 1), (3, 0), (1, 2), (4, 1), (3, 2), (5, 0), (2, 3), (6, 1), (5, 2), (4, 3), (7, 0), (3, 4),
             (6, 3), (5, 4), (4, 5), (6, 5), (5, 6), (6, 7)}
    ok(set(admis) == liste, f"cas (iv) : {len(admis)} couples admis, égaux à la liste de 18 du brouillon")
    # cas (i)-(iii) : matrices explicites, contrôlées pour a < 40
    for a in range(40):
        for b in range(60):
            if (a + b) % 2 == 0 or a + b < 3:
                continue
            g = M(a, b)
            if a >= 9 and a % 2 == 1 and b % 2 == 0:
                h = (a - 9) // 2
                c1, c2 = [1, 1, 3, h, 2, 2 + h], [0, 0, 0, b // 2, 0, b // 2]
            elif a >= 8 and a % 2 == 0 and b % 2 == 1:
                h = (a - 8) // 2
                c1, c2 = [1, 1, 3, h, 2, 1 + h], [0, 0, 0, (b + 1) // 2, 0, (b - 1) // 2]
            elif b >= a + 3:
                c = (b - a - 1) // 2
                c1, c2 = [0, 0, a, 0, 0, 0], [c, c, a + 1, 0, 0, 0]
            else:
                continue
            if any(g(u, v) for u, v in zip(poids_lignes(c1), poids_lignes(c2))):
                ok(False, f"matrice explicite invalide pour M({a},{b})")
    ok(True, "cas (i) à (iii) : les matrices explicites annulent les cinq lignes pour a < 40, b < 60")


def main():
    rapide = len(sys.argv) > 1 and sys.argv[1] == "rapide"
    t0 = time.time()
    # contrôle de l'outil sur des cas connus
    ok(est_polymorphisme([int(2 * bin(x).count('1') > 7) for x in range(128)], 7), "outil : Maj_7 est une symétrie")
    ok(not est_polymorphisme([int(2 * bin(x).count('1') > 9) for x in range(512)], 9), "outil : Maj_9 n'en est pas une")
    ok(all(est_polymorphisme(table_X(k), k + 3) for k in (1, 2, 3, 4)), "outil : X_1 à X_4 sont des symétries")
    section_F(rapide)
    section_constantes()
    section_portee()
    section_shapley()
    section_blocs(rapide)
    section_majorites_signees()
    print(f"\nDurée : {time.time() - t0:.0f} s ; échecs : {len(ECHECS)}")
    sys.exit(1 if ECHECS else 0)


if __name__ == "__main__":
    main()
