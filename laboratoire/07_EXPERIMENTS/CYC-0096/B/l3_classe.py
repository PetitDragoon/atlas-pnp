"""CYC-0096, B : classement des tenseurs 2x2x2x2 sur F_q dont tous les aplatissements sont de rang <= 2.

Pour chaque tenseur (sortie de aplat2) :
  1. rang <= 2 sur la clôture algébrique ? (critère du faisceau, exact, voir rang_le2) ;
  2. sinon, contraction d'un mode par une forme phi vers l'orbite de W_3 : on cherche phi dans
     P^1(F_{q^k}), k = 1..4 (complet : voir le rapport) ; on note le plus petit k ;
  3. sinon, regroupement de deux modes (dimension 4) et application F^4 -> F^2 sur F_q, vers W_3 ;
  4. si q = 2 : critère linéaire du degré 2d (dual_universel.critere_2d) pour l'ensemble des
     2^16 tenseurs, comparé au rang sur la clôture.
Usage : python3 -B l3_classe.py q sorties/aplat2_qQ.txt [--tous]
"""
import itertools
import sys
from collections import Counter


class GF:
    """Corps F_{q^k}, q premier ; éléments = entiers 0..q^k-1 (chiffres en base q = coefficients)."""
    def __init__(self, q, k):
        self.q, self.k, self.n = q, k, q ** k
        self.mod = self._irreductible()
        n = self.n
        self.add = [[self._add(a, b) for b in range(n)] for a in range(n)]
        self.mul = [[self._mul(a, b) for b in range(n)] for a in range(n)]
        self.neg = [self._neg(a) for a in range(n)]
        self.inv = [None] + [next(b for b in range(1, n) if self.mul[a][b] == 1) for a in range(1, n)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(n)] for a in range(n)]

    def _dig(self, a):
        return [(a // self.q ** i) % self.q for i in range(self.k)]

    def _num(self, d):
        return sum(c * self.q ** i for i, c in enumerate(d))

    def _add(self, a, b):
        return self._num([(x + y) % self.q for x, y in zip(self._dig(a), self._dig(b))])

    def _neg(self, a):
        return self._num([(-x) % self.q for x in self._dig(a)])

    def _polmulmod(self, x, y, mod):
        k = self.k
        r = [0] * (2 * k)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                r[i + j] = (r[i + j] + a * b) % self.q
        for i in range(2 * k - 1, k - 1, -1):
            c = r[i]
            if c:
                for j in range(k + 1):
                    r[i - k + j] = (r[i - k + j] - c * mod[j]) % self.q
        return r[:k]

    def _mul(self, a, b):
        return self._num(self._polmulmod(self._dig(a), self._dig(b), self.mod))

    def _irreductible(self):
        """Premier unitaire irréductible de degré k : aucun diviseur unitaire de degré 1..k/2."""
        q, k = self.q, self.k
        if k == 1:
            return [0, 1]
        def reste(num, den):
            r = num[:]
            dd = len(den) - 1
            for i in range(len(r) - 1, dd - 1, -1):
                c = r[i]
                if c:
                    for j in range(dd + 1):
                        r[i - dd + j] = (r[i - dd + j] - c * den[j]) % q
            return r[:dd]
        for coefs in itertools.product(range(q), repeat=k):
            mod = list(coefs) + [1]
            bon = True
            for e in range(1, k // 2 + 1):
                for c2 in itertools.product(range(q), repeat=e):
                    if not any(reste(mod, list(c2) + [1])):
                        bon = False
                        break
                if not bon:
                    break
            if bon:
                return mod
        raise RuntimeError("pas d'irréductible")

    def plonge(self, c):
        return c % self.q  # F_q dans F_{q^k} : constantes


def rang_mat(F, M):
    A = [row[:] for row in M]
    r = 0
    ncol = len(A[0]) if A else 0
    for c in range(ncol):
        k = next((i for i in range(r, len(A)) if A[i][c]), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        iv = F.inv[A[r][c]]
        A[r] = [F.mul[iv][x] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [F.sub[x][F.mul[f][y]] for x, y in zip(A[i], A[r])]
        r += 1
    return r


def tranches(T, d, t):
    """Tranches A (a_t = 0) et B (a_t = 1), tenseurs d'ordre d-1 (indices des autres modes dans l'ordre)."""
    A, B = [], []
    for j in range(2 ** (d - 1)):
        # réinsérer le bit t
        lo = j & ((1 << t) - 1)
        hi = j >> t
        i0 = lo | (hi << (t + 1))
        A.append(T[i0])
        B.append(T[i0 | (1 << t)])
    return A, B


def rang_le2(F, T, d):
    """Rang <= 2 sur la clôture algébrique, pour un tenseur 2^d à coefficients dans F."""
    if not any(T):
        return True
    for t in range(d):
        A, B = tranches(T, d, t)
        if rang_mat(F, [A, B]) == 2:
            break
    else:
        return True  # tous les aplatissements 1|reste de rang <= 1 : rang <= 1
    if d - 1 == 1:
        return True
    vecs = []
    for u in range(d - 1):
        A0, A1 = tranches(A, d - 1, u)
        B0, B1 = tranches(B, d - 1, u)
        m = len(A0)
        for c in range(m):
            for c2 in range(c + 1, m):
                mul, sub, add = F.mul, F.sub, F.add
                ss = sub[mul[A0[c]][A1[c2]]][mul[A0[c2]][A1[c]]]
                tt = sub[mul[B0[c]][B1[c2]]][mul[B0[c2]][B1[c]]]
                st = sub[add[mul[A0[c]][B1[c2]]][mul[B0[c]][A1[c2]]]][add[mul[A0[c2]][B1[c]]][mul[B0[c2]][A1[c]]]]
                if ss or st or tt:
                    vecs.append([ss, st, tt])
    if not vecs:
        return True
    r = rang_mat(F, vecs)
    if r >= 2:
        return False
    ss, st, tt = vecs[0]
    quatre = F.plonge(4)
    disc = F.sub[F.mul[st][st]][F.mul[quatre][F.mul[ss][tt]]]
    return disc != 0


_CACHE = {}


def extension(q, k0, j):
    """F_{q^(k0 j)} et le plongement de F_{q^k0} (k0 in {1, 2}), mis en cache."""
    if (q, k0, j) not in _CACHE:
        _CACHE[(q, k0, j)] = _extension(q, k0, j)
    return _CACHE[(q, k0, j)]


def _extension(q, k0, j):
    G = GF(q, k0 * j)
    if k0 == 1:
        return G, (lambda c: c % q)
    assert q == 2 and k0 == 2
    om = next(x for x in range(G.n) if G.add[G.add[G.mul[x][x]][x]][1] == 0)
    return G, (lambda c: G.add[c & 1][G.mul[c >> 1][om]])


def contraction_W3(T, q, kmax=4, k0=1):
    """Plus petit j tel qu'une contraction d'un mode par phi dans F_{q^(k0 j)}^2 donne l'orbite de W_3."""
    for k in range(1, kmax + 1):
        F, emb = extension(q, k0, k)
        Tk = [emb(x) for x in T]
        phis = [(1, s) for s in range(F.n)] + [(0, 1)]
        for t in range(4):
            A, B = tranches(Tk, 4, t)
            for (a, b) in phis:
                X = [F.add[F.mul[a][x]][F.mul[b][y]] for x, y in zip(A, B)]
                if not rang_le2(F, X, 3):
                    return k, t, (a, b)
    return None


def regroupement_W3(T, q):
    """Regroupe deux modes (dimension 4) et applique F_q^4 -> F_q^2 (rang 2) ; cherche l'orbite de W_3."""
    F = GF(q, 1)
    paires = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    vecs4 = [v for v in itertools.product(range(q), repeat=4) if any(v)]
    for (s, u) in paires:
        autres = [t for t in range(4) if t not in (s, u)]
        # tenseur 2 x 2 x 4 : modes autres[0], autres[1], (s,u)
        X = {}
        for i in range(16):
            a = [(i >> t) & 1 for t in range(4)]
            X[(a[autres[0]], a[autres[1]], a[s] + 2 * a[u])] = T[i]
        for r1 in vecs4:
            for r2 in vecs4:
                if rang_mat(F, [list(r1), list(r2)]) < 2:
                    continue
                Y = [0] * 8
                for b0 in range(2):
                    for b1 in range(2):
                        for c, r in enumerate((r1, r2)):
                            Y[b0 + 2 * b1 + 4 * c] = sum(r[j] * X[(b0, b1, j)] for j in range(4)) % q
                if not rang_le2(F, Y, 3):
                    return (s, u, r1, r2)
    return None


def main():
    q = int(sys.argv[1])
    k0 = 1
    if q == 4:
        q, k0 = 2, 2
    F = GF(q, k0)
    tens = [[int(ch) for ch in line.strip()] for line in open(sys.argv[2]) if line.strip()]
    stats = Counter()
    exemples = {}
    sans = []
    for T in tens:
        if rang_le2(F, T, 4):
            stats["rang <= 2"] += 1
            continue
        c = contraction_W3(T, q, k0=k0)
        if c:
            stats["rang > 2, contraction vers W3 sur F_{(base)^%d}" % c[0]] += 1
            exemples.setdefault(c[0], (T, c))
            continue
        g = regroupement_W3(T, q) if k0 == 1 else None
        if g:
            stats["rang > 2, regroupement vers W3 sur F_q"] += 1
            continue
        stats["rang > 2, SANS contraction trouvée"] += 1
        sans.append(T)
    print("base F_%d : %d tenseurs à aplatissements de rang <= 2" % (q ** k0, len(tens)))
    for k, v in sorted(stats.items()):
        print("  %-55s %d" % (k, v))
    for k, (T, c) in sorted(exemples.items()):
        print("  exemple k=%d : %s ; mode %d, phi %s" % (k, "".join(map(str, T)), c[1], c[2]))
    for T in sans[:20]:
        print("  SANS : %s" % "".join(map(str, T)))
    if "--tous" in sys.argv and q == 2:
        # critère du degré 2d sur les 2^16 tenseurs de F_2, comparé au rang sur la clôture
        import dual_universel
        dims = [2, 2, 2, 2]
        idx = list(itertools.product(range(2), repeat=4))
        bilan = Counter()
        for x in range(2 ** 16):
            T = [(x >> i) & 1 for i in range(16)]
            Td = {}
            for i in range(16):
                if T[i]:
                    Td[tuple((i >> t) & 1 for t in range(4))] = 1
            c2d = dual_universel.critere_2d(dims, Td, F_)
            r2 = rang_le2(F, T, 4)
            bilan[(r2, c2d)] += 1
        print("  F_2, 2^16 tenseurs : (rang<=2, certificat de degré 8) -> effectif : %s" % dict(bilan))


if __name__ == "__main__":
    import ns2
    F_ = None
    if len(sys.argv) > 1:
        F_ = ns2.Fp(int(sys.argv[1]))
    main()
