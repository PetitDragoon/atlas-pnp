"""Valeur exacte des jeux de décision et de restitution (algorithmes adaptatifs et aléatoires),
par génération de colonnes : programme linéaire exact en rationnels (simplexe, règle de Bland)
contre meilleure réponse exacte par programmation dynamique sur les arbres.
Entrées : 0 = f nulle (⊥), 1..N = δ_a. Un point = partition des entrées par la valeur de f̂(z)."""
from fractions import Fraction as Fr
import itertools

def simplex_max(rows, nvar):
    """max sum y s.c. rows[i]·y <= 1, y >= 0 (rows à coefficients 0/1). Rend (opt, y)."""
    m = len(rows)
    # tableau : m lignes de contraintes [coeffs | slacks | b], ligne objectif
    T = []
    for i, r in enumerate(rows):
        T.append([Fr(c) for c in r] + [Fr(1 if j == i else 0) for j in range(m)] + [Fr(1)])
    obj = [Fr(-1)] * nvar + [Fr(0)] * m + [Fr(0)]
    basis = [nvar + i for i in range(m)]
    while True:
        piv = None
        for j in range(nvar + m):
            if obj[j] < 0: piv = j; break
        if piv is None: break
        best = None; bi = None
        for i in range(m):
            if T[i][piv] > 0:
                ratio = T[i][-1] / T[i][piv]
                if best is None or ratio < best or (ratio == best and basis[i] < basis[bi]):
                    best = ratio; bi = i
        if bi is None: return None, None  # non borné
        p = T[bi][piv]
        T[bi] = [x / p for x in T[bi]]
        for i in range(m):
            if i != bi and T[i][piv] != 0:
                f = T[i][piv]; T[i] = [a - f * b for a, b in zip(T[i], T[bi])]
        if obj[piv] != 0:
            f = obj[piv]; obj = [a - f * b for a, b in zip(obj, T[bi])]
        basis[bi] = piv
    y = [Fr(0)] * nvar
    for i, b in enumerate(basis):
        if b < nvar: y[b] = T[i][-1]
    return obj[-1], y

class Jeu:
    def __init__(self, N, points, q, mode, adaptatif=True):
        """mode : 'dec' (décision) ou 'rest' (restitution). points : liste de partitions (listes de masques)."""
        self.N = N; self.n_in = N + 1; self.q = q; self.mode = mode; self.adapt = adaptatif
        self.full = (1 << self.n_in) - 1
        # dédoublonner les partitions
        seen = set(); pts = []
        for p in points:
            key = frozenset(p)
            if key not in seen: seen.add(key); pts.append(sorted(p))
        self.points = pts
    def feuille(self, X, w):
        """meilleure réponse en une feuille : (valeur, ensemble des entrées réussies)."""
        if self.mode == 'dec':
            opts = []
            if X & 1: opts.append((w[0], 1))
            rest = X & ~1
            opts.append((sum(w[i] for i in range(1, self.n_in) if rest >> i & 1), rest))
            return max(opts, key=lambda t: t[0])
        else:
            best = (Fr(-1), 0)
            for i in range(self.n_in):
                if X >> i & 1 and w[i] > best[0]: best = (w[i], 1 << i)
            if best[0] < 0: best = (Fr(0), 0)
            return best
    def br(self, w):
        """meilleure réponse à la loi w sur les entrées : (valeur, ensemble des succès)."""
        if self.adapt:
            memo = {}
            def rec(X, k):
                if (X, k) in memo: return memo[(X, k)]
                best = self.feuille(X, w)
                if k > 0:
                    for p in self.points:
                        blocks = [X & b for b in p if X & b]
                        if len(blocks) <= 1: continue
                        v = Fr(0); s = 0
                        for b in blocks:
                            vb, sb = rec(b, k - 1); v += vb; s |= sb
                        if v > best[0]: best = (v, s)
                memo[(X, k)] = best
                return best
            return rec(self.full, self.q)
        else:
            best = self.feuille(self.full, w)
            for k in range(1, self.q + 1):
                for combo in itertools.combinations(range(len(self.points)), k):
                    cells = [self.full]
                    for j in combo:
                        cells = [c & b for c in cells for b in self.points[j] if c & b]
                    v = Fr(0); s = 0
                    for c in cells:
                        vc, sc = self.feuille(c, w); v += vc; s |= sc
                    if v > best[0]: best = (v, s)
            return best
    def valeur(self):
        """probabilité de succès garantie optimale (max sur les algorithmes aléatoires, min sur les entrées)."""
        rows = []
        w = [Fr(1, self.n_in)] * self.n_in
        while True:
            v_br, s = self.br(w)
            row = [1 if s >> i & 1 else 0 for i in range(self.n_in)]
            if rows:
                if v_br <= vcur: return vcur, w
            if row in rows: return vcur, w
            rows.append(row)
            opt, y = simplex_max(rows, self.n_in)
            if opt is None:
                # une entrée n'est jamais réussie par les lignes courantes : poids infini ; on la force
                w = [Fr(1 if all(r[i] == 0 for r in rows) else 0) for i in range(self.n_in)]
                tot = sum(w); w = [x / tot for x in w]; vcur = Fr(0)
                continue
            vcur = 1 / opt
            w = [x / opt for x in y]

def kappa(N, Ds, q):
    """κ_q = max_λ min_a λ(a ∈ U), U réunion d'au plus q membres de Ds (parties de range(N))."""
    unions = set([frozenset()])
    for k in range(1, q + 1):
        for combo in itertools.combinations_with_replacement(range(len(Ds)), k):
            unions.add(frozenset().union(*[Ds[j] for j in combo]))
    unions = list(unions)
    cover = frozenset().union(*unions)
    if len(cover) < N: return Fr(0), unions
    rows = [[1 if a in U else 0 for a in range(N)] for U in unions if U]
    opt, y = simplex_max(rows, N)
    return 1 / opt, unions

def MM(N, points, q):
    """(M_q, M'_q) par programmation dynamique (arbres adaptatifs)."""
    J = Jeu(N, points, q, 'rest')
    memo = {}
    def rec(X, k, force):
        key = (X, k, force)
        if key in memo: return memo[key]
        # feuille
        if (X & 1) and force: best = 0
        else: best = 1 if (X & ~1) else 0
        if k > 0:
            for p in J.points:
                blocks = [X & b for b in p if X & b]
                if len(blocks) <= 1: continue
                v = sum(rec(b, k - 1, force) for b in blocks)
                best = max(best, v)
        memo[key] = best
        return best
    return rec(J.full, q, True), rec(J.full, q, False)

def partition_from(N, D_blocks):
    """D_blocks : liste de blocs (listes d'indices a in 0..N-1) formant D ; renvoie la partition des entrées."""
    D = set(a for b in D_blocks for a in b)
    passive = 1 | sum(1 << (a + 1) for a in range(N) if a not in D)
    return [passive] + [sum(1 << (a + 1) for a in b) for b in D_blocks]
