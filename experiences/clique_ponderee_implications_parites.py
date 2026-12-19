"""Vérifications finies pour une 2-CNF complétée par des parités.

Python 3.10+, sans dépendance. Chaque ensemble de variables est un masque.
Les équations sont des couples (masque, second membre). La multiplication
matricielle est classique. Le programme contrôle des identités, sans chronométrage.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from itertools import combinations, product


Clause = tuple[int, int, int, int]  # (i, j, a, b) interdit (x_i, x_j) = (a, b)
Systeme = tuple[tuple[int, int], ...]
Etat = tuple[int, int, bool]  # position, variable (-1 pour la constante), marque
Bloc = tuple[Etat, ...]


def indices(masque: int) -> Iterator[int]:
    while masque:
        bit = masque & -masque
        yield bit.bit_length() - 1
        masque ^= bit


def parite(x: int) -> int:
    return x.bit_count() & 1


def relations(n: int) -> dict[tuple[int, ...], tuple[Clause, ...]]:
    """Fermer toutes les tables de clauses par intersection, avec dédoublonnage."""
    tables = {tuple(range(1 << n)): ()}
    for i, j in combinations(range(n), 2):
        for a, b in product(range(2), repeat=2):
            for mots, clauses in tuple(tables.items()):
                gardes = tuple(x for x in mots if (x >> i & 1, x >> j & 1) != (a, b))
                tables.setdefault(gardes, clauses + ((i, j, a, b),))
    # Dès n=2 chaque clause unaire est une conjonction de deux binaires.
    return tables


@dataclass(frozen=True)
class Ordre:
    bas: tuple[int, ...]
    conflits: tuple[int, ...]
    classes: tuple[int, ...]
    origine: int

    def projeter(self, systeme: Systeme) -> Systeme:
        return tuple(
            (sum(parite(h & c) << i for i, c in enumerate(self.classes)),
             b ^ parite(h & self.origine))
            for h, b in systeme
        )

    def fermeture(self, support: int) -> int:
        resultat = 0
        for i in indices(support):
            resultat |= self.bas[i]
        return resultat

    def reduire(self, support: int) -> int | None:
        maximaux = support
        for i in indices(support):
            if self.conflits[i] & support:
                return None
            maximaux &= ~(self.bas[i] ^ (1 << i))
        return maximaux


def normaliser(n: int, clauses: tuple[Clause, ...], origine: int) -> Ordre:
    bas = [1 << i for i in range(n)]
    exclusions = []
    for i, j, a, b in clauses:
        a ^= origine >> i & 1
        b ^= origine >> j & 1
        assert a or b
        if a and b:
            exclusions.append((1 << i) | (1 << j))
        elif a:
            bas[i] |= 1 << j
        else:
            bas[j] |= 1 << i
    for j in range(n):
        for i in range(n):
            if bas[i] >> j & 1:
                bas[i] |= bas[j]

    def impossible(masque: int) -> bool:
        return any(masque & e == e for e in exclusions)

    utiles = tuple(dict.fromkeys(d for d in bas if not impossible(d)))
    classes = tuple(sum(1 << i for i in range(n) if bas[i] == d) for d in utiles)
    ordre = tuple(sum(1 << j for j, c in enumerate(classes) if d & c) for d in utiles)
    conflits = tuple(
        sum(1 << j for j, e in enumerate(utiles) if impossible(d | e))
        for d in utiles
    )
    return Ordre(ordre, conflits, classes, origine)


def developper(ordre: Ordre, systeme: Systeme) -> set[int]:
    """Développer les facteurs en caractéristique deux, puis réduire chaque terme."""
    choix = [tuple(1 << i for i in indices(h)) + (() if b else (0,))
             for h, b in systeme]
    termes = set()
    for facteurs in product(*choix):
        support = 0
        for bit in facteurs:
            support |= bit
        a = ordre.reduire(support)
        if a is not None:
            termes.symmetric_difference_update({a})
    return termes


def critere_rang(ordre: Ordre, systeme: Systeme) -> set[int]:
    """Calculer indépendamment les coefficients par élimination sur les colonnes."""
    colonnes = [
        sum((h >> i & 1) << j for j, (h, _) in enumerate(systeme))
        for i in range(len(ordre.bas))
    ]
    cible = sum(b << j for j, (_, b) in enumerate(systeme))
    termes = set()
    for a in range(1 << len(colonnes)):
        if ordre.reduire(a) != a:
            continue
        pivots = {}
        for i in indices(a):
            x = colonnes[i]
            while x and x.bit_length() in pivots:
                x ^= pivots[x.bit_length()]
            if x:
                pivots[x.bit_length()] = x
        if len(pivots) != a.bit_count():
            continue
        reste = cible
        for i in indices(ordre.fermeture(a)):
            reste ^= colonnes[i]
        while reste and reste.bit_length() in pivots:
            reste ^= pivots[reste.bit_length()]
        if not reste:
            termes.add(a)
    return termes


# F4 = F2[T]/(T²+T+1), codage 0, 1, T, T+1. L'addition est le XOR.
MUL = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))


def evaluer(termes: set[int], point: tuple[int, ...]) -> int:
    valeur = 0
    for a in termes:
        terme = 1
        for i in indices(a):
            terme = MUL[terme][point[i]]
        valeur ^= terme
    return valeur


def contraction(ordre: Ordre, systeme: Systeme, point: tuple[int, ...]) -> int:
    """Somme des cliques marquées par un produit de matrices et une trace."""
    domaines = []
    for k, (h, b) in enumerate(systeme):
        etats = [(k, i, marque) for i in indices(h) for marque in (False, True)]
        if not b:
            etats.append((k, -1, False))
        domaines.append(etats)

    def arete(gauche: Etat, droite: Etat) -> bool:
        k, i, mi = gauche
        autre, j, mj = droite
        if i == -1 or j == -1:
            return True
        if i == j:
            return not (mi if k > autre else mj)
        return not (ordre.conflits[i] >> j & 1
                    or mi and ordre.bas[j] >> i & 1
                    or mj and ordre.bas[i] >> j & 1)

    def poids(bloc: Bloc) -> int:
        valeur = 1
        for _, i, marque in bloc:
            if marque:
                valeur = MUL[valeur][point[i] ^ 1]
        return valeur

    def blocs(debut: int, fin: int) -> list[Bloc]:
        return [b for b in product(*domaines[debut:fin])
                if all(arete(u, v) for u, v in combinations(b, 2))]

    def lies(a: Bloc, b: Bloc) -> bool:
        return all(arete(u, v) for u in a for v in b)

    def matrice(a: list[Bloc], b: list[Bloc]) -> list[list[int]]:
        return [[poids(u) if lies(u, v) else 0 for v in b] for u in a]

    m, t = divmod(len(systeme), 3)
    valeur = 0
    for fixe in blocs(0, t):
        if m == 0:
            valeur ^= poids(fixe)
            continue
        a, b, c = (
            [u for u in blocs(i, i + m) if lies(fixe, u)]
            for i in range(t, len(systeme), m)
        )
        ab, bc, ca = matrice(a, b), matrice(b, c), matrice(c, a)
        trace = 0
        for i in range(len(a)):
            for j in range(len(c)):
                entree = 0
                for k in range(len(b)):
                    entree ^= MUL[ab[i][k]][bc[k][j]]
                trace ^= MUL[entree][ca[j][i]]
        valeur ^= MUL[poids(fixe)][trace]
    return valeur


def exhaustif(n: int, r: int) -> None:
    tables = relations(n)
    nb = oui = evaluations = 0
    for modeles, clauses in tables.items():
        if not modeles:
            continue
        ordre = normaliser(n, clauses, modeles[0])
        dimension = len(ordre.bas)
        points = tuple(product(range(4), repeat=dimension)) if n == 2 else (
            (2, 3, 0)[:dimension], (1, 2, 3)[:dimension],
        )
        for systeme in product(tuple(product(range(1 << n), range(2))), repeat=r):
            attendu = any(all(parite(h & x) == b for h, b in systeme) for x in modeles)
            equations = ordre.projeter(systeme)
            termes = developper(ordre, equations)
            assert termes == critere_rang(ordre, equations)
            assert bool(termes) == attendu
            for point in points:
                valeur = contraction(ordre, equations, point)
                assert valeur == evaluer(termes, point)
                evaluations += 1
            nb += 1
            oui += attendu
    print(f"n={n}, r={r} : {len(tables)-1} bases non vides, {nb} systèmes, "
          f"{oui} OUI, {evaluations} évaluations concordantes.")


def variantes() -> None:
    # Implications 0 → 1 et 2 → 3, exclusion (1,3) donc aussi (0,2).
    ordre = normaliser(4, ((0, 1, 1, 0), (2, 3, 1, 0), (1, 3, 1, 1)), 0)
    assert ordre.reduire(0b0101) is None
    lignes = ((3, 0), (9, 1), (6, 1), (15, 0), (12, 0), (3, 0))
    nb = 0
    for r in range(len(lignes) + 1):
        systeme = lignes[:r]
        termes = developper(ordre, systeme)
        assert termes == critere_rang(ordre, systeme)
        for point in product(range(4), repeat=4):
            assert contraction(ordre, systeme, point) == evaluer(termes, point)
            nb += 1
    print(f"n=4, r de 0 à 6 : {nb} évaluations concordantes.")


def multicolore() -> None:
    couleurs = ((0, 1), (2, 3), (4, 5))
    systeme = tuple(((1 << i) | (1 << j), 1) for i, j in couleurs)
    aretes = [p for p in combinations(range(6), 2) if p not in couleurs]
    point = (1, 2, 3, 0, 2, 3)
    oui = 0
    for graphe in range(1 << len(aretes)):
        presentes = {aretes[i] for i in indices(graphe)}
        cliques = {
            sum(1 << v for v in choix)
            for choix in product(*couleurs)
            if all(p in presentes for p in combinations(choix, 2))
        }
        exclusions = tuple((i, j, 1, 1) for i, j in combinations(range(6), 2)
                           if (i, j) not in presentes)
        ordre = normaliser(6, exclusions, 0)
        assert developper(ordre, systeme) == cliques
        assert critere_rang(ordre, systeme) == cliques
        assert contraction(ordre, systeme, point) == evaluer(cliques, point)
        oui += bool(cliques)
    print(f"Trois couleurs : {1 << len(aretes)} graphes, {oui} avec triangle.")


if __name__ == "__main__":
    exhaustif(2, 3)
    exhaustif(3, 2)
    variantes()
    multicolore()
