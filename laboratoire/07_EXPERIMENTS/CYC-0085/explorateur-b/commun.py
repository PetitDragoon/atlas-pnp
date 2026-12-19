"""CYC-0085, explorateur B : outils communs (bibliothèque standard).

* chargement des coûts exacts (couts_n{n}.bin du cycle 84 pour n <= 4,
  couts_n5_L{L}.txt de ej5.py pour n = 5, coûts exacts <= L+1) ;
* profil pi(F) des coefficients ANF de degrés 2 et 3, calculé par linéarité
  (F -> pi(F) est linéaire sur F2 ; pi(delta_x) a le bit S ssi x inclus dans S) ;
* dépendance essentielle ;
* règles Q et K de l'énoncé (définies à toute longueur ; triviales pour n <= 5).
"""
import array
from itertools import combinations
from math import comb


def charger(n, L=None):
    """Renvoie dict F -> cout (toutes les F pour n <= 4 ; coût <= L+1 pour n = 5)."""
    if n <= 4:
        C = array.array('b')
        with open(f"couts_n{n}.bin", 'rb') as fh:
            C.frombytes(fh.read())
        assert len(C) == 1 << (1 << n)
        return {f: C[f] for f in range(len(C))}, max(C)
    # n = 5 : renvoie directement les listes par coût (économie de mémoire)
    d = {}
    with open(f"couts_n{n}_L{L}.txt") as fh:
        for ligne in fh:
            h, c = ligne.split()
            d.setdefault(int(c), []).append(int(h, 16))
    return ParCout(d), L + 1


class ParCout:
    """Enveloppe : coût -> liste des fonctions (pour n = 5)."""
    def __init__(self, d):
        self.d = d


class Profil:
    def __init__(self, n):
        self.n = n
        self.N = N = 1 << n
        self.mons = [x for x in range(N) if bin(x).count('1') in (2, 3)]
        self.idx = {x: i for i, x in enumerate(self.mons)}
        self.p = comb(n, 2)
        self.t = comb(n, 3)
        self.nbits = len(self.mons)
        # pi(delta_x)
        pdel = []
        for x in range(N):
            s = 0
            for S in self.mons:
                if S & x == x:
                    s |= 1 << self.idx[S]
            pdel.append(s)
        nb = (N + 7) // 8
        self.tab = []
        for b in range(nb):
            lut = [0] * 256
            for v in range(256):
                s = 0
                for k in range(8):
                    if (v >> k) & 1 and 8 * b + k < N:
                        s ^= pdel[8 * b + k]
                lut[v] = s
            self.tab.append(lut)
        self.masque_quad = sum(1 << self.idx[S] for S in self.mons if bin(S).count('1') == 2)
        self.masque_cub = sum(1 << self.idx[S] for S in self.mons if bin(S).count('1') == 3)
        # dépendance
        self.m0 = []
        for i in range(n):
            self.m0.append(sum(1 << x for x in range(N) if not (x >> i) & 1))

    def pi(self, f):
        s = 0
        b = 0
        tab = self.tab
        while f:
            s ^= tab[b][f & 255]
            f >>= 8
            b += 1
        return s

    def essentielles(self, f):
        """Masque des variables dont f dépend."""
        r = 0
        for i in range(self.n):
            if ((f >> (1 << i)) ^ f) & self.m0[i]:
                r |= 1 << i
        return r

    # coefficients
    def u(self, s, i, j):
        return (s >> self.idx[(1 << i) | (1 << j)]) & 1

    def tc(self, s, i, j, k):
        return (s >> self.idx[(1 << i) | (1 << j) | (1 << k)]) & 1


class Regles:
    """Q et K de l'énoncé, sur un profil s (entier de p+t bits)."""
    def __init__(self, P):
        self.P = P
        n = P.n
        self.n = n
        # Q : lignes d'adjacence comme masques de positions
        self.paires = list(combinations(range(n), 2))
        # K : pour chaque triplet (i<j, k), positions des lignes A et B
        self.triplets = []
        for i, j in self.paires:
            for k in range(n):
                if k in (i, j):
                    continue
                reste = [x for x in range(n) if x not in (i, j, k)]
                A = [P.idx[(1 << i) | (1 << l) | (1 << s)] for l, s in combinations(reste, 2)]
                B = [P.idx[(1 << j) | (1 << l) | (1 << s)] for l, s in combinations(reste, 2)]
                self.triplets.append((A, B))
        self.M = comb(n - 3, 2) if n >= 3 else 0

    def lignes(self, s):
        P, n = self.P, self.n
        rows = [0] * n
        for i, j in self.paires:
            if P.u(s, i, j):
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        return rows

    def Q(self, s):
        n = self.n
        rows = self.lignes(s)
        for i in range(n):
            if bin(rows[i]).count('1') <= 2:
                return True
        for i, j in self.paires:
            hors = ((1 << n) - 1) & ~((1 << i) | (1 << j))
            if bin((rows[i] ^ rows[j]) & hors).count('1') <= 1:
                return True
        return False

    def K(self, s):
        for A, B in self.triplets:
            a = [(s >> q) & 1 for q in A]
            b = [(s >> q) & 1 for q in B]
            if not any(a) or not any(b) or a == b:
                return True
        return False
