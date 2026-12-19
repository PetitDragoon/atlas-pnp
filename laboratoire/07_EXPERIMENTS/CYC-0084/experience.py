"""CYC-0084 · Expérience du rédacteur (phase 6), 4 décembre 2026.

Recalcule en arithmétique ENTIÈRE ou RATIONNELLE EXACTE les majorants de
theta_n = |E_{m-d}| / |E_m| démontrés dans laboratoire/05_PROOFS/DRAFTS/CYC-0084.md :

  1. a, m, d, p, premier n avec m >= d, et persistance de m >= d (lemme 9) ;
  2. borne isopérimétrique (théorème 1) : (L_n/N)^p, comptage grossier,
     forme explicite avec o_n, puis (Λ'/N)^p et (Λ'/(2N-Λ'))^p, comptage par m! ;
  3. borne de Plünnecke (annexe A) : forme close (2(U+p)/N)^p et meilleur h,
     (2^U / binom(N, hp))^(1/h), U majorant de log2 |E_{m-d}| ;
  4. l'écart à n = 103 (C : 447 480 bits ; seconde recherche : 455 062) ;
  5. la fenêtre beta = 1, c = 1, n = 15 à 50 ;
  6. beta > 1 : premier n où m - d >= nN - 1 (theta_n = 1, lemme D) ;
  7. relance des contrôles exacts de B (couts.py, naif.py, analyse.py) et de C
     (ej4.py, controle.py) aux longueurs 2, 3, 4 (option --sans-petits pour sauter).

Aucun flottant ne sert à une décision. Chaque log2 est encadré par deux
rationnels de dénominateur 2^64 (élévations au carré successives avec arrondis
dirigés : la borne basse est sûre par défaut, la borne haute par excès). Les
flottants ne servent qu'à proposer des candidats h, que l'on compare ensuite en
rationnels exacts. Toute valeur annoncée « log2 theta <= X » est la borne haute
d'un tel encadrement.

Usage : python3 -I experience.py [--sans-petits]
Bibliothèque standard seulement.
"""
import math
import os
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Fr
from math import comb, factorial

PREC = 64                     # bits fractionnaires des encadrements de log2
GARDE = 64                    # bits de garde de la virgule fixe
ICI = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# 1. Encadrements exacts de log2
# ---------------------------------------------------------------------------

def _frac_log2_bas(z, F, P):
    """z entier représentant y = z / 2^F avec 1 <= y < 2 (arrondi par défaut).
    Renvoie k avec k / 2^P <= log2(y). Invariant : y^(2^i)/2^k_i >= z_i/2^F >= 1."""
    un, deux = 1 << F, 2 << F
    k = 0
    for _ in range(P):
        z = (z * z) >> F
        k <<= 1
        if z >= deux:
            z >>= 1
            k |= 1
        assert z >= un
    return k


def _frac_log2_haut(z, F, P):
    """z représente y' >= y, 1 <= y' <= 2 (arrondi par excès).
    Renvoie k avec log2(y) <= (k + 1) / 2^P. Invariant : t_i <= z_i/2^F <= 2."""
    deux = 2 << F
    k = 0
    for _ in range(P):
        z = -((-(z * z)) >> F)          # plafond de z^2 / 2^F
        k <<= 1
        if z >= deux:
            z = -((-z) >> 1)            # plafond de z / 2
            k |= 1
        assert z <= deux
    return k + 1


def lg2_entier(u, P=PREC):
    """(bas, haut) rationnels avec bas <= log2(u) <= haut, u entier >= 1."""
    assert u >= 1
    e = u.bit_length() - 1
    F = P + GARDE
    if e <= F:
        z_bas = u << (F - e)
        z_haut = z_bas
    else:
        z_bas = u >> (e - F)
        z_haut = z_bas + (0 if (z_bas << (e - F)) == u else 1)
    if z_bas == 1 << F and z_haut == 1 << F:      # puissance de 2
        return Fr(e), Fr(e)
    kb = _frac_log2_bas(z_bas, F, P)
    kh = _frac_log2_haut(z_haut, F, P)
    return Fr(e) + Fr(kb, 1 << P), Fr(e) + Fr(kh, 1 << P)


