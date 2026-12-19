"""CYC-0096 · expérience indépendante : noyau de calcul.

Système de décomposition en r termes d'un tenseur T d'ordre d sur F = Q (p = 0) ou F_p :
  variables V[t][a][i] (mode t, indice a, terme i), f_alpha = sum_i prod_t V[t][alpha_t][i] - T_alpha.
Recherche d'un certificat sum g_alpha f_alpha = 1 de degré max deg(g f) <= D, et de témoins duaux.

Réduction utilisée pour la RECHERCHE seulement (toute pièce trouvée est revérifiée sans elle) :
graduation par le dual rationnel du réseau Lambda engendré par les exposants des P^i_alpha
(T_alpha != 0) et des différences P^i_alpha - P^0_alpha (T_alpha = 0). Pour toute forme w nulle
sur Lambda, chaque f_alpha est w-homogène et 1 est de w-degré 0, donc la composante de w-degré 0
d'un certificat est un certificat de degré au plus égal ; un témoin dual sur les monômes de
classe 0 se prolonge par 0. Les formes « degré dans le bloc (t,i) moins degré dans le bloc (t',i) »
sont dans ce dual : un multiplicateur retenu est équilibré, de degré d * (somme des degrés par terme).

Python 3 standard. Aucun code des explorateurs n'est importé.
"""

from fractions import Fraction
from itertools import product, combinations_with_replacement
import heapq


# ---------------------------------------------------------------- corps

class Corps:
    """Q si p == 0, sinon F_p (p premier)."""

    def __init__(self, p):
        self.p = p

    def __call__(self, x):
        if self.p == 0:
            return Fraction(x)
        return x % self.p

    def inv(self, x):
        if self.p == 0:
            return 1 / Fraction(x)
        return pow(x, self.p - 2, self.p)

    def nom(self):
        return "Q" if self.p == 0 else f"F{self.p}"


# ---------------------------------------------------------------- tenseurs

