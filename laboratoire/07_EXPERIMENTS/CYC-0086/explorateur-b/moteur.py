"""CYC-0086, explorateur B : moteur exact des circuits minimaux (bibliothèque standard).

Modèle de CYC-0011 / CYC-0085 : base B2, constantes et sortie sur fil gratuites.

Représentation « normalisée » (justifiée dans le rapport, O1 et O3) :
* dans un circuit minimal de F (C(F) = k >= 1, F != non x_i), les portes lisent
  deux fils distincts non constants, sont non dégénérées et calculent des
  fonctions deux à deux distinctes, aucune égale à une source ;
* le groupe (Z/2)^(k-1) des négations de portes internes (absorbées par les
  lecteurs) agit librement sur R(F) ; chaque orbite a un unique représentant dont
  les portes internes sont normales (valeur 0 en x = 0). r(F) = 2^(k-1) r'(F) ;
* une porte normale h lisant deux fils normaux (u, v) est l'une des cinq
  opérations u&v, u&~v, ~u&v, u|v, u^v ; le nombre de types phi de B2 (à
  orientation fixée) avec phi(u, v) = h est le nombre d'opérations parmi les cinq
  qui donnent h (1, ou 2 si un motif de (u, v) manque).

Une classe de circuit minimal normalisé est donc : l'ensemble T de ses k fonctions
(F en sortie), et pour chaque porte un « choix » (fil1, fil2, opération), le tout
sans cycle. Tout câblage sans cycle de T dont la sortie est F est un circuit
minimal (sinon C(F) < k), et deux câblages distincts sont deux classes distinctes.

Énumération des ensembles T (orbites sous G = permutations et translations des
entrées) : T = S u {F}, S calculable de taille k-1, S = S' u {g} avec S' état
canonique de niveau k-2 ; F lit g. Chaque S est obtenu une fois par
décomposition (S \\ h, h) admissible ; on pondère par 1/rem(S).
"""
import itertools
import os
import time

# base : 'B2' (défaut, dix types non dégénérés) ou 'ET' (huit types « ET » seulement)
BASE = os.environ.get('PNP_BASE', 'B2')
from math import comb


def tables_entrees(n):
    N = 1 << n
    xs = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        xs.append(t)
    return xs


# opérations normales sur (u, v) : code -> (a, b, c) de phi(y,z) = (y^a)(z^b)^c, ou XOR
OPS_ABC = {0: (0, 0, 0), 1: (0, 1, 0), 2: (1, 0, 0), 3: (1, 1, 1)}


class Moteur:
    def __init__(self, n):
        self.n = n
        self.N = N = 1 << n
        self.FULL = (1 << N) - 1
        self.X = tables_entrees(n)
        self.nb = (N + 7) // 8
        # groupe G : x -> pi(x) ^ a ; tables d'action par octets
        self.G = []
        for pi in itertools.permutations(range(n)):
            for a in range(N):
                perm = []
                for x in range(N):
                    y = 0
                    for i in range(n):
                        if (x >> i) & 1:
                            y |= 1 << pi[i]
                    perm.append(y ^ a)
                self.G.append(perm)
        self.act = []
        for perm in self.G:
            tabs = []
            for b in range(self.nb):
                single = [1 << perm[8 * b + q] if 8 * b + q < N else 0 for q in range(8)]
                lut = [0] * 256
                for v in range(1, 256):
                    low = v & (-v)
                    lut[v] = lut[v ^ low] | single[low.bit_length() - 1]
                tabs.append(lut)
            self.act.append(tabs)
        self._min = {}     # f -> min de l'orbite (cache par orbite entière)
        self._args = {}    # f -> liste des s avec agir(s, f) = min

    def norm(self, f):
        return f ^ self.FULL if f & 1 else f

    def agir(self, s, f):
        tabs = self.act[s]
        r = 0
        b = 0
        while f:
            r |= tabs[b][f & 255]
            f >>= 8
            b += 1
        return self.norm(r)

    def ops(self, u, v):
        F = self.FULL
        if BASE == 'ET':
            return (u & v, u & (v ^ F), (u ^ F) & v, u | v)
        return (u & v, u & (v ^ F), (u ^ F) & v, u | v, u ^ v)

    def orbite_min(self, f):
        m = self._min.get(f)
        if m is None:
            imgs = [self.agir(s, f) for s in range(len(self.G))]
            m = min(imgs)
            for h in imgs:
                self._min[h] = m
            self._args[f] = [s for s, h in enumerate(imgs) if h == m]
        return m

    def args(self, f):
        a = self._args.get(f)
        if a is None:
            m = self.orbite_min(f)
            a = self._args.get(f)
            if a is None:
                a = [s for s in range(len(self.G)) if self.agir(s, f) == m]
                self._args[f] = a
        return a

    def taille_orbite(self, f):
        """|orbite de f| sous G (fonctions normales)."""
        return len(self.G) // len(self.args(f))

    def canon(self, etat):
        """(forme canonique, |stabilisateur|) d'un ensemble de fonctions normales."""
        m0 = min(self.orbite_min(f) for f in etat)
        cands = set()
        for f in etat:
            if self.orbite_min(f) == m0:
                cands.update(self.args(f))
        best = None
        cnt = 0
        for s in cands:
            t = tuple(sorted(self.agir(s, f) for f in etat))
            if best is None or t < best:
                best, cnt = t, 1
            elif t == best:
                cnt += 1
        return best, cnt


