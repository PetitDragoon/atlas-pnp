"""CYC-0083, explorateur B : contrôle, pour chaque n donné, des pas de la preuve qui
dépendent de n (lemme G par récurrence sur les arcs, proposition F).

Rien ici ne vient d'un solveur : chaque matrice est construite par sa formule,
ses lignes sont recalculées comme entiers, les orbites par rotation par force
brute, et l'on rejoue une propagation unitaire sur des faits « orbite dans F ».

Hypothèses de départ (seules admises) :
  - pliage : f(¬x) = ¬f(x) ; rotation : f constante sur les orbites ;
  - idempotence : f(0…0) = 0 (donc f(1…1) = 1).
Pour le lemme G à (n, l) : on suppose de plus arcs de longueur < l hors de F,
arc de longueur l dans F (hypothèse de récurrence forte + hypothèse à réfuter),
et l'on doit aboutir à une contradiction.  Les arcs de longueur j·l (j·l < n)
sont dérivés par les matrices de fermeture (colonnes 1, 2, 3), pas admis.
Pour la proposition F à n >= 13 : arcs de longueur <= m hors de F ; contradiction.

Usage : python3 -B verifier_preuve.py nmin nmax
"""
import sys

A = ["00111", "01011", "01100", "01101", "10001", "10010"]


class Contradiction(Exception):
    pass


class Moteur:
    def __init__(self, n):
        self.n, self.M = n, (1 << n) - 1
        self.faits = {}      # orbite canonique -> booléen (f vaut ce booléen sur l'orbite)
        self.cache = {}

    def orbite(self, x):
        if x in self.cache:
            return self.cache[x]
        n, M = self.n, self.M
        m, y = x, x
        for _ in range(n - 1):
            y = ((y << 1) | (y >> (n - 1))) & M
            if y < m:
                m = y
        self.cache[x] = m
        return m

    def valeur(self, x):
        if x == 0:
            return False
        if x == self.M:
            return True
        o = self.orbite(x)
        if o in self.faits:
            return self.faits[o]
        oc = self.orbite(self.M ^ x)
        if oc in self.faits:
            return not self.faits[oc]
        return None

    def poser(self, x, b):
        v = self.valeur(x)
        if v is not None and v != b:
            raise Contradiction
        self.faits[self.orbite(x)] = b

    def arc(self, longueur, debut=0):
        x = 0
        for j in range(longueur):
            x |= 1 << ((debut + j) % self.n)
        return x

    def lignes(self, plages):
        """plages : liste (colonne 1..6, longueur >= 1) ; rend les 5 lignes."""
        assert all(l >= 1 for _, l in plages), plages
        assert sum(l for _, l in plages) == self.n, plages
        cols = []
        for c, l in plages:
            cols += [c] * l
        return [sum(1 << j for j, c in enumerate(cols) if A[c - 1][r] == '1') for r in range(5)]

    def clause(self, plages, attendu):
        """Clause « une ligne au moins dans F ».  attendu : 'force' (une seule ligne
        inconnue, forcée dans F) ou 'conflit' (toutes les lignes hors de F)."""
        inconnues = []
        for x in self.lignes(plages):
            v = self.valeur(x)
            if v is True and attendu == 'souple':
                return
            assert v is not True, ("clause déjà satisfaite", plages)
            if v is None:
                inconnues.append(x)
        if attendu == 'conflit':
            assert not inconnues, ("lignes inconnues", plages)
            raise Contradiction
        assert attendu in ('force', 'souple')
        if not inconnues:
            assert attendu == 'souple', ("conflit prématuré", plages)
            raise Contradiction
        orbs = {self.orbite(x) for x in inconnues}
        assert len(orbs) == 1, ("plusieurs inconnues", plages)
        self.poser(inconnues[0], True)


def fermeture_arcs(E, l):
    """Fermeture par union disjointe, appliquée aux arcs : arc j·l dans F pour j·l < n.
    Matrice : colonne 1 sur un arc de (j-1)·l, colonne 2 sur un arc de l, colonne 3 ailleurs.
    Lignes : vide, ¬arc((j-1)l), ¬arc(l), arc(j·l), arc(j·l)."""
    n = E.n
    j = 2
    while j * l < n:
        E.clause([(1, (j - 1) * l), (2, l), (3, n - j * l)], 'souple')
        j += 1
    # j·l >= n : si l divise n, la dernière union ferme la partition
    if (j - 1) * l == n - l and n % l == 0:
        # arc(n - l) est dans F et c'est le complément d'un arc de longueur l, aussi dans F
        assert E.valeur(E.arc(n - l)) is True and E.valeur(E.arc(l)) is True
        raise Contradiction


