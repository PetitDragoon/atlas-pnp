#!/usr/bin/env python3
"""CYC-0085 · Expérience du rédacteur (phase 6), 4 décembre 2026.

Version 2 (4 décembre 2026, réponse à la critique) : injection à une porte
sous l'hypothèse affaiblie (objection 6) ; distance sur le quotient affine
TV(Phi nu, Phi eta) (objection 7) ; 1 - eta3(E_j) et forme par degré du
corollaire 5 (objection 4) ; lambda_H (objection 3) ; familles T1 et T2 de
la proposition 7' (objection 1). Les valeurs de la version 1 sont inchangées.

Recalcul indépendant, en arithmétique exacte (entiers et fractions), des
quantités du cycle aux petites longueurs : n = 1 à 4 pour tout j, n = 5 pour
j <= 5.

Modèle (CYC-0011) : DAG de portes de la base B2 (16 fonctions binaires),
constantes 0 et 1 gratuites, sortie possible sur un fil, partage libre.
E_j = fonctions distinctes de coût <= j.

Méthode de coût (écrite pour ce programme, sans reprendre le code des
explorateurs) :
* Normalisation. Une fonction est « normale » si F(0) = 0. Dans un circuit
  minimal, on peut remplacer chaque porte par sa version normale (la négation
  s'absorbe dans les portes qui la lisent, B2 étant close par négation des
  entrées et de la sortie). Une porte utile lit deux nœuds normaux distincts
  et calcule alors l'une de cinq fonctions : u&v, u&~v, ~u&v, u|v, u^v.
  Les autres portes sont unaires (constante, fil, négation d'un fil) et
  n'apparaissent pas dans un circuit minimal, sauf F = non x_i (coût 1).
* États. Un état est l'ensemble des fonctions normales calculées par les
  portes ; on ne stocke que des représentants, à l'action près du groupe
  G = {x -> sigma(x) xor a} (permutations et translations des entrées),
  qui préserve le coût. La forme canonique d'un état est la plus petite des
  listes triées de ses images par les |G| éléments (calcul brut, sans
  raccourci).
* Niveaux. N_j (normales de coût <= j, sources exclues) se calcule par un
  pas depuis les états de taille j - 1, par deux pas depuis les états de la
  dernière taille stockée, puis on ferme sous G par ses générateurs
  (transpositions voisines, translations e_i). À n = 4, les normales qui
  restent hors de N_6 sont certifiées de coût 7 par une recherche de circuits
  explicites à 7 portes (un représentant par orbite suffit).
* Coût d'une fonction quelconque : C(F) = C(norm F), sauf F = 1 (coût 0) et
  F = non x_i (coût 1).

Usage : python3 -I experience.py [--sans-n5]
Sorties : sorties/experience_sortie.txt et sorties/tables.csv (dans le
dossier du programme).

Bibliothèque standard seulement. Aucune décision n'est prise en flottants :
les flottants ne servent qu'à l'affichage.
"""
import itertools
import os
import sys
import time
from fractions import Fraction
from collections import Counter

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIES = os.path.join(ICI, 'sorties')

LIGNES = []


def dire(*args):
    s = ' '.join(str(a) for a in args)
    print(s, flush=True)
    LIGNES.append(s)


ECHECS = []


def verifier(cond, message):
    if not cond:
        ECHECS.append(message)
        dire('  ÉCHEC :', message)
    return cond


def fl(x, k=6):
    return f"{float(x):.{k}f}"


# ---------------------------------------------------------------------------
# 1. Cube, groupe, actions par tables d'octets
# ---------------------------------------------------------------------------

