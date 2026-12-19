"""CYC-0098 · explorateur A : outils communs d'algèbre linéaire exacte sur F_p.

Python 3 standard, lancé par `python3 -I`. Aucun paquet extérieur.
"""

import heapq


class Elim:
    """Élimination de Gauss creuse et exacte modulo p.

    On ajoute des lignes (dict colonne -> coefficient). La colonne `rhs` (entier
    plus grand que toutes les autres) porte le second membre. `ajoute` renvoie
    False si la ligne réduite devient « 0 = b » avec b non nul.
    """

    def __init__(self, p, rhs):
        self.p = p
        self.rhs = rhs
        self.piv = {}

    def ajoute(self, row):
        p = self.p
        row = {k: v % p for k, v in row.items() if v % p}
        h = list(row)
        heapq.heapify(h)
        while h:
            v = heapq.heappop(h)
            c = row.get(v)
            if c is None:
                continue
            if v == self.rhs:
                return False
            pr = self.piv.get(v)
            if pr is None:
                inv = pow(c, p - 2, p)
                self.piv[v] = {k: (x * inv) % p for k, x in row.items()}
                return True
            for k, x in pr.items():
                y = (row.get(k, 0) - c * x) % p
                if y:
                    if k not in row:
                        heapq.heappush(h, k)
                    row[k] = y
                else:
                    row.pop(k, None)
        return True

    def solution(self):
        p = self.p
        x = {}
        for v in sorted(self.piv, reverse=True):
            pr = self.piv[v]
            s = pr.get(self.rhs, 0)
            for k, c in pr.items():
                if k == v or k == self.rhs:
                    continue
                xv = x.get(k)
                if xv:
                    s -= c * xv
            s %= p
            if s:
                x[v] = s
        return x


def binom(a, b):
    if b < 0 or a < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r