class I:
    """Intervalle fermé [bas, haut] de rationnels exacts."""
    __slots__ = ("bas", "haut")

    def __init__(self, bas, haut=None):
        self.bas = Fr(bas)
        self.haut = Fr(bas if haut is None else haut)
        assert self.bas <= self.haut

    @staticmethod
    def de(x):
        return x if isinstance(x, I) else I(x)

    def __add__(self, o):
        o = I.de(o)
        return I(self.bas + o.bas, self.haut + o.haut)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.haut, -self.bas)

    def __sub__(self, o):
        return self + (-I.de(o))

    def __rsub__(self, o):
        return I.de(o) - self

    def __mul__(self, o):
        o = I.de(o)
        ps = [self.bas * o.bas, self.bas * o.haut, self.haut * o.bas, self.haut * o.haut]
        return I(min(ps), max(ps))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = I.de(o)
        assert o.bas > 0 or o.haut < 0
        return self * I(min(1 / o.bas, 1 / o.haut), max(1 / o.bas, 1 / o.haut))

    def __repr__(self):
        return f"[{float(self.bas):.6f}, {float(self.haut):.6f}]"


def lg2(x):
    """Encadrement de log2 d'un entier, d'un rationnel > 0 ou d'un intervalle > 0."""
    if isinstance(x, I):
        assert x.bas > 0
        return I(lg2(x.bas).bas, lg2(x.haut).haut)
    x = Fr(x)
    assert x > 0
    nb, nh = lg2_entier(x.numerator)
    db, dh = lg2_entier(x.denominator)
    return I(nb - dh, nh - db)


def maxI(*xs):
    return I(max(x.bas for x in xs), max(x.haut for x in xs))


# Constante log2 e : e encadré par la série, e_bas = sum_{k<=25} 1/k!,
# reste <= 1/(25! * 25).
_e_bas = sum(Fr(1, factorial(k)) for k in range(26))
_e_haut = _e_bas + Fr(1, factorial(25) * 25)
LOG2E = I(lg2(_e_bas).bas, lg2(_e_haut).haut)


def lg2_fact(k):
    """Encadrement de log2 k!. Exact (à 2^-64 près) pour k <= 3000 ;
    au-delà : e (k/e)^k <= k! <= e sqrt(k) (k/e)^k (lemme 10 du brouillon)."""
    if k <= 3000:
        return lg2(factorial(k))
    lk = lg2(k)
    bas = k * lk.bas - (k - 1) * LOG2E.haut
    haut = (Fr(2 * k + 1, 2)) * lk.haut - (k - 1) * LOG2E.bas
    return I(bas, haut)


# ---------------------------------------------------------------------------
# 2. Paramètres exacts
# ---------------------------------------------------------------------------

def params(c, beta, n):
    """a = floor(2^(beta n)/(c n)), m = a - n - 1, p = binom(n,2), d = 2p + 3 binom(n,3)."""
    c, beta = Fr(c), Fr(beta)
    P_, Q_ = beta.numerator, beta.denominator
    u, v = c.numerator, c.denominator
    # a = max entier >= 0 avec (a u n)^Q <= 2^(P n) v^Q
    droite = (1 << (P_ * n)) * v ** Q_

    def ok(x):
        return (x * u * n) ** Q_ <= droite
    lo, hi = 0, 1
    while ok(hi):
        hi <<= 1
    while hi - lo > 1:
        mi = (lo + hi) // 2
        if ok(mi):
            lo = mi
        else:
            hi = mi
    a = lo
    m = a - n - 1
    p = comb(n, 2)
    d = 2 * p + 3 * comb(n, 3)
    assert d == n * p                       # lemme 4 : d = n p
    return a, m, p, d


def n_etoile(beta):
    """Plus petit n >= 1 avec (1 + 1/n)^4 <= 2^beta, en entiers : ((n+1)/n)^(4Q) <= 2^P."""
    beta = Fr(beta)
    P_, Q_ = beta.numerator, beta.denominator
    n = 1
    while (n + 1) ** (4 * Q_) > (1 << P_) * n ** (4 * Q_):
        n += 1
    return n