def lemme_G(n, l):
    E = Moteur(n)
    for x in range(1, l):
        E.poser(E.arc(x), False)
    E.poser(E.arc(l), True)
    try:
        fermeture_arcs(E, l)
        k = (n - 1) // l - 1
        L = n - k * l
        b = 2 * l - L
        assert 1 <= b <= l - 1 and n - 2 * l >= 1
        E.clause([(1, l - b), (3, l), (2, n - 2 * l), (5, b)], 'force')      # G1 : T dans F
        E.clause([(1, n - 2 * l), (3, l), (2, l - b), (5, b)], 'souple')     # G2 : T' dans F (T' = T si l - b = n - 2l)
        E.clause([(1, b), (2, l - b), (3, l - b), (4, b), (6, n - 2 * l)], 'conflit')  # G3
    except Contradiction:
        return True
    return False


def proposition_F(n):
    E = Moteur(n)
    m = (n - 1) // 2
    for x in range(1, m + 1):
        E.poser(E.arc(x), False)
    p, c, x = (n - 9) // 2, 3, 1
    try:
        E.clause([(1, p), (3, c), (2, p), (5, c), (6, c)], 'force')                 # M1 : T1
        E.clause([(1, c), (2, p), (3, c), (5, p + c - 1), (6, 1)], 'force')         # M2 : T2
        E.clause([(1, x), (2, x + 1), (5, p), (6, c), (3, p + c)], 'force')         # M3 : T3
        E.clause([(1, 1), (3, p + c), (2, x), (5, x + 1), (6, p + c - 1)], 'conflit')  # M4
    except Contradiction:
        return True
    return False


PETITS = {
    9: ["1^2 2^1 3^3 5^2 6^1", "1^1 2^2 5^1 6^2 3^3", "1^1 3^3 2^1 5^2 6^2"],
    11: ["1^2 2^2 3^3 5^2 3^2", "1^1 2^1 3^4 5^2 6^3", "1^1 2^1 3^4 5^3 6^2",
         "1^1 2^1 3^4 5^4 6^1", "1^1 2^3 5^1 3^5 6^1", "1^3 2^1 5^1 6^4 3^2",
         "1^1 3^4 2^1 5^4 6^1", "1^4 3^1 2^4 5^1 6^1", "1^1 5^2 2^2 6^2 3^4"],
}


def petits_n(n):
    """n = 9, 11 : arcs de longueur <= m hors de F (lemme 2), puis énumération de
    toutes les valeurs possibles sur les orbites inconnues des matrices listées."""
    import itertools
    E = Moteur(n)
    m = (n - 1) // 2
    for x in range(1, m + 1):
        E.poser(E.arc(x), False)
    clauses, inconnues = [], {}
    for txt in PETITS[n]:
        pl = [(int(t.split('^')[0]), int(t.split('^')[1])) for t in txt.split()]
        cl = []
        for x in E.lignes(pl):
            v = E.valeur(x)
            assert v is not True, txt
            if v is None:
                o, oc = E.orbite(x), E.orbite(E.M ^ x)
                cle = min(o, oc)
                inconnues.setdefault(cle, len(inconnues))
                cl.append((inconnues[cle], o == cle))
        clauses.append(cl)
    k = len(inconnues)
    for bits in itertools.product([False, True], repeat=k):
        if all(any(bits[i] == s for i, s in cl) for cl in clauses):
            return False
    return k


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for n in range(a, b + 1):
        if n % 2 == 0:
            continue
        m = (n - 1) // 2
        # h(1) = 0 : les n singletons partitionnent [n] (fermeture)
        E = Moteur(n)
        E.poser(E.arc(1), True)
        try:
            fermeture_arcs(E, 1)
            ok1 = False
        except Contradiction:
            ok1 = True
        assert ok1, n
        for l in range(2, m + 1):
            assert lemme_G(n, l), (n, l)
        if n >= 13:
            assert proposition_F(n), n
        elif n in PETITS:
            k = petits_n(n)
            assert k, n
            print(f"n = {n} : {len(PETITS[n])} matrices, {k} orbites inconnues, 2^{k} cas tous contradictoires")
        print(f"n = {n} : h(1) = 0, lemme G pour l = 2..{m}" + (", proposition F" if n >= 13 else "") + " : contrôlés")


main()
