"""CYC-0096, explorateur B : degré exact du Nullstellensatz des équations de décomposition
en deux termes (variables libres, sans axiome booléen), avec certificat et témoin dual.

Variables V[t][a][i], t mode, a indice, i terme (0 ou 1).
Équations f_alpha = P^0_alpha + P^1_alpha - T_alpha, avec P^i_alpha = prod_t V[t][alpha_t][i].

Réduction par graduation (valable sur tout anneau commutatif) : on note Lambda le réseau
engendré par les exposants de P^0_alpha et P^1_alpha pour T_alpha != 0, et par les différences
exp(P^0_alpha) - exp(P^1_alpha) pour T_alpha = 0. Toute forme linéaire entière w nulle sur Lambda
est une graduation de F[V] pour laquelle chaque f_alpha est homogène, de classe w(P^0_alpha).
Si sum g_alpha f_alpha = 1, la composante de classe 0 donne un certificat dont chaque monôme de
g_alpha est de classe -w(f_alpha), sans hausse de degré. En particulier (graduation par blocs
(t, i)) les multiplicateurs ont même degré c_0 dans chaque bloc (t, 0) et même degré c_1 dans
chaque bloc (t, 1) : deg g = d (c_0 + c_1), donc D_F(T) est un multiple de d.

Systèmes :
  P_j (primal) : certificat de degré <= j d, multiplicateurs m de bidegré c_0 + c_1 <= j - 1 ;
  Q_j (dual)   : forme L sur les monômes de classe 0, de bidegré <= j, L(1) = 1,
                 L(m f_alpha) = 0 pour tout multiplicateur admissible de P_j.
Exactement l'un des deux est résoluble. D_F(T) = d * min{ j : P_j résoluble }.
"""
import itertools
import sys
from fractions import Fraction

# ---------------------------------------------------------------- corps

class Fp:
    def __init__(self, p):
        self.p = p
        self.nom = "F_%d" % p
    def norm(self, x):
        return x % self.p
    def inv(self, x):
        return pow(x, self.p - 2, self.p)
    def zero(self, x):
        return x % self.p == 0


class Q:
    def __init__(self):
        self.p = 0
        self.nom = "Q"
    def norm(self, x):
        return Fraction(x)
    def inv(self, x):
        return 1 / Fraction(x)
    def zero(self, x):
        return x == 0


def corps(s):
    return Q() if s in ("Q", "0") else Fp(int(s))

# ---------------------------------------------------------------- témoins

def e(k, n):
    v = [0] * n
    v[k] = 1
    return v


def tens_rang1(vecs):
    T = {}
    for idx in itertools.product(*[range(len(v)) for v in vecs]):
        c = 1
        for v, a in zip(vecs, idx):
            c *= v[a]
        if c:
            T[idx] = c
    return T


def somme(*Ts):
    R = {}
    for T in Ts:
        for k, v in T.items():
            R[k] = R.get(k, 0) + v
    return {k: v for k, v in R.items() if v}


def W_d(d, n3=None):
    dims = [2] * d
    if n3:
        dims[-1] = n3
    terms = []
    for t in range(d):
        vecs = [e(0, dims[s]) for s in range(d)]
        vecs[t] = e(1, dims[t])
        terms.append(tens_rang1(vecs))
    return dims, somme(*terms)


def temoin(nom):
    if nom == "I3":
        return [3, 3], somme(*[tens_rang1([e(k, 3), e(k, 3)]) for k in range(3)])
    if nom == "W":
        return W_d(3)
    if nom == "Wc":
        return W_d(3, n3=3)
    if nom == "S":
        u = [1, 1]
        return [2, 2, 3], somme(tens_rang1([e(0, 2), e(0, 2), e(0, 3)]),
                                tens_rang1([e(1, 2), e(1, 2), e(1, 3)]),
                                tens_rang1([u, u, e(2, 3)]))
    if nom == "U3":
        return [3, 3, 3], somme(*[tens_rang1([e(k, 3)] * 3) for k in range(3)])
    if nom.startswith("W") and nom[1:].isdigit():
        return W_d(int(nom[1:]))
    if nom == "I4":
        return [4, 4], somme(*[tens_rang1([e(k, 4), e(k, 4)]) for k in range(4)])
    if nom == "U4":
        return [4, 4, 4], somme(*[tens_rang1([e(k, 4)] * 3) for k in range(4)])
    if nom == "I2":  # contrôle : rang 2, aucun certificat
        return [2, 2], somme(*[tens_rang1([e(k, 2), e(k, 2)]) for k in range(2)])
    raise ValueError(nom)

# ---------------------------------------------------------------- problème