def g_au_moins_1(c, beta, n):
    """2^(beta n) >= c n q(n), q(n) = n^3/2 + n + 2 (condition suffisante de m >= d)."""
    c, beta = Fr(c), Fr(beta)
    P_, Q_ = beta.numerator, beta.denominator
    q2 = n ** 3 + 2 * n + 4                  # = 2 q(n)
    # 2^(P n / Q) >= c n q2 / 2  <=>  2^(P n) (2 v)^Q >= (u n q2)^Q
    u, v = c.numerator, c.denominator
    return (1 << (P_ * n)) * (2 * v) ** Q_ >= (u * n * q2) ** Q_


def premier_n_et_persistance(c, beta, nmax=4000):
    n0 = next(n for n in range(2, nmax) if params(c, beta, n)[1] >= params(c, beta, n)[3])
    ns = n_etoile(beta)
    n1 = next(n for n in range(max(n0, ns), nmax) if g_au_moins_1(c, beta, n))
    trous = [n for n in range(n0, n1 + 1) if params(c, beta, n)[1] < params(c, beta, n)[3]]
    return n0, ns, n1, trous


# ---------------------------------------------------------------------------
# 3. Majorants
# ---------------------------------------------------------------------------

def L_grossier(n, a, m):
    """L_n = (2m+1) log2(a+1) + 4m >= log2 |E_m| (lemme 7)."""
    return (2 * m + 1) * lg2(a + 1) + 4 * m


def Lambda_fin(n, m):
    """Λ'_m = 4m + (2m+1) log2(n+m+2) - log2(m!) >= log2 |E_m| (lemme 8, si n+m+2 <= 2^N)."""
    return 4 * m + (2 * m + 1) * lg2(n + m + 2) - lg2_fact(m)


def iso(p, n, Lam):
    """log2 de (Λ/N)^p (théorème 1)."""
    return p * (lg2(Lam) - n)


def iso_renforce(p, n, Lam):
    """log2 de (Λ/(2N-Λ))^p (proposition 3 bis, pas renforcé) ; None si Λ >= 2N."""
    N = 1 << n
    if Lam.haut >= 2 * N:
        return None
    return p * (lg2(Lam) - lg2(2 * N - Lam))


def forme_explicite(c, beta, n, p):
    """-p[(1-beta)n - log2(2 beta/c) - o_n], o_n = log2(1 - (log2(cn) - 3)/(beta n))."""
    c, beta = Fr(c), Fr(beta)
    eps = (lg2(c * n) - 3) / (beta * n)
    un_moins = 1 - eps
    assert un_moins.bas > 0
    o_n = lg2(un_moins)
    return -p * ((1 - beta) * n - lg2(2 * beta / c) - o_n), o_n


def lb_lg2_binom(N, n, H):
    """Minorant de log2 binom(N, H), N = 2^n, 1 <= H <= N : maximum de
    (a) H (n - log2 H)                         [binom >= (N/H)^H]
    (b) H log2(N-H+1) - log2_haut(H!)          [produit et lemme 10]
    (c) N n - H log2 H - (N-H) log2(N-H) - log2(N+1)   [entropie, lemme 12]"""
    lH = lg2(H)
    fa = H * (n - lH)
    fb = H * lg2(N - H + 1) - lg2_fact(H).haut
    if H < N:
        fc = N * n - H * lH - (N - H) * lg2(N - H) - lg2(N + 1)
    else:
        fc = I(0)
    return maxI(fa, fb, fc), fa


def U_borne(n, s):
    """U_s = 4s + (2s+1) log2(n+s+2) - log2(s!) >= log2|E_s| (lemme 8)."""
    return Lambda_fin(n, s)


