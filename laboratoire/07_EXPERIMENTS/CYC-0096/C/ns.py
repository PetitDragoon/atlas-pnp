#!/usr/bin/env python3
"""CYC-0096, explorateur C.  Degré du Nullstellensatz des équations
f_a = sum_{i=1,2} prod_t V^{(t)}_{a_t,i} - T_a   (aucun axiome booléen).

Réduction prouvée (graduation) : on peut supposer chaque multiplicateur g_a
homogène de degré -deg(f_a) pour la graduation par le tore diagonal maximal
qui rend tous les f_a homogènes.  En particulier g_a est « équilibré » :
ses monômes sont des produits de k blocs de rang un, deg g_a = k d, et le
degré du certificat est D = (K+1) d où K = max k.

Ce module construit le système linéaire tronqué au niveau K et le résout
exactement, soit modulo p, soit sur Q (fractions), dans les deux sens :
  - primal : certificat sum g_a f_a = 1 ;
  - dual   : forme linéaire lambda sur les monômes, nulle sur tous les
             mu * f_a (mu admissible, deg mu <= K d) et valant 1 sur 1.
Aucune dépendance hors bibliothèque standard.
"""
import itertools, sys, time, json
from fractions import Fraction

# ---------------------------------------------------------------- tenseurs
def e(i):
    return i  # indices 0-based

def tensor_from_terms(dims, terms):
    """terms : liste de (coef, [vecteurs]) ; vecteur = dict indice->coef."""
    T = {}
    for c, vecs in terms:
        for idx in itertools.product(*[list(v.items()) for v in vecs]):
            a = tuple(k for k, _ in idx)
            val = c
            for _, x in idx:
                val *= x
            T[a] = T.get(a, 0) + val
    return {a: v for a, v in T.items() if v != 0}