def bfs_etats(M, L, journal=print):
    """États canoniques (ensembles calculables de fonctions normales) jusqu'au
    niveau L, avec |stabilisateur| ; coûts exacts des normales jusqu'à L+1."""
    cout = {0: 0}
    for x in M.X:
        cout[x] = 0
    niveaux = [{(): len(M.G)}]
    for l in range(L + 1):
        t0 = time.time()
        suivant = {}
        nouveaux = set()
        stocker = l < L
        for etat in niveaux[-1]:
            fils = list(M.X) + list(etat)
            present = set(fils)
            present.add(0)
            vus = set()
            for i in range(len(fils)):
                u = fils[i]
                for j in range(i + 1, len(fils)):
                    v = fils[j]
                    for g in M.ops(u, v):
                        if g in present or g in vus:
                            continue
                        vus.add(g)
                        nouveaux.add(g)
                        if stocker:
                            c, st = M.canon(etat + (g,))
                            suivant[c] = st
        nb = 0
        for g in nouveaux:
            if g not in cout:
                M.orbite_min(g)
                # fermeture sous G : l'orbite entière a le même coût
                for s in range(len(M.G)):
                    h = M.agir(s, g)
                    if h not in cout:
                        cout[h] = l + 1
                        nb += 1
        journal(f"  n={M.n} niveau {l+1}: etats lus {len(niveaux[-1])}, normales de cout {l+1}: {nb}, "
                f"etats suivants {len(suivant)}, {time.time()-t0:.1f}s")
        if stocker:
            niveaux.append(suivant)
    return niveaux, cout


# ----------------------------------------------------------------------------
# profil et translations
# ----------------------------------------------------------------------------

class Profil:
    """pi(e) pour e quelconque et ses translatées e o tau_a, via l'ANF."""

    def __init__(self, n):
        self.n = n
        self.N = N = 1 << n
        self.mons = [S for S in range(N) if bin(S).count('1') in (2, 3)]
        self.idx = {S: i for i, S in enumerate(self.mons)}
        self.dim = len(self.mons)
        assert self.dim == comb(n, 2) + comb(n, 3)
        self.masks = []
        for i in range(n):
            mk = 0
            for x in range(N):
                if not (x >> i) & 1:
                    mk |= 1 << x
            self.masks.append(mk)
        # M[a][T] : projection sur les degrés 2 et 3 de prod_{i in T} (x_i + a_i)
        nb = (N + 7) // 8
        self.nb = nb
        self.lut = []
        for a in range(N):
            MT = []
            for T in range(N):
                r = 0
                # S subset T, T \ S subset a
                S = T
                while True:
                    if (T & ~S) & ~a == 0 and S in self.idx:
                        r |= 1 << self.idx[S]
                    if S == 0:
                        break
                    S = (S - 1) & T
                MT.append(r)
            tabs = []
            for b in range(nb):
                single = [MT[8 * b + q] if 8 * b + q < N else 0 for q in range(8)]
                lut = [0] * 256
                for v in range(1, 256):
                    low = v & (-v)
                    lut[v] = lut[v ^ low] ^ single[low.bit_length() - 1]
                tabs.append(lut)
            self.lut.append(tabs)

    def anf(self, f):
        for i in range(self.n):
            f ^= (f & self.masks[i]) << (1 << i)
        return f

    def pi_a(self, a, coeffs):
        tabs = self.lut[a]
        r = 0
        b = 0
        while coeffs:
            r ^= tabs[b][coeffs & 255]
            coeffs >>= 8
            b += 1
        return r

    def pi(self, f):
        return self.pi_a(0, self.anf(f))


def rang(vecs):
    base = []
    for v in vecs:
        for b in base:
            v = min(v, v ^ b)
        if v:
            base.append(v)
    return len(base)


def nb_essentielles(M, f):
    c = 0
    for i in range(M.n):
        s = 1 << i
        mk = 0
        for x in range(M.N):
            if not (x >> i) & 1:
                mk |= 1 << x
        if ((f >> s) ^ f) & mk:
            c += 1
    return c