class Cube:
    def __init__(self, n):
        self.n = n
        self.N = 1 << n
        self.FULL = (1 << self.N) - 1
        N = self.N
        self.X = [sum(1 << x for x in range(N) if (x >> i) & 1) for i in range(n)]
        self.nchunks = max(1, (N + 7) // 8)
        # Groupe : x -> sigma(x) xor a. L'action sur une table déplace le bit x
        # en position g(x) ; c'est une bijection des tables qui préserve le coût.
        self.elements = []
        for sigma in itertools.permutations(range(n)):
            for a in range(N):
                self.elements.append(self._lut(self._adresse(sigma, a)))
        # Générateurs : transpositions voisines et translations e_i.
        self.generateurs = []
        for i in range(n - 1):
            s = list(range(n))
            s[i], s[i + 1] = s[i + 1], s[i]
            self.generateurs.append(self._lut(self._adresse(tuple(s), 0)))
        for i in range(n):
            self.generateurs.append(self._lut(self._adresse(tuple(range(n)), 1 << i)))
        self.translations = [self._lut(self._adresse(tuple(range(n)), b)) for b in range(N)]
        # Masques pour la transformée de Möbius.
        self.mobius_masques = []
        for i in range(n):
            self.mobius_masques.append((1 << i, sum(1 << x for x in range(N) if not (x >> i) & 1)))

    def _adresse(self, sigma, a):
        N, n = self.N, self.n
        perm = []
        for x in range(N):
            y = 0
            for i in range(n):
                if (x >> i) & 1:
                    y |= 1 << sigma[i]
            perm.append(y ^ a)
        return perm

    def _lut(self, perm):
        luts = []
        for b in range(self.nchunks):
            lut = [0] * 256
            for v in range(256):
                r = 0
                for k in range(8):
                    x = 8 * b + k
                    if x < self.N and (v >> k) & 1:
                        r |= 1 << perm[x]
                lut[v] = r
            luts.append(lut)
        return luts

    @staticmethod
    def agir(luts, f):
        r = 0
        b = 0
        while f:
            r |= luts[b][f & 255]
            f >>= 8
            b += 1
        return r

    def norm(self, f):
        return f ^ self.FULL if f & 1 else f

    def ops(self, u, v):
        F = self.FULL
        return (u & v, u & (v ^ F), (u ^ F) & v, u | v, u ^ v)

    def mobius(self, f):
        for s, M in self.mobius_masques:
            f ^= (f & M) << s
        return f

    def canon(self, etat):
        meilleur = None
        for luts in self.elements:
            t = sorted(self.norm(self.agir(luts, f)) for f in etat)
            if meilleur is None or t < meilleur:
                meilleur = t
        return tuple(meilleur)

    def fermer(self, ens):
        """Ferme un ensemble de fonctions normales sous G (par générateurs)."""
        ens = set(ens)
        pile = list(ens)
        gens = self.generateurs
        agir, norm = self.agir, self.norm
        while pile:
            f = pile.pop()
            for g in gens:
                h = norm(agir(g, f))
                if h not in ens:
                    ens.add(h)
                    pile.append(h)
        return ens

    def orbite(self, f):
        return {self.norm(self.agir(g, f)) for g in self.elements}


# ---------------------------------------------------------------------------
# 2. Coûts exacts
# ---------------------------------------------------------------------------

def enumerer(cube, J, taille_stockee, journal):
    """Renvoie la liste niveaux[j] = N_j (normales non sources de coût <= j),
    pour j = 0..J (ou jusqu'à saturation)."""
    X = cube.X
    sources = set(X) | {0}
    total_normales = 1 << (cube.N - 1)
    niveaux = [set()]
    trouve = set()
    reps = {(): None}           # représentants des états de taille k
    k = 0
    t0 = time.time()
    while k < J:
        nouveaux = set()
        suivants = {}
        stocker = k < taille_stockee
        for etat in reps:
            noeuds = list(X) + list(etat)
            present = sources | set(etat)
            for u, v in itertools.combinations(noeuds, 2):
                for g in cube.ops(u, v):
                    if g in present:
                        continue
                    nouveaux.add(g)
                    if stocker:
                        suivants[cube.canon(etat + (g,))] = None
        trouve |= nouveaux
        trouve = cube.fermer(trouve)
        niveaux.append(set(trouve))
        k += 1
        journal(f"    n={cube.n} niveau {k} (un pas depuis {len(reps)} états) : "
                f"|N_{k}| = {len(trouve)}, {time.time() - t0:.1f} s")
        if len(trouve) + len(sources) == total_normales:
            return niveaux, reps
        if stocker:
            reps = suivants
        else:
            break
    # Deux pas depuis les représentants de taille k (= taille_stockee).
    if k < J:
        nouveaux = set()
        for etat in reps:
            noeuds = list(X) + list(etat)
            present = sources | set(etat)
            for u, v in itertools.combinations(noeuds, 2):
                for g in cube.ops(u, v):
                    if g in present:
                        continue
                    for w in noeuds:
                        for r in cube.ops(g, w):
                            if r not in present and r != g:
                                nouveaux.add(r)
        trouve |= nouveaux
        trouve = cube.fermer(trouve)
        niveaux.append(set(trouve))
        k += 1
        journal(f"    n={cube.n} niveau {k} (deux pas depuis {len(reps)} états) : "
                f"|N_{k}| = {len(trouve)}, {time.time() - t0:.1f} s")
    return niveaux, reps


def certifier(cube, niveaux, reps, journal):
    """Normales hors du dernier niveau : cherche un circuit à
    taille(reps) + 3 portes pour un représentant de chaque orbite."""
    X = cube.X
    sources = set(X) | {0}
    dernier = niveaux[-1]
    R = set(f for f in range(0, 1 << cube.N, 2) if f not in dernier and f not in sources)
    if not R:
        return True, {}
    orbites = []
    vus = set()
    for f in sorted(R):
        if f not in vus:
            o = cube.orbite(f)
            orbites.append(o)
            vus |= o
    journal(f"    certification : {len(R)} normales restantes, {len(orbites)} orbites")
    certifiees = {}
    t0 = time.time()
    restantes = set(range(len(orbites)))
    indice = {}
    for i, o in enumerate(orbites):
        for f in o:
            indice[f] = i
    for etat in reps:
        noeuds = list(X) + list(etat)
        present = sources | set(etat)
        for u, v in itertools.combinations(noeuds, 2):
            for o1, g1 in enumerate(cube.ops(u, v)):
                if g1 in present:
                    continue
                noeuds2 = noeuds + [g1]
                for a, b in itertools.combinations(noeuds2, 2):
                    for o2, g2 in enumerate(cube.ops(a, b)):
                        if g2 in present or g2 == g1:
                            continue
                        for w in noeuds2:
                            for o3, r in enumerate(cube.ops(g2, w)):
                                i = indice.get(r)
                                if i is not None and i in restantes:
                                    restantes.discard(i)
                                    certifiees[i] = (etat, (u, v, o1), (a, b, o2), (w, o3), r)
                                    if not restantes:
                                        journal(f"    toutes les orbites certifiées, {time.time() - t0:.1f} s")
                                        return True, certifiees
    return False, certifiees


def verifier_circuit(cube, etat_portes, F):
    """Rejoue un circuit certifié : vérifie que les portes de l'état se
    construisent dans l'ordre à partir des sources (chaque porte est l'une
    des cinq opérations sur deux nœuds déjà présents), puis la suite."""
    noeuds = set(cube.X) | {0}
    restant = list(etat_portes)
    while restant:
        progres = False
        for g in list(restant):
            ok = any(g in cube.ops(u, v) for u, v in itertools.combinations(sorted(noeuds), 2))
            if ok:
                noeuds.add(g)
                restant.remove(g)
                progres = True
        if not progres:
            return False
    return True


class Couts:
    """Coûts exacts à n entrées, jusqu'au niveau J."""

    def __init__(self, n, J, taille_stockee, journal):
        self.cube = c = Cube(n)
        self.n = n
        t0 = time.time()
        self.niveaux, reps = enumerer(c, J, taille_stockee, journal)
        self.certif = None
        if n == 4 and len(self.niveaux) - 1 < J:
            ok, cert = certifier(c, self.niveaux, reps, journal)
            verifier(ok, "n=4 : certification du niveau 7 incomplète")
            # Rejouer chaque circuit certifié.
            for i, (etat, (u, v, o1), (a, b, o2), (w, o3), r) in cert.items():
                g1 = c.ops(u, v)[o1]
                g2 = c.ops(a, b)[o2]
                verifier(verifier_circuit(c, list(etat) + [g1, g2], None)
                         and c.ops(g2, w)[o3] == r and len(etat) + 3 == 7,
                         f"circuit certifié invalide pour l'orbite {i}")
            self.certif = cert
            tout = set(f for f in range(0, 1 << c.N, 2)) - (set(c.X) | {0})
            self.niveaux.append(tout)
        self.J = len(self.niveaux) - 1
        self.duree = time.time() - t0

    def taille(self, j):
        """|E_j| (fonctions quelconques)."""
        n = self.n
        j = min(j, self.J)
        if j == 0:
            return n + 2
        return 2 + 2 * n + 2 * len(self.niveaux[j])

    def cout(self, F):
        c = self.cube
        if F == 0 or F == c.FULL or F in c.X:
            return 0
        if (F ^ c.FULL) in c.X:
            return 1
        g = c.norm(F)
        for j in range(1, self.J + 1):
            if g in self.niveaux[j]:
                return j
        return None

    def dans(self, F, j):
        c = self.cube
        if F == 0 or F == c.FULL or F in c.X:
            return True
        if (F ^ c.FULL) in c.X:
            return j >= 1
        if j < 1:
            return False
        return c.norm(F) in self.niveaux[min(j, self.J)]

    def elements(self, j):
        """Itère sur E_j (fonctions quelconques)."""
        c = self.cube
        yield 0
        yield c.FULL
        for x in c.X:
            yield x
        if j >= 1:
            for x in c.X:
                yield x ^ c.FULL
            for f in self.niveaux[min(j, self.J)]:
                yield f
                yield f ^ c.FULL


# ---------------------------------------------------------------------------
# 3. Profil, classes, variables inessentielles
# ---------------------------------------------------------------------------

class Profil:
    """Coefficients de degrés 2 et 3 (ordre : paires puis triplets, par
    masque croissant), par tables d'octets sur la forme normale algébrique."""

    def __init__(self, cube):
        n, N = cube.n, cube.N
        self.cube = cube
        self.paires = [s for s in range(N) if bin(s).count('1') == 2]
        self.triplets = [s for s in range(N) if bin(s).count('1') == 3]
        self.coords = self.paires + self.triplets
        self.p, self.t = len(self.paires), len(self.triplets)
        self.L = self.p + self.t
        self.Q = 1 << self.L
        self.index = {s: k for k, s in enumerate(self.coords)}
        self.masqueH = sum(1 << s for s in self.coords)
        self.masqueH2 = sum(1 << s for s in self.paires)
        self.qmask = (1 << self.p) - 1
        self.luts = []
        for b in range(cube.nchunks):
            lut = [0] * 256
            for v in range(256):
                r = 0
                for k in range(8):
                    x = 8 * b + k
                    if x < N and (v >> k) & 1 and x in self.index:
                        r |= 1 << self.index[x]
                lut[v] = r
            self.luts.append(lut)
        # monômes qui contiennent i, par degré
        self.contient = []
        for i in range(n):
            self.contient.append({
                'tous': sum(1 << s for s in range(N) if (s >> i) & 1),
                'deg>=2': sum(1 << s for s in range(N) if (s >> i) & 1 and bin(s).count('1') >= 2),
                'deg>=3': sum(1 << s for s in range(N) if (s >> i) & 1 and bin(s).count('1') >= 3),
            })
        # translation par e_k sur le profil : u_ij += t_ijk (k hors de {i,j})
        self.Tk = []
        for k in range(n):
            lst = []
            for s in self.paires:
                if not (s >> k) & 1:
                    lst.append((self.index[s], self.index[s | (1 << k)]))
            self.Tk.append(lst)
        # lignes cubiques : bits t_{i l s}
        self.ligne_t = []
        for i in range(n):
            self.ligne_t.append(sum(1 << self.index[s] for s in self.triplets if (s >> i) & 1))

    def depuis_anf(self, a):
        r = 0
        b = 0
        luts = self.luts
        while a:
            r |= luts[b][a & 255]
            a >>= 8
            b += 1
        return r

    def translater(self, k, y):
        for a, b in self.Tk[k]:
            if (y >> b) & 1:
                y ^= 1 << a
        return y


def tv_uniforme(compte, total, Q):
    """Variation totale exacte entre la loi (compte/total) et l'uniforme sur Q points."""
    s = 0
    for c in compte.values():
        s += abs(c * Q - total)
    s += (Q - len(compte)) * total
    return Fraction(s, 2 * total * Q)


def kappa(compte, total, Q):
    if len(compte) < Q:
        return Fraction(0)
    return Fraction(Q * min(compte.values()), total)


def fwht(v):
    v = list(v)
    h = 1
    L = len(v)
    while h < L:
        for i in range(0, L, 2 * h):
            for k in range(i, i + h):
                a, b = v[k], v[k + h]
                v[k], v[k + h] = a + b, a - b
        h *= 2
    return v


def sous_ensembles(masque):
    s = masque
    while True:
        yield s
        if s == 0:
            break
        s = (s - 1) & masque


def log2_minorant(y, prec=1 << 12):
    """Rationnel r <= log2(y) à 1/prec près (y entier >= 1)."""
    return Fraction((y ** prec).bit_length() - 1, prec)


def deux_puissance_inf(x, y):
    """Décide exactement 2^x <= y^y pour des entiers x >= 0, y >= 1."""
    if x < y * (y.bit_length() - 1):
        return True
    return (1 << x) <= y ** y


# ---------------------------------------------------------------------------
# 4. Analyse d'une boule E_j
# ---------------------------------------------------------------------------

def analyser(C, j, petits, complet):
    """Statistiques exactes de E_j(n). petits[n'] = Couts à n' < n."""
    cube = C.cube
    n, N, FULL = cube.n, cube.N, cube.FULL
    P = Profil(cube)
    Q = P.Q
    total = C.taille(j)
    cpt = Counter()          # profil complet
    cls = Counter()          # classes modulo H (degrés 2 et 3)
    cls2 = Counter()         # classes modulo H2 (degré 2)
    cls3 = Counter()         # classes modulo H3 (degré 3)
    quot = Counter()         # quotient par les fonctions affines (syndromes)
    deg1 = sum(1 << s for s in range(N) if bin(s).count('1') <= 1)
    deg12 = sum(1 << s for s in range(N) if bin(s).count('1') <= 2)
    masqueH3 = sum(1 << s for s in range(N) if bin(s).count('1') == 3)
    ignore_dernier = 0       # x_{n-1} inessentielle
    ignore_i = [0] * n
    existe = 0
    deg_ = 0                 # Deg : une dérivée D_i F constante
    degp = 0                 # Deg' : une dérivée D_i F de degré <= 1
    zprime = 0               # événement du profil : une ligne cubique nulle
    nb = 0
    for F in C.elements(j):
        nb += 1
        a = cube.mobius(F)
        y = P.depuis_anf(a)
        cpt[y] += 1
        cls[a & ~P.masqueH] += 1
        cls2[a & ~P.masqueH2] += 1
        cls3[a & ~masqueH3] += 1
        quot[a & ~deg1] += 1
        e = False
        d1 = False
        d2 = False
        for i in range(n):
            ci = P.contient[i]
            if not a & ci['tous']:
                ignore_i[i] += 1
                e = True
            if not a & ci['deg>=2']:
                d1 = True
            if not a & ci['deg>=3']:
                d2 = True
        existe += e
        deg_ += d1
        degp += d2
        if n >= 3 and any(not (y & P.ligne_t[i]) for i in range(n)):
            zprime += 1
    verifier(nb == total, f"n={n} j={j} : énumération {nb} != |E_j| {total}")
    ignore_dernier = ignore_i[n - 1]
    R = {'n': n, 'j': j, 'E': total, 'Q': Q, 'profils': len(cpt)}
    R['Delta'] = tv_uniforme(cpt, total, Q)
    R['kappa'] = kappa(cpt, total, Q)
    cq = Counter()
    for y, c in cpt.items():
        cq[y & P.qmask] += c
    R['Delta_quad'] = tv_uniforme(cq, total, 1 << P.p)
    R['kappa_quad'] = kappa(cq, total, 1 << P.p)
    # Proposition 1 de A : TV(nu, eta23) = 1 - eta23(E_j), Delta <= TV
    somme_carres = sum(s * s for s in cls.values())
    R['un_moins_eta23'] = 1 - Fraction(somme_carres, total * Q)
    # calcul direct, classe par classe, avec valeurs absolues
    tv_dir = Fraction(0)
    acc = 0
    for s in cls.values():
        # dans la classe : s tables de E (nu = 1/|E|, eta = s/(|E|Q)), Q - s hors de E
        acc += s * abs(Q - s) + (Q - s) * s
    tv_dir = Fraction(acc, 2 * total * Q)
    R['TV_nu_eta23'] = tv_dir
    Q2 = 1 << P.p
    R['un_moins_eta2'] = 1 - Fraction(sum(s * s for s in cls2.values()), total * Q2)
    R['TV_nu_eta2'] = Fraction(sum(s * abs(Q2 - s) + (Q2 - s) * s for s in cls2.values()), 2 * total * Q2)
    Q3 = 1 << P.t
    R['un_moins_eta3'] = 1 - Fraction(sum(s * s for s in cls3.values()), total * Q3)
    # lambda_H : part de E_j dans les classes complètes modulo H
    R['lambda_H'] = Fraction(sum(s for s in cls.values() if s == Q), total)
    verifier(R['un_moins_eta23'] <= 1 - R['lambda_H'], f"n={n} j={j} : 1 - eta23 > 1 - lambda_H")
    # TV sur le quotient affine : Phi nu contre Phi eta (eta uniformise chaque
    # classe de (Aff + H2)/Aff, c'est-à-dire chaque groupe de 2^p syndromes)
    groupes = Counter()
    vus = Counter()
    for s, c in quot.items():
        groupes[s & ~deg12] += c
        vus[s & ~deg12] += 1
    Q2b = 1 << P.p
    acc = 0
    for s, c in quot.items():
        acc += abs(c * Q2b - groupes[s & ~deg12])
    for g, T in groupes.items():
        acc += (Q2b - vus[g]) * T
    R['TV_quotient'] = Fraction(acc, 2 * total * Q2b)
    cc = Counter()
    for y, c in cpt.items():
        cc[y & ~P.qmask] += c
    R['Delta_cub'] = tv_uniforme(cc, total, Q3)
    verifier(R['Delta_cub'] <= R['un_moins_eta3'], f"n={n} j={j} : Delta_cub > 1 - eta3(E)")
    verifier(R['Delta_quad'] <= R['TV_quotient'] <= R['un_moins_eta2'],
             f"n={n} j={j} : chaîne Delta_quad <= TV quotient <= 1 - eta(E) en défaut")
    verifier(R['TV_nu_eta23'] == R['un_moins_eta23'], f"n={n} j={j} : TV(nu,eta23) != 1 - eta23(E)")
    verifier(R['TV_nu_eta2'] == R['un_moins_eta2'], f"n={n} j={j} : TV(nu,eta) != 1 - eta(E)")
    verifier(R['Delta'] <= R['TV_nu_eta23'], f"n={n} j={j} : Delta > TV(nu,eta23)")
    verifier(R['Delta_quad'] <= R['TV_nu_eta2'], f"n={n} j={j} : Delta_quad > TV(nu,eta)")
    # Variables inessentielles
    R['rho'] = Fraction(ignore_dernier, total)
    R['existe'] = Fraction(existe, total)
    R['Deg'] = Fraction(deg_, total)
    R['Degp'] = Fraction(degp, total)
    R['Zprime'] = Fraction(zprime, total)
    verifier(len(set(ignore_i)) == 1, f"n={n} j={j} : les nu(x_i inessentielle) diffèrent")
    if n - 1 in petits:
        attendu = Fraction(petits[n - 1].taille(j), total)
        verifier(R['rho'] == attendu, f"n={n} j={j} : rho != |E_j(n-1)|/|E_j(n)|")
        # inclusion-exclusion
        ie = Fraction(0)
        for k in range(1, n + 1):
            if n - k == 0:
                tk = 2
            else:
                tk = petits[n - k].taille(j)
            ie += (-1) ** (k + 1) * binom(n, k) * Fraction(tk, total)
        verifier(ie == R['existe'], f"n={n} j={j} : inclusion-exclusion != nu(existe)")
        R['ie_ok'] = (ie == R['existe'])
    verifier(R['rho'] <= R['existe'] <= n * R['rho'], f"n={n} j={j} : encadrement rho <= nu(existe) <= n rho")
    verifier(R['existe'] <= R['Deg'] <= R['Degp'] <= R['Zprime'] or n < 3,
             f"n={n} j={j} : inclusions Ign ⊆ Deg ⊆ Deg' ⊆ Z'")
    # Proposition 3 de C : invariance de la loi du profil par T_k (j >= 1)
    if j >= 1 and n >= 3:
        # loi jointe de (u, (t_S)_{S contient k}) invariante par (u, w) -> (u + w^, w)
        ok = True
        for k in range(n):
            masque_k = P.qmask | P.ligne_t[k]
            marg = Counter()
            for y, c in cpt.items():
                marg[y & masque_k] += c
            if not all(marg.get(P.translater(k, y), 0) == c for y, c in marg.items()):
                ok = False
        verifier(ok, f"n={n} j={j} : loi de (u, t_Theta_k) non invariante par T_k")
        # contrôle négatif : la loi du profil complet n'est pas invariante en général
        R['Tk_complet'] = all(cpt.get(P.translater(k, y), 0) == c for k in range(n) for y, c in cpt.items())
        R['Tk_ok'] = ok
        # corollaire (a) : P(u_ij = 1 | t_ijk = 1) = 1/2
        okA = True
        for k in range(n):
            for ia, ib in P.Tk[k]:
                n_t = sum(c for y, c in cpt.items() if (y >> ib) & 1)
                n_tu = sum(c for y, c in cpt.items() if (y >> ib) & 1 and (y >> ia) & 1)
                if 2 * n_tu != n_t:
                    okA = False
        verifier(okA, f"n={n} j={j} : corollaire (a) faux")
        R['cor_a_ok'] = okA
    if complet and n >= 3:
        # Identités de Fourier, sur tous les caractères (forme générale)
        vec = [0] * Q
        for y, c in cpt.items():
            vec[y] = c
        W = fwht(vec)
        nchk = 0
        okF = True
        for k in range(n):
            hors_theta = ((Q - 1) ^ P.qmask) & ~P.ligne_t[k]
            for y in range(Q):
                if y & hors_theta:
                    continue          # mu doit être inclus dans Theta_k
                lam_evite = 0
                for ia, ib in P.Tk[k]:
                    if (y >> ia) & 1:
                        lam_evite |= 1 << ib
                y2 = y ^ lam_evite
                nchk += 1
                if W[y] != W[y2]:
                    okF = False
        if j >= 1:
            verifier(okF, f"n={n} j={j} : identités de Fourier fausses")
        R['fourier'] = (okF, nchk)
        # biais de u_12 et de t_123
        R['biais_u12'] = Fraction(W[1 << P.index[3]], total)
        R['biais_t123'] = Fraction(W[1 << P.index[7]], total) if n >= 3 else None
        # Vue locale : loi des dérivées en un point uniforme = loi du profil
        lv = Counter()
        Es = None
        for F in C.elements(j):
            for b in range(N):
                G = cube.agir(cube.translations[b], F)
                lv[P.depuis_anf(cube.mobius(G))] += 1
        okL = (len(lv) == len(cpt)) and all(lv[y] == N * c for y, c in cpt.items())
        if j >= 1:
            verifier(okL, f"n={n} j={j} : vue locale différente du profil")
        R['vue_locale'] = okL
        # Clôture de E_j par translations, permutations, négation de la sortie
        Eset = set(C.elements(j))
        okT = all(cube.agir(g, F) in Eset for g in cube.generateurs for F in Eset)
        okN = all((F ^ FULL) in Eset for F in Eset)
        if j >= 1:
            verifier(okT and okN, f"n={n} j={j} : E_j non clos par le groupe")
        R['clos'] = (okT, okN)
    R['_cpt'] = cpt
    R['_cls'] = cls
    return R


def binom(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r


def log2_majorant(y, prec=1 << 12):
    """Rationnel r >= log2(y) à 1/prec près (y entier >= 1)."""
    return Fraction((y ** prec - 1).bit_length(), prec)


# ---------------------------------------------------------------------------
# 5. Contrôles supplémentaires
# ---------------------------------------------------------------------------

def injection_une_porte(C, Cm, j, faible=False):
    """Proposition 5 de A : Psi(G, i) = G(x avec x_i <- x_i xor x_0), pour
    G dans E_{j-1}(n-1) plongée sur les variables 1..n-1 (G ignore x_0),
    x_i essentielle, G sans direction double. Renvoie (nombre d'images,
    somme des ess, injective, toutes dans E_j(n) et dépendent de x_0)."""
    cube = C.cube
    n, N = cube.n, cube.N
    # tau_i : x -> x avec x_i ^= x_0 (involution)
    taus = {}
    for i in range(1, n):
        perm = [x ^ ((x & 1) << i) for x in range(N)]
        taus[i] = cube._lut(perm)
    paires = [(a, b) for a in range(1, n) for b in range(a + 1, n)]
    images = set()
    somme_ess = 0
    ok_dans = True
    ok_dep = True
    nG = 0
    nGprime = 0
    for Gp in Cm.elements(j - 1):
        nG += 1
        G = 0
        for x in range(N):
            if (Gp >> (x >> 1)) & 1:
                G |= 1 << x
        def invariant(d):
            return cube.agir(cube.translations[d], G) == G
        if faible:
            ess = [a for a in range(1, n) if not invariant(1 << a)]
            if any(invariant((1 << a) | (1 << b)) for a in ess for b in ess if a < b):
                continue
        elif any(invariant((1 << a) | (1 << b)) for a, b in paires):
            continue
        nGprime += 1
        for i in range(1, n):
            if invariant(1 << i):
                continue          # x_i inessentielle dans G
            somme_ess += 1
            F = cube.agir(taus[i], G)
            images.add(F)
            if not C.dans(F, j):
                ok_dans = False
            if cube.agir(cube.translations[1], F) == F:
                ok_dep = False
    return {'images': len(images), 'somme_ess': somme_ess, 'injective': len(images) == somme_ess,
            'dans_Ej': ok_dans, 'depend_x0': ok_dep, 'nG': nG, 'nGprime': nGprime}


def controle_7prime(cube):
    """Proposition 7' (contradicteur, objection 1), contrôlée sur toutes les
    fonctions à n donné : (a) R = RM(3, n) et J (au moins une variable
    inessentielle) sont stables par les générateurs de G et par la négation ;
    (b) sur chaque classe F + R, chaque profil est atteint 2^(n+1) fois ;
    (c) tout élément de J a son profil dans la réunion des Z_i, et la loi du
    profil sur J est à distance >= 1 - U(union Z_i) de l'uniforme."""
    n, N = cube.n, cube.N
    P = Profil(cube)
    tout = (1 << N) - 1
    haut = sum(1 << s for s in range(N) if bin(s).count('1') >= 4)
    lignes = [P.depuis_anf(P.contient[i]['tous']) for i in range(n)]

    def dans_R(f):
        return not cube.mobius(f) & haut

    def dans_J(f):
        a = cube.mobius(f)
        return any(not a & P.contient[i]['tous'] for i in range(n))

    stable = True
    classes = Counter()
    profJ = Counter()
    tailleJ = 0
    horsZ = 0
    for f in range(1 << N):
        a = cube.mobius(f)
        y = P.depuis_anf(a)
        classes[(a & haut, y)] += 1
        r, jj = not a & haut, any(not a & P.contient[i]['tous'] for i in range(n))
        for g in cube.generateurs:
            h = cube.agir(g, f)
            if dans_R(h) != r or dans_J(h) != jj:
                stable = False
        h = f ^ tout
        if dans_R(h) != r or dans_J(h) != jj:
            stable = False
        if jj:
            tailleJ += 1
            profJ[y] += 1
            if all(y & lignes[i] for i in range(n)):
                horsZ += 1
    nb_classes = len({c for c, _ in classes})
    uniforme = (all(v == 1 << (n + 1) for v in classes.values())
                and len(classes) == nb_classes * P.Q)
    union = sum(1 for y in range(P.Q) if any(not y & lignes[i] for i in range(n)))
    U_union = Fraction(union, P.Q)
    borne_brute = 1 - n * Fraction(1, 1 << ((n - 1) + binom(n - 1, 2)))
    tvJ = tv_uniforme(profJ, tailleJ, P.Q)
    verifier(stable, f"n={n} : R ou J non stable par G")
    verifier(uniforme, f"n={n} : profil non uniforme sur une classe F + RM(3,n)")
    verifier(horsZ == 0, f"n={n} : un élément de J a son profil hors de l'union des Z_i")
    verifier(tvJ >= 1 - U_union >= borne_brute, f"n={n} : TV(J) < 1 - U(union Z_i)")
    verifier(tailleJ >= 1 << (N // 2), f"n={n} : |J| < 2^(N/2)")
    return {'stable': stable, 'classes': nb_classes, 'uniforme': uniforme, 'J': tailleJ,
            'horsZ': horsZ, 'U_union': U_union, 'borne_brute': borne_brute, 'tvJ': tvJ}


def fragilite_mintermes(C, j):
    """Somme sur F de E_j et x du cube de [F xor e_x dans E_j]."""
    cube = C.cube
    s = 0
    for F in C.elements(j):
        for x in range(cube.N):
            if C.dans(F ^ (1 << x), j):
                s += 1
    return s


def raffinement_classes(C, j, positions):
    """B, § 4 : pour la projection sur les monômes 'positions' (masques),
    theta = |E_{j-d}|/|E_j| <= 2^s c/|E_j| <= kappa, c = nombre de classes
    modulo l'espace engendré par ces monômes que rencontre E_{j-d}."""
    cube = C.cube
    s = len(positions)
    d = sum(bin(S).count('1') for S in positions)
    if j < d:
        return None
    masque = sum(1 << S for S in positions)
    classes = set()
    for F in C.elements(j - d):
        classes.add(cube.mobius(F) & ~masque)
    cpt = Counter()
    for F in C.elements(j):
        a = cube.mobius(F)
        y = tuple((a >> S) & 1 for S in positions)
        cpt[y] += 1
    Etot = C.taille(j)
    theta = Fraction(C.taille(j - d), Etot)
    borne = Fraction((1 << s) * len(classes), Etot)
    kap = kappa(cpt, Etot, 1 << s)
    return {'d': d, 'theta': theta, 'borne': borne, 'kappa': kap}


def lois_descriptions(n, J):
    """Loi exacte mu_j des circuits tirés au hasard (convention : chaque porte
    tire son type parmi les 16 et un couple ordonné de nœuds parmi les
    sources 0, 1, x_i et les portes précédentes ; sortie sur la dernière
    porte), pour j <= J (petits j)."""
    cube = Cube(n)
    P = Profil(cube)
    FULL = cube.FULL
    sources = [0, FULL] + cube.X
    resultats = {}

    def portes(a, b):
        m = (~a & ~b & FULL, ~a & b & FULL, a & ~b & FULL, a & b)
        out = []
        for phi in range(16):
            r = 0
            for k in range(4):
                if (phi >> k) & 1:
                    r |= m[k]
            out.append(r)
        return out

    for j in range(1, J + 1):
        loi = Counter()

        def rec(noeuds, restant):
            for a in noeuds:
                for b in noeuds:
                    for r in portes(a, b):
                        if restant == 1:
                            loi[r] += 1
                        else:
                            rec(noeuds + [r], restant - 1)
        rec(list(sources), j)
        resultats[j] = loi
    return cube, P, resultats


# ---------------------------------------------------------------------------
# 6. Valeurs publiées par les explorateurs (rapports du 4 décembre 2026)
# ---------------------------------------------------------------------------

def lire_valeur(s):
    s = s.strip()
    if '/' in s:
        a, b = s.split('/')
        return ('exact', Fraction(int(a), int(b)))
    if '.' in s:
        dec = len(s.split('.')[1])
        return ('arrondi', Fraction(s), dec)
    return ('exact', Fraction(int(s)))


def concorde(calc, publie):
    v = lire_valeur(publie)
    if v[0] == 'exact':
        return calc == v[1]
    return abs(Fraction(calc) - v[1]) <= Fraction(1, 2 * 10 ** v[2]) + Fraction(1, 10 ** 12)


# B, tableau n = 4 : j -> (|E|, profils, Delta, kappa, Delta quad, kappa quad, A_j, rho)
B_N4 = {
    0: ('6', '1', '1023/1024', '0', '0.9844', '0', '0', '5/6'),
    1: ('70', '7', '1017/1024', '0', '0.8906', '0', '0', '19/35'),
    2: ('526', '51', '973/1024', '0', '0.6423', '0', '0', '76/263'),
    3: ('3000', '307', '45467/64000', '0', '0.4084', '16/75', '359/500', '29/375'),
    4: ('13624', '761', '14749/33536', '0', '0.2100', '688/1703', '6341/6812', '32/1703'),
    5: ('37808', '1022', '3583/18904', '0', '0.0807', '1504/2363', '18433/18904', '16/2363'),
    6: ('62816', '1024', '38851/2010112', '1600/1963', '0.0070', '1892/1963', '30937/31408', '8/1963'),
    7: ('65536', '1024', '0', '1', '0', '1', '32297/32768', '1/256'),
}
# B, tableau n = 5 : j -> (|E|, profils, Delta, Delta quad, kappa quad, A_j, rho)
B_N5 = {
    2: ('1252', '121', '0.999885', '0.9502', '0', '0', '263/626'),
    3: ('12822', '1391', '0.998673', '0.7746', '0', '0', '500/2137'),
    4: ('122648', '10147', '0.990323', '0.6417', '0', '28473/61324', '1703/15331'),
    5: ('1117888', '75787', '0.927724', '0.4979', '320/17467', '465633/558944', '2363/69868'),
}
# A, n = 4 : TV(nu, eta23), nu(existe), images de la proposition 5, biais de u12 et t123
A_N4_TV = {1: '0.9962', 2: '0.9772', 3: '0.9331', 4: '0.7680', 5: '0.4156', 6: '0.0411', 7: '0'}
A_N4_EXISTE = {3: '0.2820', 4: '0.0691', 5: '0.0249', 6: '0.0150', 7: '0.0144'}
A_N4_IMAGES = {1: '0', 2: '48', 3: '312', 4: '552', 5: '624', 6: '624', 7: '624'}
A_N4_BIAIS_U = {1: '0.7714', 2: '0.5437', 3: '0.3493', 4: '0.1967', 5: '0.0817', 6: '0.0056', 7: '0.0000'}
A_N4_BIAIS_T = {1: '1.0000', 2: '0.7567', 3: '0.4133', 4: '0.2272', 5: '0.0918', 6: '0.0097', 7: '0.0000'}
# C : TV à n = 3 et n = 4, kappa à n = 3, biais de u12, part des fonctions qui ignorent une variable
C_N3_TV = {1: '0.750', 2: '0.171', 3: '0.045', 4: '0'}
C_N4_TV = {1: '0.993', 2: '0.950', 3: '0.710', 4: '0.440'}
C_N3_KAPPA = {3: '16/29'}
C_BIAIS = {(3, 1): '11/19', (3, 2): '3/19', (3, 3): '1/29', (3, 4): '0',
           (4, 1): '27/35', (4, 2): '143/263', (4, 3): '131/375', (4, 4): '335/1703'}
C_IGN = {(4, 3): '846/3000', (4, 4): '942/13624', (3, 4): '38/256'}
# Contradicteur (critique du cycle 85, objections 6 et 7)
CONTRA_QUOT = {(4, 3): '0.6583', (4, 4): '0.4591', (4, 5): '0.2102', (3, 2): '0.1316'}
CONTRA_FAIBLE = {1: '3', 4: '558', 5: '630', 6: '630', 7: '630'}


def comparer(nom, calc, publie, desaccords):
    ok = concorde(calc, publie)
    if not ok:
        desaccords.append(f"{nom} : calculé {calc} ({fl(calc)}), publié {publie}")
    return ok


# ---------------------------------------------------------------------------
# 7. Programme principal
# ---------------------------------------------------------------------------

def main():
    avec_n5 = '--sans-n5' not in sys.argv
    t_debut = time.time()
    dire("CYC-0085 · expérience du rédacteur · arithmétique exacte")
    dire(f"Python {sys.version.split()[0]}")
    dire("")
    dire("== 1. Coûts exacts ==")
    couts = {}
    for n, J, ts in [(1, 10, 10), (2, 10, 10), (3, 10, 10), (4, 7, 4)] + ([(5, 5, 3)] if avec_n5 else []):
        t0 = time.time()
        couts[n] = C = Couts(n, J, ts, dire)
        dire(f"  n={n} : |E_j| pour j = 0..{C.J} : {[C.taille(j) for j in range(C.J + 1)]}  ({time.time() - t0:.1f} s)")
    if 4 in couts:
        C4 = couts[4]
        for i, cert in sorted(C4.certif.items()):
            etat, g1, g2, fin, r = cert
            dire(f"    n=4, orbite {i} de coût 7 : témoin {r:#06x} ; portes {tuple(hex(g) for g in etat)} + 3")
    # contrôle croisé indépendant à n <= 3 : énumération brute des circuits
    dire("  Contrôle brut à n = 2, 3 (tous les ensembles de portes, sans normalisation ni symétrie) :")
    for n, Jb in ((2, 10), (3, 3)):
        brut = cout_brut(n, Jb)
        okb = all((brut.get(F) == couts[n].cout(F)) if couts[n].cout(F) <= Jb else (F not in brut)
                  for F in range(1 << (1 << n)))
        verifier(okb, f"n={n} : coûts bruts différents")
        dire(f"    n={n}, coûts <= {Jb} : {'accord' if okb else 'DÉSACCORD'} sur les {1 << (1 << n)} fonctions")

    dire("")
    dire("== 2. Tables par (n, j) ==")
    resultats = {}
    desaccords = []
    for n in sorted(couts):
        if n < 2:
            continue
        C = couts[n]
        petits = {k: couts[k] for k in couts if k < n}
        for j in range(C.J + 1):
            t0 = time.time()
            R = analyser(C, j, petits, complet=(n <= 4))
            resultats[(n, j)] = R
            ligne = (f"  n={n} j={j} |E|={R['E']} profils={R['profils']}/{R['Q']} "
                     f"Delta={R['Delta']} ({fl(R['Delta'])}) kappa={R['kappa']} "
                     f"TV(nu,eta23)={fl(R['TV_nu_eta23'])} = 1-eta23(E) "
                     f"Dq={fl(R['Delta_quad'], 4)} kq={R['kappa_quad']} TV(nu,eta)={fl(R['TV_nu_eta2'])} "
                     f"rho={R['rho']} nu(existe)={R['existe']} ({fl(R['existe'], 4)}) "
                     f"nu(Deg)={fl(R['Deg'], 4)} nu(Deg')={fl(R['Degp'], 4)}")
            if 'Tk_ok' in R:
                ligne += f" T_k(u,t_Theta_k)={R['Tk_ok']} T_k(profil complet)={R['Tk_complet']} cor(a)={R['cor_a_ok']}"
            if 'fourier' in R:
                ligne += (f" Fourier={R['fourier'][0]}({R['fourier'][1]}) vue_locale={R['vue_locale']} "
                          f"clos={R['clos']} biais_u12={R['biais_u12']} biais_t123={R['biais_t123']}")
            dire(ligne + f"  [{time.time() - t0:.1f} s]")

    dire("")
    dire("== 2 bis. Version 2 : quotient affine, degré 3, lambda_H, corollaire 5 sans epsilon ==")
    for key in sorted(resultats):
        n, j = key
        R = resultats[key]
        if n < 3:
            continue
        somme = R['un_moins_eta2'] + R['un_moins_eta3']
        dire(f"  n={n} j={j} : Dq={fl(R['Delta_quad'], 4)} <= TV(Phi nu,Phi eta)={fl(R['TV_quotient'], 4)} "
             f"<= 1-eta(E)={fl(R['un_moins_eta2'], 4)} ; Dc={fl(R['Delta_cub'], 4)} <= 1-eta3(E)={fl(R['un_moins_eta3'], 4)} ; "
             f"(1-eta)+(1-eta3)={fl(somme, 4)} {'>' if somme > Fraction(1, 4) else '<='} 1/4 ; "
             f"Dq+Dc={fl(R['Delta_quad'] + R['Delta_cub'], 4)} ; "
             f"1-eta23={fl(R['un_moins_eta23'], 4)} <= 1-lambda_H={fl(1 - R['lambda_H'], 4)}")

    dire("")
    dire("== 3. Proposition 5 de A (injection à une porte) ==")
    for n in sorted(couts):
        if n < 3:
            continue
        C, Cm = couts[n], couts[n - 1]
        for j in range(1, C.J + 1):
            I = injection_une_porte(C, Cm, j)
            borne_ok = C.taille(j) >= Cm.taille(j) + I['somme_ess']
            verifier(I['injective'] and I['dans_Ej'] and I['depend_x0'] and borne_ok,
                     f"n={n} j={j} : proposition 5 de A en défaut")
            resultats[(n, j)]['images_A5'] = I['images']
            If = injection_une_porte(C, Cm, j, faible=True)
            borne_f = C.taille(j) >= Cm.taille(j) + If['somme_ess']
            verifier(If['injective'] and If['dans_Ej'] and If['depend_x0'] and borne_f,
                     f"n={n} j={j} : proposition 14 (hypothèse affaiblie) en défaut")
            verifier(If['somme_ess'] >= I['somme_ess'], f"n={n} j={j} : l'hypothèse affaiblie donne moins")
            resultats[(n, j)]['images_faible'] = If['images']
            dire(f"  n={n} j={j} : hypothèse affaiblie (paires d'essentielles seulement) : |E''|={If['nGprime']}, "
                 f"somme des ess={If['somme_ess']}, injective={If['injective']}, dans E_j={If['dans_Ej']}, "
                 f"dépend de x_0={If['depend_x0']}, borne : {borne_f}")
            sig = Fraction(I['nGprime'], Cm.taille(j))
            ebar = Fraction(I['somme_ess'], I['nGprime']) if I['nGprime'] else Fraction(0)
            borne_rho = 1 / (1 + sig * ebar)
            verifier(resultats[(n, j)]['rho'] <= borne_rho, f"n={n} j={j} : rho > 1/(1+sigma' e)")
            dire(f"  n={n} j={j} : |E'_(j-1)(n-1)|={I['nGprime']}, images={I['images']} = somme des ess={I['somme_ess']}, "
                 f"injective={I['injective']}, dans E_j={I['dans_Ej']}, dépend de x_0={I['depend_x0']}, "
                 f"|E_j(n)| >= |E_j(n-1)| + somme : {borne_ok} ; rho={fl(resultats[(n, j)]['rho'], 5)} <= 1/(1+sigma' e)={fl(borne_rho, 5)}")

    dire("")
    dire("== 4. Inégalités de comptage (A, proposition 2 ; C-488, proposition 3 ; B, injection unique) ==")
    for n in sorted(couts):
        if n < 2:
            continue
        C = couts[n]
        N = 1 << n
        for j in range(C.J + 1):
            E = C.taille(j)
            if n <= 4 or j <= 5:
                s = fragilite_mintermes(C, j)
                ok = deux_puissance_inf(s, E)
                verifier(ok, f"n={n} j={j} : fragilité le long des mintermes > log2|E|/N")
                dire(f"  n={n} j={j} : E_x nu(F+e_x dans E) = {fl(Fraction(s, E * N))} <= log2|E|/N = "
                     f"{fl(log2_minorant(E) / N)} : {ok}")
            if j >= n:
                ok3 = deux_puissance_inf(N * C.taille(j - n), E)
                verifier(ok3, f"n={n} j={j} : N|E_(j-n)| > |E_j| log2|E_j|")
            for k in range(n, j + 1):
                q = k // n
                lhs = C.taille(j - k) * N ** q
                ell = log2_minorant(E)
                ok4 = lhs <= E * ell ** q
                verifier(ok4, f"n={n} j={j} k={k} : theta_k > (log2|E_j|/N)^floor(k/n) (ou minorant trop faible)")
        dire(f"  n={n} : N|E_(j-n)| <= |E_j| log2|E_j| et theta_k(j) <= (log2|E_j|/N)^floor(k/n) contrôlés pour tous j, k (j >= k >= n)")

    dire("")
    dire("== 5. Raffinement par classes de B (projections sur un ou deux monômes) ==")
    for n in (3, 4):
        C = couts[n]
        for positions in ([3], [3, 7]):
            for j in range(C.J + 1):
                r = raffinement_classes(C, j, positions)
                if r is None:
                    continue
                ok = r['theta'] <= r['borne'] <= r['kappa']
                verifier(ok, f"n={n} j={j} monômes {positions} : theta <= borne <= kappa en défaut")
                dire(f"  n={n} j={j} monômes {[bin(s)[2:] for s in positions]} (d={r['d']}) : theta={fl(r['theta'], 4)} "
                     f"<= 2^s c/|E|={fl(r['borne'], 4)} <= kappa={r['kappa']} ({fl(r['kappa'], 4)}) : {ok}")
    for n in sorted(couts):
        if n >= 2:
            p, t = binom(n, 2), binom(n, 3)
            dire(f"  profil complet à n={n} : d = 2p + 3t = {2 * p + 3 * t} > j max = {couts[n].J} : le raffinement est vide aux longueurs calculées")

    dire("")
    dire("== 6. Proposition 7 de C (orbites) ==")
    for n in range(3, 9):
        p, t = binom(n, 2), binom(n, 3)
        G = 2 ** (n + 1)
        for i in range(2, n + 1):
            G *= i
        dire(f"  n={n} : 2^(n+1) n! = {G}, 2^(p+t) = 2^{p + t} ; borne 1 - |O|/2^(p+t) >= {('1 - ' + f'{G / 2 ** (p + t):.3e}') if G < 2 ** (p + t) else 'vide'}")
    for n in (3, 4):
        C = couts[n]
        cube = C.cube
        P = Profil(cube)
        pire = None
        vus = set()
        for F in C.elements(C.J):
            if F in vus:
                continue
            orb = {cube.agir(g, F) for g in cube.elements} | {cube.agir(g, F) ^ cube.FULL for g in cube.elements}
            vus |= orb
            cpt = Counter(P.depuis_anf(cube.mobius(G)) for G in orb)
            tv = tv_uniforme(cpt, len(orb), P.Q)
            ok = tv >= 1 - Fraction(len(orb), P.Q)
            verifier(ok, f"n={n} : orbite de {F:#x} sous la borne")
            if pire is None or tv < pire[0]:
                pire = (tv, len(orb))
        dire(f"  n={n} : toutes les orbites (groupe et négation) vérifient TV >= 1 - |O|/2^(p+t) ; plus petite TV = {fl(pire[0], 4)} (orbite de {pire[1]})")

    dire("")
    dire("== 7. Loi des descriptions (circuits tirés au hasard), petits j, calcul exact ==")
    for n, J in ((3, 2), (4, 2)):
        cube, P, lois = lois_descriptions(n, J)
        for j, loi in lois.items():
            tot = sum(loi.values())
            const = Fraction(loi[0] + loi[cube.FULL], tot)
            cpt = Counter()
            ign = 0
            for F, c in loi.items():
                a = cube.mobius(F)
                cpt[P.depuis_anf(a)] += c
                if any(not (a & sum(1 << s for s in range(cube.N) if (s >> i) & 1)) for i in range(n)):
                    ign += c
            tvp = tv_uniforme(cpt, tot, P.Q)
            Rn = resultats[(n, j)]
            # TV(mu, nu_j) sur les fonctions
            Ej = set(couts[n].elements(j))
            supp_ok = all(F in Ej for F in loi)
            tvf = Fraction(sum(abs(Fraction(loi.get(F, 0), tot) - Fraction(1, len(Ej))) for F in Ej), 2)
            vec = [0] * P.Q
            for y, c in cpt.items():
                vec[y] = c
            W = fwht(vec)
            minchi = min(Fraction(W[x], tot) for x in range(1, P.Q))
            verifier(const >= Fraction(1, 8) and tvp >= Fraction(1, 8) - Fraction(1, P.Q) and supp_ok,
                     f"n={n} j={j} : écart des descriptions")
            dire(f"  n={n} j={j} : {tot} descriptions ; mu(constante)={fl(const, 4)} >= 1/8 ; mu(existe)={fl(Fraction(ign, tot), 4)} "
                 f"contre nu(existe)={fl(Rn['existe'], 4)} ; TV(mu_pi,U)={fl(tvp, 4)} contre Delta={fl(Rn['Delta'], 4)} ; "
                 f"TV(mu,nu_j)={fl(tvf, 4)} ; support dans E_j : {supp_ok} ; min_chi mu^(chi)={fl(minchi, 4)}")

    dire("")
    dire("== 8. Constantes de A à (c, beta) = (1, 1/4) ==")
    for n in (103, 200):
        a = 0
        lo, hi = 0, 1 << (n // 4 + 1)
        while lo < hi:          # plus grand a avec (a n)^4 <= 2^n
            mid = (lo + hi + 1) // 2
            if (mid * n) ** 4 <= 1 << n:
                lo = mid
            else:
                hi = mid - 1
        a = lo
        m = a - n - 1
        u = log2_majorant(a + 1)
        Lp = (2 * m + 1) * u + 4 * m           # majorant rationnel de L_n
        lgL = log2_majorant(Lp.numerator) - log2_minorant(Lp.denominator)
        dire(f"  n={n} : a={a}, m={m}, log2(L_n/N) <= {fl(lgL - n, 4)} ; (L_n/N)^(1/n) <= 2^({fl((lgL - n) / n, 4)})")
        if n == 103:
            verifier(lgL - n <= Fraction(-7853, 100), "n=103 : log2(L/N) > -78,53")
        h = n * Fraction(n + 1, m + n + 1) ** 2
        dire(f"    [Inférence, heuristique des descriptions] n((n+1)/(m+n+1))^2 = {float(h):.3g}")

    dire("")
    dire("== 8 bis. Proposition 7' (familles G-invariantes T1 et T2) ==")
    for n in (3, 4):
        S = controle_7prime(couts[n].cube)
        dire(f"  n={n} : R=RM(3,n) et J stables par G et la négation : {S['stable']} ; "
             f"{S['classes']} classe(s) F+R, chaque profil 2^(n+1)={1 << (n + 1)} fois : {S['uniforme']} ; "
             f"|J|={S['J']} ; éléments de J hors de l'union des Z_i : {S['horsZ']} ; "
             f"U(union Z_i)={S['U_union']} ; TV(profil sur J, U)={S['tvJ']} ({fl(S['tvJ'], 4)}) "
             f">= 1-U(union)={fl(1 - S['U_union'], 4)} >= 1-n 2^-(n-1+C(n-1,2))={fl(S['borne_brute'], 4)}")

    dire("")
    dire("== 9. Comparaison avec les tables des explorateurs ==")
    nb = 0
    for j, v in B_N4.items():
        R = resultats[(4, j)]
        calc = (R['E'], R['profils'], R['Delta'], R['kappa'], R['Delta_quad'], R['kappa_quad'], 1 - R['existe'], R['rho'])
        noms = ('|E|', 'profils', 'Delta', 'kappa', 'Delta quad', 'kappa quad', 'A_j', 'rho')
        for nom, c, pv in zip(noms, calc, v):
            comparer(f"B n=4 j={j} {nom}", c, pv, desaccords)
            nb += 1
    if avec_n5:
        for j, v in B_N5.items():
            R = resultats[(5, j)]
            calc = (R['E'], R['profils'], R['Delta'], R['Delta_quad'], R['kappa_quad'], 1 - R['existe'], R['rho'])
            noms = ('|E|', 'profils', 'Delta', 'Delta quad', 'kappa quad', 'A_j', 'rho')
            for nom, c, pv in zip(noms, calc, v):
                comparer(f"B n=5 j={j} {nom}", c, pv, desaccords)
                nb += 1
    for j, v in A_N4_TV.items():
        comparer(f"A n=4 j={j} TV(nu,eta23)", resultats[(4, j)]['TV_nu_eta23'], v, desaccords); nb += 1
    for j, v in A_N4_EXISTE.items():
        comparer(f"A n=4 j={j} nu(existe)", resultats[(4, j)]['existe'], v, desaccords); nb += 1
    for j, v in A_N4_IMAGES.items():
        comparer(f"A n=4 j={j} images prop. 5", resultats[(4, j)]['images_A5'], v, desaccords); nb += 1
    for j, v in A_N4_BIAIS_U.items():
        comparer(f"A n=4 j={j} biais u12", resultats[(4, j)]['biais_u12'], v, desaccords); nb += 1
    for j, v in A_N4_BIAIS_T.items():
        comparer(f"A n=4 j={j} biais t123", resultats[(4, j)]['biais_t123'], v, desaccords); nb += 1
    for j, v in C_N3_TV.items():
        comparer(f"C n=3 j={j} TV", resultats[(3, j)]['Delta'], v, desaccords); nb += 1
    for j, v in C_N4_TV.items():
        comparer(f"C n=4 j={j} TV", resultats[(4, j)]['Delta'], v, desaccords); nb += 1
    for j, v in C_N3_KAPPA.items():
        comparer(f"C n=3 j={j} kappa", resultats[(3, j)]['kappa'], v, desaccords); nb += 1
    for (n, j), v in C_BIAIS.items():
        comparer(f"C n={n} j={j} biais u12", resultats[(n, j)]['biais_u12'], v, desaccords); nb += 1
    for (n, j), v in C_IGN.items():
        comparer(f"C n={n} j={j} part qui ignore une variable", resultats[(n, j)]['existe'], v, desaccords); nb += 1
    for (n, j), v in CONTRA_QUOT.items():
        comparer(f"contradicteur n={n} j={j} TV quotient", resultats[(n, j)]['TV_quotient'], v, desaccords); nb += 1
    for j, v in CONTRA_FAIBLE.items():
        comparer(f"contradicteur n=4 j={j} somme hyp. affaiblie", resultats[(4, j)]['images_faible'], v, desaccords); nb += 1
    dire(f"  {nb} valeurs comparées, {len(desaccords)} désaccords")
    for d in desaccords:
        dire("   -", d)

    # Tables CSV
    os.makedirs(SORTIES, exist_ok=True)
    with open(os.path.join(SORTIES, 'tables.csv'), 'w', encoding='utf-8') as fh:
        cols = ['n', 'j', 'E', 'profils', 'Delta', 'kappa', 'TV_nu_eta23', 'un_moins_eta23',
                'Delta_quad', 'kappa_quad', 'TV_nu_eta2', 'rho', 'existe', 'Deg', 'Degp',
                'TV_quotient', 'un_moins_eta3', 'Delta_cub', 'lambda_H']
        fh.write(','.join(cols) + '\n')
        for key in sorted(resultats):
            R = resultats[key]
            fh.write(','.join(str(R[c]) for c in cols) + '\n')
    dire("")
    dire(f"Échecs de contrôle : {len(ECHECS)}")
    for e in ECHECS:
        dire("  -", e)
    dire(f"Durée totale : {time.time() - t_debut:.1f} s")
    with open(os.path.join(SORTIES, 'experience_sortie.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(LIGNES) + '\n')


def cout_brut(n, J):
    """Coûts par énumération brute des ensembles de portes sur les 16 types,
    sans normalisation ni symétrie (petits n seulement)."""
    N = 1 << n
    FULL = (1 << N) - 1
    X = [sum(1 << x for x in range(N) if (x >> i) & 1) for i in range(n)]
    base = [0, FULL] + X

    def portes(a, b):
        m = (~a & ~b & FULL, ~a & b & FULL, a & ~b & FULL, a & b)
        out = set()
        for phi in range(16):
            r = 0
            for k in range(4):
                if (phi >> k) & 1:
                    r |= m[k]
            out.add(r)
        return out

    cout = {f: 0 for f in base}
    niveau = {frozenset()}
    for j in range(1, J + 1):
        suivant = set()
        for S in niveau:
            noeuds = base + list(S)
            for a in noeuds:
                for b in noeuds:
                    for r in portes(a, b):
                        if r not in cout:
                            cout[r] = j
                        if j < J and r not in S and r not in base:
                            suivant.add(S | {r})
        niveau = suivant
        if len(cout) == 1 << N:
            break
    return cout


if __name__ == '__main__':
    main()