def plunnecke_close(p, n, U):
    """log2 de (2(U+p)/N)^p (annexe A, forme close), si p*ceil(U/p) <= N."""
    N = 1 << n
    h = -((-U.haut) // p)
    if h * p > N or h < 1:
        return None
    return p * (1 + lg2(U + p) - n)


def plunnecke_meilleur_h(p, n, U, minorant="max"):
    """max sur h (hp <= N) de G(h) = (minorant log2 binom(N,hp) - U)/h ; renvoie (G, h).
    log2 theta <= -G. minorant = 'max' (les trois minorants) ou 'a' ((N/H)^H seul)."""
    N = 1 << n
    hmax = N // p
    if hmax < 1:
        return None

    def G(h):
        lb, fa = lb_lg2_binom(N, n, h * p)
        val = fa if minorant == "a" else lb
        return (val - U.haut) / h

    if hmax <= 400:
        cands = range(1, hmax + 1)
    else:
        # candidats proposés en flottants (aucune décision) : grille géométrique
        cands = set()
        for k in range(0, 241):
            cands.add(max(1, min(hmax, int(round(math.exp(math.log(hmax) * k / 240))))))
        u = float(U.haut)
        for x in (u * math.log(2) / p, u / p, N / (2 * p)):
            for dx in range(-3, 4):
                cands.add(max(1, min(hmax, int(x) + dx)))
    best_h, best = None, None
    for h in sorted(cands):
        g = G(h)
        if best is None or g.bas > best.bas:
            best, best_h = g, h
    # montée locale en entiers
    pas = max(1, best_h // 64)
    while pas >= 1:
        amel = False
        for h in (best_h - pas, best_h + pas):
            if 1 <= h <= hmax:
                g = G(h)
                if g.bas > best.bas:
                    best, best_h, amel = g, h, True
        if not amel:
            pas //= 2
    return best, best_h


# ---------------------------------------------------------------------------
# 4. Affichage
# ---------------------------------------------------------------------------

def f(x, nd=1):
    """Affiche un intervalle de log2 : borne haute (sûre) et largeur."""
    if x is None:
        return "sans objet"
    return f"{float(x.haut):,.{nd}f}".replace(",", " ")


def fl(x, nd=1):
    return f"{float(x):,.{nd}f}".replace(",", " ")


def ent(x):
    return f"{x:,}".replace(",", " ")


def sous_quart(x):
    """Décision exacte : borne haute < -2 (oui), borne basse >= -2 (non), sinon indécis."""
    if x is None:
        return "vide"
    if x.haut < -2:
        return "oui"
    if x.bas >= -2:
        return "non"
    return "indécis"


def section_couples():
    print("## 1. Couples (c, beta) : premier n, persistance et bornes au premier n\n")
    couples = [(1, Fr(1, 4)), (1, Fr(1, 2)), (1, Fr(3, 4)), (1, Fr(9, 10)), (1000, Fr(1, 4))]
    print("| (c, beta) | n0 | n* | n1 | trous dans [n0, n1] | a | m | d | s = m - d |")
    print("|---|---:|---:|---:|---|---:|---:|---:|---:|")
    res = []
    for c, beta in couples:
        n0, ns, n1, trous = premier_n_et_persistance(c, beta)
        a, m, p, d = params(c, beta, n0)
        # contrôle direct : m < d pour tout n < n0
        assert all(params(c, beta, k)[1] < params(c, beta, k)[3] for k in range(2, n0))
        print(f"| ({c}, {beta}) | {n0} | {ns} | {n1} | {trous or 'aucun'} | {ent(a)} | {ent(m)} | {ent(d)} | {ent(m - d)} |")
        res.append((c, beta, n0))
    print("\nn* : plus petit n avec (1+1/n)^4 <= 2^beta ; n1 : premier n >= max(n0, n*) avec "
          "2^(beta n) >= c n (n^3/2 + n + 2). Lemme 9 : m >= d pour tout n >= n1 ; entre n0 et n1, "
          "contrôle direct.\n")
    print("Bornes sur log2 theta au premier n (borne haute sûre de l'encadrement ; "
          "« iso » = théorème 1, « Pl. » = annexe A) :\n")
    print("| (c, beta) | n | iso (L_n/N)^p | forme explicite (o_n) | iso (Λ'/N)^p | iso renforcée (Λ'/(2N-Λ'))^p | U_s | Pl. forme close | Pl. meilleur h (h) |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for c, beta, n in res:
        a, m, p, d = params(c, beta, n)
        L = L_grossier(n, a, m)
        b1 = iso(p, n, L)
        fx, o_n = forme_explicite(c, beta, n, p)
        Lam = Lambda_fin(n, m)
        b2 = iso(p, n, Lam)
        b3 = iso_renforce(p, n, Lam)
        U = U_borne(n, m - d)
        b4 = plunnecke_close(p, n, U)
        G, h = plunnecke_meilleur_h(p, n, U)
        print(f"| ({c}, {beta}) | {n} | {f(b1)} | {f(fx)} ({float(o_n.haut):.4f}) | {f(b2)} | {f(b3)} | "
              f"{f(U)} | {f(b4)} | {fl(-G.bas)} ({h}) |")
        # cohérence : la forme explicite majore (L_n/N)^p
        assert b1.haut <= fx.haut
    print()


def section_ecart_103():
    print("## 2. L'écart à n = 103 (c = 1, beta = 1/4)\n")
    n = 103
    a, m, p, d = params(1, Fr(1, 4), n)
    N = 1 << n
    s = m - d
    t0 = time.time()
    # U exact (lemme 8) : M = floor(16^s (n+s+2)^(2s+1) / s!) >= |E_s|
    M = (16 ** s) * (n + s + 2) ** (2 * s + 1) // factorial(s)
    U_exact = lg2(M)
    # U du code de C : log2(n + 2 + s T(s)), T(s) = s (16 (n+s+2)^2)^s / s! (somme majorée par s fois le dernier terme)
    Mc = n + 2 + -((-(s * s * 16 ** s * (n + s + 2) ** (2 * s))) // factorial(s))
    U_C = lg2(Mc)
    # U en forme close du lemme 2 de C (employée par la seconde recherche)
    ls = lg2(s)
    U_close = s * ls + Fr(5443, 1000) * s + Fr(2886, 1000) * (n + 2) + 2 * ls + 1
    print(f"s = m - d = {s}, p = {p}, N = 2^{n}. Calcul de M exact : {time.time() - t0:.2f} s.\n")
    print("| U (majorant de log2 |E_s|) | valeur | minorant de binom(N, hp) | meilleur h | log2(1/theta) >= |")
    print("|---|---:|---|---:|---:|")
    lignes = [("lemme 8 : M entier exact", U_exact), ("code de C : n+2+s T(s), entier exact", U_C),
              ("forme close du lemme 2 de C", U_close)]
    for nom, U in lignes:
        for mino, lib in (("a", "(N/H)^H seul (celui de C)"), ("max", "max des trois (lemmes 11 et 12)")):
            G, h = plunnecke_meilleur_h(p, n, U, minorant=mino)
            print(f"| {nom} | {fl(U.haut, 3)} | {lib} | {h} | {fl(G.bas)} |")
    # contrôle de bout en bout en entiers : (N/H)^H, puis contrôle du minorant (b) contre
    # un encadrement de binom par le haut : binom <= N^H / H!
    G, h = plunnecke_meilleur_h(p, n, U_exact)
    H = h * p
    haut_binom = H * n - lg2_fact(H)
    bas_binom, _ = lb_lg2_binom(N, n, H)
    print(f"\nÀ h = {h}, H = hp = {H} : {fl(bas_binom.bas, 3)} <= log2 binom(N, H) <= {fl(haut_binom.haut, 3)} "
          f"(largeur {float(haut_binom.haut - bas_binom.bas):.3f} bit, soit {float((haut_binom.haut - bas_binom.bas) / h):.3f} bit sur log2 theta).")
    certifie = int(G.bas)          # partie entière par défaut
    print(f"\n**Valeur exacte certifiée** : theta_103 <= 2^(-{ent(certifie)}) (meilleur h = {h}, U du lemme 8).")
    # écart dû au terme H log2 e
    Ga, ha = plunnecke_meilleur_h(p, n, U_C, minorant="a")
    Gm, hm = plunnecke_meilleur_h(p, n, U_C, minorant="max")
    print(f"Différence entre minorant complet et (N/H)^H, U de C : {fl(Gm.bas - Ga.bas)} bits ; "
          f"p log2 e = {fl(p * LOG2E.bas)}.")
    print()
    return certifie


def section_beta1():
    print("## 3. Fenêtre beta = 1, c = 1, n = 15 à 50\n")
    print("Décision « < 1/4 » exacte : oui (borne haute < -2), non (borne basse >= -2), vide (borne >= 1 ou sans objet).\n")
    print("| n | m | d | s | iso (L_n/N)^p | iso (Λ'/N)^p | iso renforcée | analytique δ_n | Pl. close | Pl. meilleur h (h) |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    # lemme 5 : pour c >= 1 et beta <= 1, m >= d impose n >= 15 (a décroît en c, croît en beta)
    assert all(params(1, 1, k)[1] < params(1, 1, k)[3] for k in range(2, 15))
    print("Contrôle : à (c, beta) = (1, 1), m < d pour tout n de 2 à 14 (donc n >= 15 et cn >= 8 dès que m >= d, pour c >= 1, beta <= 1).\n")
    dec = {k: [] for k in ("grossier", "fin", "renf", "delta", "close", "meilleur")}
    kappa = 4 + LOG2E
    for n in range(15, 51):
        a, m, p, d = params(1, 1, n)
        N = 1 << n
        assert m >= d
        L = L_grossier(n, a, m)
        b1 = iso(p, n, L)
        Lam = Lambda_fin(n, m)
        b2 = iso(p, n, Lam)
        b3 = iso_renforce(p, n, Lam)
        # théorème B : theta <= (1 - δ_n)^p, δ_n = (log2 n - κ)/n - (n + (n+3)/ln 2)/2^n (c = 1)
        delta = (lg2(n) - kappa) / n - (n + (n + 3) * LOG2E) / N
        b4 = None
        if delta.bas > 0 and delta.haut < 1:
            b4 = p * lg2(1 - delta)
        U = U_borne(n, m - d)
        b5 = plunnecke_close(p, n, U)
        r = plunnecke_meilleur_h(p, n, U)
        b6 = None if r is None else I(-r[0].haut, -r[0].bas)
        for k, b in (("grossier", b1), ("fin", b2), ("renf", b3), ("delta", b4), ("close", b5), ("meilleur", b6)):
            dec[k].append((n, sous_quart(b)))

        def g(x):
            if x is None:
                return "—"
            return f"{float(x.haut):,.2f}".replace(",", " ") + ("" if x.haut < -2 else " ✗")
        print(f"| {n} | {ent(m)} | {ent(d)} | {ent(m - d)} | {g(b1)} | {g(b2)} | {g(b3)} | {g(b4)} | {g(b5)} | {g(b6)} ({r[1]}) |")
    print("\n(✗ : la borne ne passe pas sous 1/4 ; — : borne sans objet.)\n")
    noms = {"grossier": "iso, comptage grossier", "fin": "iso, comptage par m!", "renf": "iso renforcée, par m!",
            "delta": "théorème B analytique (1-δ_n)^p", "close": "Plünnecke, forme close", "meilleur": "Plünnecke, meilleur h"}
    print("Longueurs où chaque borne décide theta_n < 1/4 :\n")
    for k, lst in dec.items():
        oui = [n for n, v in lst if v == "oui"]
        ind = [n for n, v in lst if v == "indécis"]
        print(f"- {noms[k]} : {plages(oui) or 'aucune'}" + (f" ; indécis : {ind}" if ind else ""))
    union = sorted({n for lst in dec.values() for n, v in lst if v == "oui"})
    reste = [n for n in range(15, 51) if n not in union]
    print(f"- **réunion** : {plages(union)} ; **non décidées** : {plages(reste) or 'aucune'}\n")
    return union, reste


def plages(ns):
    if not ns:
        return ""
    out, deb, prec = [], ns[0], ns[0]
    for x in ns[1:] + [None]:
        if x is not None and x == prec + 1:
            prec = x
            continue
        out.append(f"{deb}" if deb == prec else f"{deb}–{prec}")
        if x is not None:
            deb = prec = x
    return ", ".join(out)


def section_beta_sup():
    print("## 4. beta > 1 : theta_n = 1 dès que m - d >= nN - 1 (lemme D)\n")
    for c, beta in ((1, Fr(5, 4)), (1, Fr(11, 10)), (1000, Fr(5, 4))):
        n1 = next(n for n in range(2, 2000)
                  if params(c, beta, n)[1] - params(c, beta, n)[3] >= n * (1 << n) - 1)
        ok = all(params(c, beta, k)[1] - params(c, beta, k)[3] >= k * (1 << k) - 1 for k in range(n1, n1 + 200))
        print(f"- (c, beta) = ({c}, {beta}) : premier n = {n1} ; condition vraie de {n1} à {n1 + 199} : {ok}")
    print()


def section_petits():
    print("## 5. Contrôles exacts de B et de C aux longueurs 2, 3, 4 (relance)\n")
    sorties = os.path.join(ICI, "sorties")
    os.makedirs(sorties, exist_ok=True)
    B = os.path.join(ICI, "explorateur-b")
    C = os.path.join(ICI, "explorateur-c")
    tmp = tempfile.mkdtemp(prefix="cyc84-")
    etapes = [
        ("couts.py 2", [os.path.join(B, "couts.py"), "2"], "b-couts-n2.txt"),
        ("couts.py 3", [os.path.join(B, "couts.py"), "3"], "b-couts-n3.txt"),
        ("couts.py 4", [os.path.join(B, "couts.py"), "4"], "b-couts-n4.txt"),
        ("naif.py 4 4", [os.path.join(B, "naif.py"), "4", "4"], "b-naif-n4.txt"),
        ("analyse.py", [os.path.join(B, "analyse.py")], "b-analyse.txt"),
        ("ej4.py", [os.path.join(C, "ej4.py")], "c-ej4.txt"),
        ("controle.py", [os.path.join(C, "controle.py")], "c-controle.txt"),
    ]
    print("| programme | durée | sortie conservée | ligne clé |")
    print("|---|---:|---|---|")
    for nom, cmd, fichier in etapes:
        t0 = time.time()
        r = subprocess.run([sys.executable, "-B"] + cmd, cwd=tmp, capture_output=True, text=True)
        dt = time.time() - t0
        texte = r.stdout + (("\n[stderr]\n" + r.stderr) if r.stderr.strip() else "")
        with open(os.path.join(sorties, fichier), "w", encoding="utf-8") as fh:
            fh.write(texte)
        lignes = [l for l in r.stdout.splitlines() if l.strip()]
        if nom == "analyse.py":
            echecs = [l for l in lignes if "echecs" in l and not l.rstrip().endswith("[]")]
            faux = [l for l in lignes if "| False" in l]
            cle = f"code {r.returncode} ; lignes d'échec non vides : {len(echecs)} ; « False » : {len(faux)}"
        elif nom == "controle.py":
            cle = f"code {r.returncode} ; " + (lignes[-1] if lignes else "")
        else:
            cle = f"code {r.returncode} ; " + (lignes[-1] if lignes else "")
        print(f"| {nom} | {dt:.1f} s | sorties/{fichier} | {cle} |")
    print()


def main():
    t_debut = time.time()
    print("# CYC-0084 · Sortie de experience.py\n")
    print(f"Python {sys.version.split()[0]} ; précision des encadrements : 2^-{PREC} ; "
          f"log2 e dans [{float(LOG2E.bas):.15f}, {float(LOG2E.haut):.15f}].\n")
    # auto-contrôles de l'encadrement
    for u in (3, 5, 6716, 547879, 10 ** 40 + 7):
        x = lg2(u)
        assert x.bas <= x.haut and x.haut - x.bas < Fr(1, 1 << (PREC - 2))
        assert Fr(2) ** int(x.bas) <= u
    t = time.time(); section_couples(); print(f"(durée de la section : {time.time() - t:.1f} s)\n")
    t = time.time(); section_ecart_103(); print(f"(durée de la section : {time.time() - t:.1f} s)\n")
    t = time.time(); section_beta1(); print(f"(durée de la section : {time.time() - t:.1f} s)\n")
    t = time.time(); section_beta_sup(); print(f"(durée de la section : {time.time() - t:.1f} s)\n")
    if "--sans-petits" not in sys.argv:
        t = time.time(); section_petits(); print(f"(durée de la section : {time.time() - t:.1f} s)\n")
    print(f"Durée totale : {time.time() - t_debut:.1f} s")


if __name__ == "__main__":
    main()