def noyau_rationnel(rows, n):
    """Base entière du noyau {w : r . w = 0 pour r dans rows}."""
    M = [[Fraction(x) for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(n):
        k = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = 1 / M[r][c]
        M[r] = [x * iv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    libres = [c for c in range(n) if c not in piv]
    base = []
    for fcol in libres:
        w = [Fraction(0)] * n
        w[fcol] = Fraction(1)
        for i, pc in enumerate(piv):
            w[pc] = -M[i][fcol]
        den = 1
        for x in w:
            den = den * x.denominator // __import__("math").gcd(den, x.denominator)
        base.append([int(x * den) for x in w])
    return base


class Probleme:
    def __init__(self, dims, T, graduation_fine=True, r=2):
        self.r = r  # nombre de termes (2 dans l'énoncé ; r >= 3 pour la question 4)
        self.dims = list(dims)
        self.d = len(dims)
        self.T = dict(T)
        self.var = {}
        for t in range(self.d):
            for a in range(dims[t]):
                for i in range(r):
                    self.var[(t, a, i)] = len(self.var)
        self.nv = len(self.var)
        self.alphas = list(itertools.product(*[range(n) for n in dims]))
        self.Pexp = {}
        for al in self.alphas:
            for i in range(r):
                v = [0] * self.nv
                for t in range(self.d):
                    v[self.var[(t, al[t], i)]] += 1
                self.Pexp[(al, i)] = tuple(v)
        gens = []
        for al in self.alphas:
            if self.T.get(al, 0):
                for i in range(r):
                    gens.append(self.Pexp[(al, i)])
            else:
                for i in range(1, r):
                    gens.append(tuple(x - y for x, y in zip(self.Pexp[(al, 0)], self.Pexp[(al, i)])))
        if graduation_fine:
            self.W = noyau_rationnel(gens, self.nv)
        else:  # graduation par blocs (t, i) seulement
            self.W = self._poids_blocs()
        for g in gens:
            assert all(sum(w[k] * g[k] for k in range(self.nv)) == 0 for w in self.W)

    def _poids_blocs(self):
        W = []
        for i in range(self.r):
            for t in range(1, self.d):
                w = [0] * self.nv
                for a in range(self.dims[0]):
                    w[self.var[(0, a, i)]] += 1
                for a in range(self.dims[t]):
                    w[self.var[(t, a, i)]] -= 1
                W.append(w)
        return W

    def classe(self, m):
        return tuple(sum(w[k] * m[k] for k in range(self.nv) if m[k]) for w in self.W)

    def monomes_bideg(self, *cs):
        blocs = []
        for t in range(self.d):
            for i, c in enumerate(cs):
                blocs.append([(t, i, ms) for ms in itertools.combinations_with_replacement(range(self.dims[t]), c)])
        out = []
        for choix in itertools.product(*blocs):
            v = [0] * self.nv
            for (t, i, ms) in choix:
                for a in ms:
                    v[self.var[(t, a, i)]] += 1
            out.append(tuple(v))
        return out

    def multiplicateurs(self, j):
        """Liste des colonnes (m, alpha) de P_j, m de classe -classe(f_alpha), bidegré <= j-1."""
        parclasse = {}
        for cs in itertools.product(range(j), repeat=self.r):
            if sum(cs) <= j - 1:
                for m in self.monomes_bideg(*cs):
                    parclasse.setdefault(self.classe(m), []).append(m)
        cols = []
        for al in self.alphas:
            cf = self.classe(self.Pexp[(al, 0)])
            cible = tuple(-x for x in cf)
            for m in parclasse.get(cible, []):
                cols.append((m, al))
        return cols

    def produit(self, m, al):
        """m * f_alpha comme liste (monôme, coef entier)."""
        out = [(tuple(x + y for x, y in zip(m, self.Pexp[(al, i)])), 1) for i in range(self.r)]
        if self.T.get(al, 0):
            out.append((m, -self.T[al]))
        return out

# ---------------------------------------------------------------- solveur creux

def resoudre(eqs, K, ordre_var=None):
    """eqs : liste de (dict var -> coef, rhs). Renvoie un dict solution, ou None (incompatible).
    Élimination en ligne ; pivots réduits par rapport aux pivots antérieurs."""
    import heapq
    pivrow = {}   # var -> (rang, dict, rhs) ; dict normalisé, coef du pivot = 1
    rang_de = {}
    ordre = []
    occ = {}
    for r, _ in eqs:
        for v in r:
            occ[v] = occ.get(v, 0) + 1
    for (r0, b0) in eqs:
        r = {v: K.norm(c) for v, c in r0.items() if not K.zero(c)}
        b = K.norm(b0)
        tas = [rang_de[v] for v in r if v in rang_de]
        heapq.heapify(tas)
        vus = set(tas)
        while tas:
            k = heapq.heappop(tas)
            v = ordre[k]
            c = r.get(v)
            if c is None or K.zero(c):
                r.pop(v, None)
                continue
            row, rb = pivrow[v]
            for w, cw in row.items():
                nv = K.norm(r.get(w, 0) - c * cw)
                if K.zero(nv):
                    r.pop(w, None)
                else:
                    r[w] = nv
                    if w in rang_de and rang_de[w] not in vus:
                        vus.add(rang_de[w])
                        heapq.heappush(tas, rang_de[w])
            b = K.norm(b - c * rb)
        if not r:
            if K.zero(b):
                continue
            return None
        # pivot : variable la moins fréquente (Markowitz grossier), puis ordre fixe
        v = min(r, key=lambda x: (occ.get(x, 0), ordre_var(x) if ordre_var else 0))
        iv = K.inv(r[v])
        row = {w: K.norm(c * iv) for w, c in r.items()}
        rang_de[v] = len(ordre)
        ordre.append(v)
        pivrow[v] = (row, K.norm(b * iv))
    x = {}
    for v in reversed(ordre):
        row, rb = pivrow[v]
        s = rb
        for w, c in row.items():
            if w != v and w in x:
                s = s - c * x[w]
        x[v] = K.norm(s)
    return {v: c for v, c in x.items() if not K.zero(c)}


def primal(pb, j, K):
    cols = pb.multiplicateurs(j)
    lignes = {}
    for ci, (m, al) in enumerate(cols):
        for mu, c in pb.produit(m, al):
            r = lignes.setdefault(mu, {})
            r[ci] = r.get(ci, 0) + c
    zero = tuple([0] * pb.nv)
    eqs = [(r, 1 if mu == zero else 0) for mu, r in lignes.items()]
    if zero not in lignes:
        return None, len(cols), len(lignes)
    sol = resoudre(eqs, K)
    if sol is None:
        return None, len(cols), len(lignes)
    cert = {}
    for ci, c in sol.items():
        m, al = cols[ci]
        cert.setdefault(al, {})[m] = c
    return cert, len(cols), len(lignes)


def dual(pb, j, K):
    cols = pb.multiplicateurs(j)
    zero = tuple([0] * pb.nv)
    eqs = [({zero: 1}, 1)]
    inc = set()
    for (m, al) in cols:
        r = {}
        for mu, c in pb.produit(m, al):
            r[mu] = r.get(mu, 0) + c
            inc.add(mu)
        eqs.append((r, 0))
    sol = resoudre(eqs, K)
    return sol, len(inc), len(eqs)

# ---------------------------------------------------------------- vérifications indépendantes

def verifier_certificat(pb, cert, K, D):
    """Développe sum g_alpha f_alpha monôme par monôme ; vérifie = 1 et degrés <= D."""
    poly = {}
    dmax = 0
    for al, g in cert.items():
        for m, c in g.items():
            dm = sum(m) + pb.d
            dmax = max(dmax, dm)
            termes = [(tuple(x + y for x, y in zip(m, pb.Pexp[(al, i)])), 1) for i in range(pb.r)]
            termes.append((m, -pb.T.get(al, 0)))
            for mu, cc in termes:
                if cc:
                    poly[mu] = K.norm(poly.get(mu, 0) + c * cc)
    zero = tuple([0] * pb.nv)
    reste = {mu: c for mu, c in poly.items() if not K.zero(c)}
    ok = (len(reste) == 1 and zero in reste and K.zero(reste[zero] - 1))
    return ok and dmax <= D, dmax


def tous_monomes(nv, dmax):
    for deg in range(dmax + 1):
        for comb in itertools.combinations_with_replacement(range(nv), deg):
            v = [0] * nv
            for k in comb:
                v[k] += 1
            yield tuple(v)


def verifier_dual(pb, L, K, D):
    """Vérifie par force brute, SANS graduation : L(1) = 1 et L(m f_alpha) = 0 pour tout monôme m
    de degré <= D - d et tout alpha (L prolongée par 0). Prouve qu'aucun certificat de degré <= D
    n'existe sur K."""
    zero = tuple([0] * pb.nv)
    if K.zero(L.get(zero, 0) - 1):
        pass
    else:
        return False, 0
    n = 0
    supp_deg = {}
    for mu in L:
        supp_deg.setdefault(sum(mu), set()).add(mu)
    for m in tous_monomes(pb.nv, D - pb.d):
        for al in pb.alphas:
            s = 0
            for mu, c in pb.produit(m, al):
                s = s + c * L.get(mu, 0)
            n += 1
            if not K.zero(s):
                return False, n
    return True, n
