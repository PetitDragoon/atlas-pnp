# Module des jeux exacts (E5, E6, E7, E10).
# Entrées du jeu : 0 = (f nulle), 1 + a = delta_a.  Une évaluation en z partitionne les entrées
# selon la valeur rendue (H(z) pour l'entrée 0, G_a(z) pour delta_a).
# Un algorithme déterministe adaptatif à au plus q évaluations (arrêt anticipé et réponse sans
# évaluation compris) est décrit, pour le calcul du jeu, par l'ensemble des entrées où il répond
# juste ; on énumère TOUS ces ensembles réalisables (récursion sur la classe d'entrées encore
# possibles et le budget restant), on ne garde que les maximaux pour l'inclusion (les autres sont
# dominés), puis on résout exactement le jeu matriciel « entrée contre arbre » par le simplexe
# exact de commun.py (les algorithmes aléatoires sont les lois sur les arbres déterministes).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, combinations
from fractions import Fraction
from commun import u_vals, H_def, jeu_min_max, jeu_max_min


def maximaux(vs):
    vs = sorted(set(vs), key=lambda v: -bin(v).count("1"))
    res = []
    for v in vs:
        if not any((v | w) == w for w in res):
            res.append(v)
    return res


class Instance:
    def __init__(self, S, n, points):
        self.S, self.n, self.N = S, n, 2 ** n
        N = self.N
        A, M = S.A, S.M
        parts = set()
        self.Dsets = set()
        self.points_info = []
        for z in points:
            us = u_vals(S, z, n)
            h = H_def(S, us)
            vals = [h] + [A[h][M[u][u]] for u in us]
            lab = {}
            p = tuple(lab.setdefault(v, len(lab)) for v in vals)
            parts.add(p)
            D = frozenset(a for a in range(N) if vals[1 + a] != h)
            self.Dsets.add(D)
        self.parts = sorted(parts)
        self.Dsets = sorted(self.Dsets, key=lambda d: (len(d), sorted(d)))
        self.tout = (1 << (N + 1)) - 1

    # ----- couverture -----
    def unions(self, q):
        Us = set()
        cur = {frozenset()}
        for _ in range(q):
            cur = {u | d for u in cur for d in self.Dsets}
            Us |= cur
        return sorted(Us, key=lambda d: (len(d), sorted(d)))

    def kappa(self, q):
        Us = self.unions(q)
        Cmat = [[1 if a in U else 0 for U in Us] for a in range(self.N)]
        return jeu_max_min(Cmat)

    def C(self, q):
        return max(len(U) for U in self.unions(q))

    # ----- arbres adaptatifs -----
    def _blocs(self, C, p):
        bl = {}
        for i in range(self.N + 1):
            if C >> i & 1:
                bl[p[i]] = bl.get(p[i], 0) | (1 << i)
        return tuple(sorted(bl.values()))

    def realisables(self, mode, q, adaptatif=True):
        """mode 'dec' : réponses {nul, non nul} ; 'res' : réponses {aucun} U V."""
        N = self.N
        if mode == "dec":
            rep = [1, self.tout & ~1]
        else:
            rep = [1 << i for i in range(N + 1)]
        memo = {}

        def ach(C, r):
            key = (C, r)
            if key in memo:
                return memo[key]
            vs = [C & x for x in rep]
            if r > 0:
                vs += ach(C, r - 1)
                vus = set()
                for p in self.parts:
                    bl = self._blocs(C, p)
                    if len(bl) <= 1 or bl in vus:
                        continue
                    vus.add(bl)
                    combis = [0]
                    for b in bl:
                        sub = ach(b, r - 1)
                        combis = maximaux([c | s for c in combis for s in sub])
                    vs += combis
            res = maximaux(vs)
            memo[key] = res
            return res

        if adaptatif:
            return ach(self.tout, q)
        # non adaptatif : q points fixés d'avance, puis réponse selon la classe commune
        allv = set()
        for k in range(0, q + 1):
            for tup in combinations(self.parts, k):
                bl = [self.tout]
                for p in tup:
                    nb = []
                    for b in bl:
                        nb += list(self._blocs(b, p))
                    bl = nb
                combis = [0]
                for b in bl:
                    combis = maximaux([c | (b & x) for c in combis for x in rep])
                allv |= set(combis)
        return maximaux(allv)

    def valeur(self, mode, q, adaptatif=True):
        vs = self.realisables(mode, q, adaptatif)
        E = [[0 if (v >> i & 1) else 1 for v in vs] for i in range(self.N + 1)]
        v, p, lois = jeu_min_max(E)
        return v, vs

    def M_Mp(self, q):
        vs = self.realisables("res", q)
        M = max(bin(v >> 1).count("1") for v in vs if v & 1)
        Mp = max(bin(v >> 1).count("1") for v in vs)
        return M, Mp


def formule_dec_kappa(k):
    return (1 - k) / (2 - k)


def formule_dec_C(N, C):
    return Fraction(N - C, 2 * N - C)


def formule_res(N, M, Mp):
    if Mp == M + 1:
        return Fraction(N - M, N + 1)
    if Mp == M:
        return 1 - Fraction(M, N)
    return None