def tenseur(nom):
    """Renvoie (format, dict alpha -> entier) pour les tenseurs témoins."""
    if nom == "I3":
        return (3, 3), {(a, a): 1 for a in range(3)}
    if nom == "I4":
        return (4, 4), {(a, a): 1 for a in range(4)}
    if nom == "I5":
        return (5, 5), {(a, a): 1 for a in range(5)}
    if nom == "W":
        return (2, 2, 2), {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if nom == "Wc":
        return (2, 2, 3), {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if nom == "S":
        T = {}
        def ajoute(u, v, w):
            for a in range(2):
                for b in range(2):
                    for c in range(3):
                        x = u[a] * v[b] * w[c]
                        if x:
                            T[(a, b, c)] = T.get((a, b, c), 0) + x
        ajoute((1, 0), (1, 0), (1, 0, 0))
        ajoute((0, 1), (0, 1), (0, 1, 0))
        ajoute((1, 1), (1, 1), (0, 0, 1))
        return (2, 2, 3), {k: v for k, v in T.items() if v}
    if nom == "U3":
        return (3, 3, 3), {(a, a, a): 1 for a in range(3)}
    if nom.startswith("W") and nom[1:].isdigit():
        d = int(nom[1:])
        T = {}
        for t in range(d):
            al = [0] * d
            al[t] = 1
            T[tuple(al)] = 1
        return (2,) * d, T
    raise ValueError(nom)


# ---------------------------------------------------------------- système

class Systeme:
    def __init__(self, fmt, T, F, r=2):
        self.fmt = tuple(fmt)
        self.d = len(fmt)
        self.r = r
        self.F = F
        self.T = {a: F(v) for a, v in T.items() if F(v) != 0}
        self.n = sum(fmt)
        self.N = r * self.n
        self.alphas = list(product(*[range(k) for k in fmt]))
        self.off = [[i * self.n + sum(fmt[:t]) for t in range(self.d)] for i in range(r)]
        self._grading()

    def var(self, t, a, i):
        return self.off[i][t] + a

    def P(self, alpha, i):
        e = [0] * self.N
        for t, a in enumerate(alpha):
            e[self.var(t, a, i)] += 1
        return tuple(e)

    def eqs(self):
        """f_alpha comme dict monôme -> coefficient (dans F)."""
        zero = (0,) * self.N
        res = {}
        for al in self.alphas:
            f = {self.P(al, i): self.F(1) for i in range(self.r)}
            if al in self.T:
                f[zero] = -self.T[al]
            res[al] = f
        return res

    # -- graduation par le dual rationnel de Lambda
    def _grading(self):
        gens = []
        for al in self.alphas:
            if al in self.T:
                for i in range(self.r):
                    gens.append(list(self.P(al, i)))
            else:
                p0 = self.P(al, 0)
                for i in range(1, self.r):
                    pi = self.P(al, i)
                    gens.append([x - y for x, y in zip(pi, p0)])
        self.W = noyau_rationnel(gens, self.N)  # liste de vecteurs entiers w avec w . g = 0

    def classe(self, e):
        return tuple(sum(w[k] * e[k] for k in range(self.N) if e[k]) for w in self.W)

    def classe_f(self, al):
        return self.classe(self.P(al, 0)) if al not in self.T else tuple(0 for _ in self.W)

    def multiplicateurs(self, K):
        """Monômes équilibrés de degré par terme (c_1..c_r), somme <= K, groupés par classe."""
        blocs = {}  # (t, i, c) -> liste de (exposant partiel en dict, classe)
        par_classe = {}
        for cs in vecteurs_somme_au_plus(self.r, K):
            listes = []
            for i in range(self.r):
                for t in range(self.d):
                    cle = (t, i, cs[i])
                    if cle not in blocs:
                        L = []
                        for comb in combinations_with_replacement(range(self.fmt[t]), cs[i]):
                            e = [0] * self.N
                            for a in comb:
                                e[self.var(t, a, i)] += 1
                            L.append(tuple(e))
                        blocs[cle] = [(e, self.classe(e)) for e in L]
                    listes.append(blocs[cle])
            for choix in product(*listes):
                e = [0] * self.N
                cl = [0] * len(self.W)
                for (ep, c) in choix:
                    for k, x in enumerate(ep):
                        if x:
                            e[k] += x
                    for k, x in enumerate(c):
                        cl[k] += x
                par_classe.setdefault(tuple(cl), []).append(tuple(e))
        return par_classe

    def colonnes(self, K):
        """Colonnes (m, alpha) du système primal à degré par terme <= K, avec m f_alpha développé."""
        mult = self.multiplicateurs(K)
        F = self.F
        zero = (0,) * self.N
        cols = []
        for al in self.alphas:
            cible = tuple(-x for x in self.classe_f(al))
            Ps = [self.P(al, i) for i in range(self.r)]
            for m in mult.get(cible, []):
                expd = {}
                for Pi in Ps:
                    u = tuple(x + y for x, y in zip(m, Pi))
                    expd[u] = expd.get(u, 0) + 1
                if al in self.T:
                    expd[m] = expd.get(m, 0) - self.T[al]
                expd = {u: F(c) for u, c in expd.items() if F(c) != 0}
                cols.append(((m, al), expd))
        return cols


def vecteurs_somme_au_plus(r, K):
    for s in range(K + 1):
        for cs in compositions(s, r):
            yield cs


def compositions(s, r):
    if r == 1:
        yield (s,)
        return
    for x in range(s, -1, -1):
        for rest in compositions(s - x, r - 1):
            yield (x,) + rest


def noyau_rationnel(rows, N):
    """Base entière du noyau {w : g . w = 0 pour toute ligne g}."""
    M = [[Fraction(x) for x in row] for row in rows]
    piv_cols = []
    R = []
    for row in M:
        row = row[:]
        for (pc, prow) in zip(piv_cols, R):
            if row[pc] != 0:
                c = row[pc]
                row = [x - c * y for x, y in zip(row, prow)]
        nz = [k for k in range(N) if row[k] != 0]
        if not nz:
            continue
        pc = nz[0]
        c = row[pc]
        row = [x / c for x in row]
        # réduction des pivots existants
        R2 = []
        for prow in R:
            if prow[pc] != 0:
                cc = prow[pc]
                prow = [x - cc * y for x, y in zip(prow, row)]
            R2.append(prow)
        R = R2 + [row]
        piv_cols.append(pc)
    libres = [k for k in range(N) if k not in piv_cols]
    base = []
    for fcol in libres:
        w = [Fraction(0)] * N
        w[fcol] = Fraction(1)
        for pc, prow in zip(piv_cols, R):
            w[pc] = -prow[fcol]
        den = 1
        for x in w:
            den = den * x.denominator // _gcd(den, x.denominator)
        base.append([int(x * den) for x in w])
    return base


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---------------------------------------------------------------- élimination creuse exacte

class Elimination:
    """Résout un système creux sum_v a_v x_v = b, variables entières 0..n-1, second membre en clé n."""

    def __init__(self, F, nvar):
        self.F = F
        self.n = nvar
        self.piv = {}

    def ajoute(self, row):
        """row : dict var -> coeff, clé self.n pour le second membre. Renvoie False si incompatible."""
        F = self.F
        p = F.p
        row = dict(row)
        h = list(row.keys())
        heapq.heapify(h)
        while h:
            v = heapq.heappop(h)
            c = row.get(v)
            if c is None:
                continue
            if v == self.n:
                return False  # 0 = b != 0
            pr = self.piv.get(v)
            if pr is None:
                inv = F.inv(c)
                if p:
                    nr = {k: (x * inv) % p for k, x in row.items()}
                else:
                    nr = {k: x * inv for k, x in row.items()}
                self.piv[v] = nr
                return True
            for k, x in pr.items():
                if p:
                    y = (row.get(k, 0) - c * x) % p
                else:
                    y = row.get(k, 0) - c * x
                if y:
                    if k not in row:
                        heapq.heappush(h, k)
                    row[k] = y
                else:
                    row.pop(k, None)
        return True

    def solution(self):
        F = self.F
        p = F.p
        x = {}
        for v in sorted(self.piv, reverse=True):
            pr = self.piv[v]
            s = pr.get(self.n, F(0))
            for k, c in pr.items():
                if k == v or k == self.n:
                    continue
                xv = x.get(k)
                if xv:
                    s = s - c * xv
            if p:
                s %= p
            if s:
                x[v] = s
        return x


def primal(S, K):
    """Cherche un certificat à degré par terme des multiplicateurs <= K. Renvoie (dict, stats) ou (None, stats)."""
    F = S.F
    cols = S.colonnes(K)
    zero = (0,) * S.N
    lignes = {}
    for j, (_, expd) in enumerate(cols):
        for u, c in expd.items():
            lignes.setdefault(u, {})[j] = c
    if zero not in lignes:
        return None, (len(cols), len(lignes))
    E = Elimination(F, len(cols))
    ok = True
    # ordre : monômes de grand degré d'abord
    for u in sorted(lignes, key=lambda e: -sum(e)):
        row = dict(lignes[u])
        if u == zero:
            row[len(cols)] = F(1)
        if not E.ajoute(row):
            ok = False
            break
    stats = (len(cols), len(lignes))
    if not ok:
        return None, stats
    x = E.solution()
    cert = {}
    for j, v in x.items():
        (m, al), _ = cols[j]
        cert.setdefault(al, {})[m] = v
    return cert, stats


def dual(S, K):
    """Cherche L avec L(1) = 1 et L(m f_alpha) = 0 pour les colonnes à degré par terme <= K.
    Renvoie (dict monôme -> valeur, stats) ou (None, stats)."""
    F = S.F
    cols = S.colonnes(K)
    zero = (0,) * S.N
    mons = {zero}
    for _, expd in cols:
        mons.update(expd)
    # numérotation : degré décroissant, 1 en dernier
    ordre = sorted(mons, key=lambda e: (-sum(e), e))
    idx = {u: k for k, u in enumerate(ordre)}
    n = len(ordre)
    E = Elimination(F, n)
    ok = E.ajoute({idx[zero]: F(1), n: F(1)})
    for _, expd in cols:
        if not ok:
            break
        row = {idx[u]: c for u, c in expd.items()}
        ok = E.ajoute(row)
    stats = (len(cols), n)
    if not ok:
        return None, stats
    x = E.solution()
    return {ordre[k]: v for k, v in x.items()}, stats


def degre(S, Kmax=4, verbeux=False):
    """Plus petit K tel qu'un certificat existe ; renvoie (D, cert, dual_K-1, journal)."""
    jr = []
    for K in range(0, Kmax + 1):
        cert, st = primal(S, K)
        jr.append(("primal", K, st, cert is not None))
        if verbeux:
            print("   primal K=%d colonnes=%d lignes=%d : %s" % (K, st[0], st[1], "certificat" if cert else "non"), flush=True)
        if cert is not None:
            L = None
            if K >= 1:
                L, st2 = dual(S, K - 1)
                jr.append(("dual", K - 1, st2, L is not None))
                if verbeux:
                    print("   dual   K=%d colonnes=%d inconnues=%d : %s" % (K - 1, st2[0], st2[1], "témoin" if L else "non"), flush=True)
            return S.d * (K + 1), cert, L, jr
    return None, None, None, jr
