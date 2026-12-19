"""Certificats exacts sur un cercle donné, numéroté 1..n dans son ordre."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


class Compteur:
    """Compte les mots du cercle qui rendent faux tous les littéraux imposés."""

    def __init__(self, n):
        self.n = n
        self.couts = Counter(appels=0, conflits=0, additions_dp=0)

    def compter(self, *groupes):
        self.couts["appels"] += 1
        fixes = {}
        for groupe in groupes:
            for lit in groupe:
                v, b = abs(lit), int(lit < 0)
                if v in fixes and fixes[v] != b:
                    self.couts["conflits"] += 1
                    return 0
                fixes[v] = b

        def valeurs(v):
            return (fixes[v],) if v in fixes else (0, 1)

        etats = {(a, b, a, b): 1 for a, b in product(valeurs(1), valeurs(2))}
        for v in range(3, self.n + 1):
            suite = Counter()
            for (a, b, x, y), nombre in etats.items():
                for z in valeurs(v):
                    if x == y == z:
                        continue
                    suite[a, b, y, z] += nombre
                    self.couts["additions_dp"] += 1
            etats = suite
        total = 0
        for (a, b, x, y), nombre in etats.items():
            if x == y == a or y == a == b:
                continue
            total += nombre
            self.couts["additions_dp"] += 1
        return total


def arbre_maximum(gram):
    """Algorithme de Prim, avec ordre déterministe entre poids égaux."""
    if not gram:
        return []
    restants = set(range(1, len(gram)))
    parents = {i: 0 for i in restants}
    arbre = []
    while restants:
        v = max(restants, key=lambda i: (gram[parents[i]][i], -i))
        arbre.append((parents[v], v))
        restants.remove(v)
        for i in restants:
            if gram[v][i] > gram[parents[i]][i]:
                parents[i] = v
    return arbre


def projeter(gram, tailles):
    """Résoudre G a = b sur les rationnels, variables libres nulles."""
    t = len(tailles)
    lignes = [list(map(Fraction, ligne + [second])) for ligne, second in zip(gram, tailles)]
    pivots = []
    for colonne in range(t):
        rang = len(pivots)
        k = next((i for i in range(rang, t) if lignes[i][colonne]), None)
        if k is None:
            continue
        lignes[rang], lignes[k] = lignes[k], lignes[rang]
        diviseur = lignes[rang][colonne]
        lignes[rang] = [x / diviseur for x in lignes[rang]]
        for i in range(t):
            if i != rang and lignes[i][colonne]:
                facteur = lignes[i][colonne]
                lignes[i] = [x - facteur * y for x, y in zip(lignes[i], lignes[rang])]
        pivots.append(colonne)
    if any(ligne[-1] for ligne in lignes[len(pivots):]):
        raise ArithmeticError("Incompatibilité des équations de Gram.")
    coefficients = [Fraction(0)] * t
    for rang, colonne in enumerate(pivots):
        coefficients[colonne] = lignes[rang][-1]
    return coefficients, len(pivots)


def recouvrements_triples(clauses, gram, compteur):
    """Renvoyer une 4-clique obstructive ou l’intégralité des triangles pondérés."""
    voisins = [{j for j, g in enumerate(ligne) if g > 0 and j != i}
               for i, ligne in enumerate(gram)]
    triangles = []
    for i in range(len(gram)):
        for j in sorted(s for s in voisins[i] if s > i):
            communs = voisins[i] & voisins[j]
            for k in sorted(s for s in communs if s > j):
                quatrieme = min((s for s in communs & voisins[k] if s > k), default=None)
                if quatrieme is not None:
                    return [i, j, k, quatrieme], []
                triangles.append((i, j, k))
    comptes = [(i, j, k, compteur.compter(clauses[i], clauses[j], clauses[k]))
               for i, j, k in triangles]
    return None, comptes


def temoin_hunter(compteur, clauses, arbre):
    """Fixer les lampes avec un arbre unique, en gardant un score conditionnel positif."""
    prefixe = []
    for v in range(1, compteur.n + 1):
        prefixe.append(v)  # Tester la valeur 0.
        score = compteur.compter(prefixe)
        score -= sum(compteur.compter(prefixe, c) for c in clauses)
        score += sum(compteur.compter(prefixe, clauses[i], clauses[j]) for i, j in arbre)
        if score <= 0:
            prefixe[-1] = -v
    return "".join("0" if lit > 0 else "1" for lit in prefixe)


def analyser(n, clauses):
    """Évaluer les certificats et leurs témoins sur les clauses DIMACS en ordre fourni."""
    if type(n) is not int or n < 5:
        raise ValueError("Un cercle explicite doit avoir au moins cinq lampes.")
    clauses = [tuple(c) for c in clauses]
    for c in clauses:
        if (len(c) != 3 or any(type(lit) is not int or not 1 <= abs(lit) <= n for lit in c)
                or len({abs(lit) for lit in c}) != 3):
            raise ValueError("Une clause doit avoir trois variables distinctes du cercle.")
    compteur = Compteur(n)
    total = compteur.compter()
    t = len(clauses)
    tailles = [compteur.compter(c) for c in clauses]
    gram = [[0] * t for _ in clauses]
    for i, b in enumerate(tailles):
        gram[i][i] = b
    for i, j in combinations(range(t), 2):
        gram[i][j] = gram[j][i] = compteur.compter(clauses[i], clauses[j])
    couts_moments = dict(compteur.couts)
    arbre = arbre_maximum(gram)
    score = total - sum(tailles) + sum(gram[i][j] for i, j in arbre)
    a, rang = projeter(gram, tailles)
    residu = total - sum((x * b for x, b in zip(a, tailles)), Fraction(0))
    pair = "SAT" if score > 0 else "UNSAT" if residu < 1 else "INCONNU"

    clique, triangles = recouvrements_triples(clauses, gram, compteur)
    nombre = None
    if clique is None:
        paires = sum(gram[i][j] for i, j in combinations(range(t), 2))
        nombre = total - sum(tailles) + paires - sum(c for _, _, _, c in triangles)
    couts_certificats = dict(compteur.couts)
    modele = temoin_hunter(compteur, clauses, arbre) if score > 0 else None
    return {"n": n, "clauses": clauses, "population": total, "tailles": tailles, "gram": gram,
            "arbre": [(i+1, j+1, gram[i][j]) for i, j in arbre], "score_arbre": score,
            "modele_arbre": modele, "rang_gram": rang, "coefficients": [str(x) for x in a],
            "residu": str(residu), "statut_paires": pair,
            "clique_quatre": None if clique is None else [i+1 for i in clique],
            "triangles": [(i+1, j+1, k+1, c) for i, j, k, c in triangles],
            "survivants_triples": nombre,
            "statut_triples": "INCONNU" if nombre is None else "SAT" if nombre else "UNSAT",
            "couts_moments": couts_moments, "couts_certificats": couts_certificats,
            "couts_avec_modele": dict(compteur.couts)}