def witness(name):
    E = lambda i: {i: 1}
    if name == 'I3':
        return [3, 3], {(0, 0): 1, (1, 1): 1, (2, 2): 1}
    if name == 'W':
        return [2, 2, 2], {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if name == 'Wc':
        return [2, 2, 3], {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if name == 'S':
        return [2, 2, 3], tensor_from_terms([2, 2, 3], [
            (1, [E(0), E(0), E(0)]), (1, [E(1), E(1), E(1)]),
            (1, [{0: 1, 1: 1}, {0: 1, 1: 1}, E(2)])])
    if name == 'U3':
        return [3, 3, 3], {(i, i, i): 1 for i in range(3)}
    if name[0] == 'W' and name[1:].isdigit():
        d = int(name[1:])
        T = {}
        for t in range(d):
            a = [0] * d
            a[t] = 1
            T[tuple(a)] = 1
        return [2] * d, T
    if name == 'I4':
        return [4, 4], {(i, i): 1 for i in range(4)}
    if name == 'M224':   # sum_{a,b} e_a (x) e_b (x) e_{2a+b} : aplatissement 3 de rang 4
        return [2, 2, 4], {(a, b, 2 * a + b): 1 for a in range(2) for b in range(2)}
    if name == 'W3x1':      # W_3 (x) e1 : ordre 4, format 2x2x2x1
        return [2, 2, 2, 1], {(0, 0, 1, 0): 1, (0, 1, 0, 0): 1, (1, 0, 0, 0): 1}
    raise ValueError(name)

# ---------------------------------------------------------------- corps
class Fp:
    def __init__(self, p):
        self.p = p
    def norm(self, x):
        return x % self.p
    def inv(self, x):
        return pow(x, self.p - 2, self.p)
    def zero(self, x):
        return x % self.p == 0
    def __repr__(self):
        return 'F_%d' % self.p

class QQ:
    p = 0
    def norm(self, x):
        return Fraction(x)
    def inv(self, x):
        return 1 / Fraction(x)
    def zero(self, x):
        return x == 0
    def __repr__(self):
        return 'Q'

def field(p):
    return QQ() if p == 0 else Fp(p)

# ---------------------------------------------------------------- solveur
def solve(rows, K):
    """rows : liste de (dict col->coef, rhs).  Renvoie (True, x) ou (False, None).
    Élimination de Gauss creuse exacte sur le corps K."""
    pivrow = {}      # col -> (row, rhs) ; row[col] == 1
    order = {}       # col -> rang d'établissement
    import heapq
    est_col = {}
    n_est = 0
    for r, b in rows:
        row = {c: K.norm(v) for c, v in r.items() if not K.zero(v)}
        rhs = K.norm(b)
        heap = [order[c] for c in row if c in pivrow]
        heapq.heapify(heap)
        seen = set(heap)
        while heap:
            o = heapq.heappop(heap)
            c = est_col[o]
            if c not in row:
                continue
            f = row[c]
            prow, prhs = pivrow[c]
            for c2, v2 in prow.items():
                nv = row.get(c2, 0) - f * v2
                if K.zero(nv):
                    row.pop(c2, None)
                else:
                    row[c2] = K.norm(nv)
                    if c2 in pivrow and order[c2] not in seen:
                        seen.add(order[c2])
                        heapq.heappush(heap, order[c2])
            rhs = K.norm(rhs - f * prhs)
        if not row:
            if not K.zero(rhs):
                return False, None
            continue
        # choisir le pivot : colonne de plus petit indice (déterministe)
        c = min(row)
        f = K.inv(row[c])
        row = {c2: K.norm(v * f) for c2, v in row.items()}
        rhs = K.norm(rhs * f)
        pivrow[c] = (row, rhs)
        order[c] = n_est
        est_col[n_est] = c
        n_est += 1
    x = {}
    for o in range(n_est - 1, -1, -1):
        c = est_col[o]
        row, rhs = pivrow[c]
        s = rhs
        for c2, v2 in row.items():
            if c2 != c and c2 in x:
                s -= v2 * x[c2]
        s = K.norm(s)
        if not K.zero(s):
            x[c] = s
    return True, x

# ---------------------------------------------------------------- système
class System:
    def __init__(self, dims, T, torus=True, r=2):
        self.r = r
        self.dims = dims
        self.d = len(dims)
        self.T = T
        self.var = {}
        for t in range(self.d):
            for a in range(dims[t]):
                for i in range(r):
                    self.var[(t, a, i)] = len(self.var)
        self.nv = len(self.var)
        self.idx = list(itertools.product(*[range(n) for n in dims]))
        self.phi = self._characters() if torus else []

    def mono_rank1(self, a, i):
        return tuple(sorted(self.var[(t, a[t], i)] for t in range(self.d)))

    def expvec(self, m):
        v = [0] * self.nv
        for x in m:
            v[x] += 1
        return v

    def _characters(self):
        # réseau L' engendré par E(a,1),E(a,2) (a dans le support) et
        # E(a,1)-E(a,2) (a hors support) ; caractères = noyau rationnel.
        gens = []
        for a in self.idx:
            us = [self.expvec(self.mono_rank1(a, i)) for i in range(self.r)]
            if a in self.T:
                gens += us
            else:
                gens += [[x - y for x, y in zip(w, us[0])] for w in us[1:]]
        # noyau de gens (vecteurs phi avec gens . phi = 0)
        M = [[Fraction(x) for x in g] for g in gens]
        n = self.nv
        piv = []
        r = 0
        for c in range(n):
            pr = None
            for i in range(r, len(M)):
                if M[i][c] != 0:
                    pr = i
                    break
            if pr is None:
                continue
            M[r], M[pr] = M[pr], M[r]
            f = M[r][c]
            M[r] = [x / f for x in M[r]]
            for i in range(len(M)):
                if i != r and M[i][c] != 0:
                    g = M[i][c]
                    M[i] = [x - g * y for x, y in zip(M[i], M[r])]
            piv.append(c)
            r += 1
        free = [c for c in range(n) if c not in piv]
        basis = []
        for fc in free:
            v = [Fraction(0)] * n
            v[fc] = Fraction(1)
            for i, pc in enumerate(piv):
                v[pc] = -M[i][fc]
            basis.append(v)
        return basis

    def degree(self, m):
        ev = self.expvec(m)
        return tuple(sum(p * x for p, x in zip(phi, ev)) for phi in self.phi)

    def balanced(self, k):
        out = []
        def comps(k, r):
            if r == 1:
                yield (k,)
                return
            for x in range(k + 1):
                for rest in comps(k - x, r - 1):
                    yield (x,) + rest
        for ks in comps(k, self.r):
            per = []
            for t in range(self.d):
                opts = []
                for cs in itertools.product(*[itertools.combinations_with_replacement(
                        range(self.dims[t]), kk) for kk in ks]):
                    opts.append([self.var[(t, a, i)] for i, c in enumerate(cs) for a in c])
                per.append(opts)
            for choice in itertools.product(*per):
                out.append(tuple(sorted(x for part in choice for x in part)))
        return out

    def columns(self, K):
        """Colonnes (mu, a) admissibles avec deg mu = k d, k <= K."""
        cols = []
        for k in range(K + 1):
            for mu in self.balanced(k):
                dm = self.degree(mu) if self.phi else None
                for a in self.idx:
                    if self.phi:
                        da = self.degree(self.mono_rank1(a, 0))
                        if any(x + y != 0 for x, y in zip(dm, da)):
                            continue
                    cols.append((mu, a))
        return cols

    def colvec(self, mu, a):
        v = {}
        for i in range(self.r):
            m = tuple(sorted(mu + self.mono_rank1(a, i)))
            v[m] = v.get(m, 0) + 1
        if a in self.T:
            v[mu] = v.get(mu, 0) - self.T[a]
        return {m: c for m, c in v.items() if c != 0}

def primal(S, K, Kf):
    cols = S.columns(K)
    rowsd = {}
    for j, (mu, a) in enumerate(cols):
        for m, c in S.colvec(mu, a).items():
            rowsd.setdefault(m, {})[j] = c
    rowsd.setdefault((), {})
    mons = sorted(rowsd, key=lambda m: (len(m), m))
    rows = [(rowsd[m], 1 if m == () else 0) for m in mons]
    ok, x = solve(rows, Kf)
    return ok, x, cols, len(mons)

def dual(S, K, Kf):
    cols = S.columns(K)
    monid = {(): 0}
    rows = []
    for (mu, a) in cols:
        r = {}
        for m, c in S.colvec(mu, a).items():
            if m not in monid:
                monid[m] = len(monid)
            r[monid[m]] = c
        rows.append((r, 0))
    rows.append(({0: 1}, 1))
    ok, lam = solve(rows, Kf)
    inv = {v: k for k, v in monid.items()}
    return ok, ({inv[i]: c for i, c in lam.items()} if ok else None), cols, len(monid)

# ---------------------------------------------------------------- vérifs exactes
def verify_certificate(S, cols, x, Kf):
    """Recalcule sum g_a f_a et vérifie = 1 exactement sur Kf ; renvoie le degré."""
    tot = {}
    D = 0
    for j, c in x.items():
        mu, a = cols[j]
        for m, v in S.colvec(mu, a).items():
            tot[m] = Kf.norm(tot.get(m, 0) + c * v)
        D = max(D, len(mu) + S.d)
    tot = {m: v for m, v in tot.items() if not Kf.zero(v)}
    return tot == {(): Kf.norm(1)}, D

def verify_dual(S, K, lam, Kf, alltorus=False):
    """Vérifie lambda(1)=1 et lambda(mu f_a)=0 pour TOUS les monômes mu
    équilibrés de degré <= K d (sans filtre de tore si alltorus) et tout a."""
    S2 = System(S.dims, S.T, torus=False, r=S.r) if alltorus else S
    if Kf.zero(Kf.norm(lam.get((), 0) - 1)):
        pass
    else:
        return False
    for (mu, a) in S2.columns(K):
        s = 0
        for m, c in S2.colvec(mu, a).items():
            s += c * lam.get(m, 0)
        if not Kf.zero(Kf.norm(s)):
            return False
    return True

def tojson(v):
    return str(v)

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('tenseur'); ap.add_argument('K', type=int); ap.add_argument('p', type=int)
    ap.add_argument('mode', nargs='?', default='primal')
    ap.add_argument('--r', type=int, default=2)
    ap.add_argument('--dump', default=None)
    ap.add_argument('--sans-tore', action='store_true')
    A = ap.parse_args()
    name, K, p, mode = A.tenseur, A.K, A.p, A.mode
    dims, T = witness(name)
    S = System(dims, T, torus=not A.sans_tore, r=A.r)
    Kf = field(p)
    t0 = time.time()
    tag = '%s r=%d K=%d D=%d %s' % (name, S.r, K, (K + 1) * S.d, Kf)
    if mode == 'primal':
        ok, x, cols, nr = primal(S, K, Kf)
        print(tag, 'inconnues', len(cols), 'monomes', nr,
              'CERTIFICAT' if ok else 'pas de certificat', '%.2fs' % (time.time() - t0))
        if ok:
            v = verify_certificate(S, cols, x, Kf)
            print('  verification exacte sum g f = 1 :', v[0], ' degre max g*f :', v[1])
            if A.dump:
                data = [{'g_index': list(cols[j][1]), 'monome_mu': [list(k) for k in
                         [ [t,a,i] for (t,a,i),vid in S.var.items() if False]],
                         'mu': [str(z) for z in cols[j][0]], 'coef': tojson(c)} for j, c in x.items()]
                json.dump({'tenseur': name, 'dims': dims, 'T': {str(k): v for k, v in T.items()},
                           'r': S.r, 'corps': str(Kf), 'D': v[1],
                           'variables': {str(vid): list(k) for k, vid in S.var.items()},
                           'certificat': [{'a': list(cols[j][1]), 'mu': list(cols[j][0]),
                                           'coef': tojson(c)} for j, c in sorted(x.items())]},
                          open(A.dump, 'w'), indent=0)
    else:
        ok, lam, cols, nm = dual(S, K, Kf)
        print(tag, 'equations', len(cols) + 1, 'monomes', nm,
              'TEMOIN DUAL' if ok else 'pas de temoin dual', '%.2fs' % (time.time() - t0))
        if ok:
            print('  verification exacte (colonnes filtrees) :', verify_dual(S, K, lam, Kf))
            print('  verification exacte (toutes colonnes equilibrees, sans filtre de tore) :',
                  verify_dual(S, K, lam, Kf, alltorus=True))
            if A.dump:
                json.dump({'tenseur': name, 'dims': dims, 'r': S.r, 'corps': str(Kf),
                           'niveau_K': K, 'degre_refute': (K + 1) * S.d + S.d - 1,
                           'variables': {str(vid): list(k) for k, vid in S.var.items()},
                           'lambda': [{'mono': list(m), 'val': tojson(c)} for m, c in sorted(lam.items())]},
                          open(A.dump, 'w'), indent=0)
