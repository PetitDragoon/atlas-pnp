"""Vérifier sur le cube le raccourci à n bits et les minima qui en résultent."""

import argparse
import json
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from pathlib import Path

from relevement import anf_violation, coefficients, multiplier


ARCHIVE = Path(__file__).with_name("precision-exacte.json")


def ecriture_brute(n, code):
    """Écrire une ANF avec des puissances et deux monômes qui s'annulent."""
    termes = []
    for masque in range(1 << n):
        if code >> masque & 1:
            variables = tuple(i for i in range(n) if masque >> i & 1)
            termes.append(variables + variables)
    # x_0² et x_0 coïncident sur le cube. En dimension zéro, 1+1 s'annule.
    termes.extend(((0, 0), (0,)) if n else ((), ()))
    return termes


def reduire(termes):
    code = 0
    for terme in termes:
        masque = 0
        for indice in terme:
            masque |= 1 << indice
        code ^= 1 << masque
    return code


def zeros_bruts(n, termes):
    """Évaluation directe du polynôme brut, sans appel à la réduction."""
    acceptes = 0
    for x in range(1 << n):
        valeur = sum(all(x >> i & 1 for i in terme) for terme in termes)
        if valeur % 2 == 0:
            acceptes |= 1 << x
    return acceptes


@cache
def valeurs_relevees(n, code):
    monomes = tuple(m for m in range(1 << n) if code >> m & 1)
    return tuple(sum((x & m) == m for m in monomes) for x in range(1 << n))


@cache
def base(ell):
    return coefficients(ell)


@cache
def poids(ell, valeurs):
    """Somme des coefficients du produit tronqué modulo V^ell en un point."""
    polynome = [1] + [0] * (ell - 1)
    for y in valeurs:
        facteur = [(a + b * y) * (y * (y - 1)) ** i for i, (a, b) in enumerate(base(ell))]
        polynome = multiplier(polynome, facteur, ell)
    return sum(polynome)


def residu(n, systeme, ell):
    valeurs = [valeurs_relevees(n, equation) for equation in systeme]
    points = zip(*valeurs) if valeurs else [()] * (1 << n)
    return sum(poids(ell, t) for t in points) % (1 << ell)


def raccourci(n, systeme):
    if not any(systeme):
        return 1 << n
    if n == 0:
        # La seule ANF non nulle de dimension zéro est la constante 1.
        return 0
    return residu(n, systeme, n)


def verifier_systemes(n):
    # Chaque ANF, donc chaque fonction booléenne, apparaît exactement une fois.
    catalogue = range(1 << (1 << n))
    zeros = []
    for code in catalogue:
        brut = ecriture_brute(n, code)
        assert reduire(brut) == code
        zeros.append(zeros_bruts(n, brut))
    repartition = Counter()
    for taille in range(3):
        for systeme in product(catalogue, repeat=taille):
            acceptes = (1 << (1 << n)) - 1
            for equation in systeme:
                acceptes &= zeros[equation]
            exact = acceptes.bit_count()
            assert residu(n, systeme, n + 1) == raccourci(n, systeme) == exact
            repartition[exact] += 1
    assert set(repartition) == set(range((1 << n) + 1))
    return {
        "n": n,
        "polynomes": len(catalogue),
        "systemes_ordonnes": sum(repartition.values()),
        "systemes_selon_le_compte_exact": dict(sorted(repartition.items())),
    }


def verifier_choix(clauses, n):
    """Comparer tous les scores puis le bris d'égalité, tour par tour."""
    lignes = range(1 << len(clauses))
    polys = [sum(1 << m for m in anf_violation(c)) for c in clauses]
    equations = []
    for ligne in lignes:
        equation = 0
        for i, polynome in enumerate(polys):
            if ligne >> i & 1:
                equation ^= polynome
        equations.append(equation)
    # Oracle fondé sur les littéraux du fichier, indépendant de l'ANF.
    violations = []
    for x in range(1 << n):
        v = 0
        for i, clause in enumerate(clauses):
            if not any(bool(x & (1 << (abs(t) - 1))) == (t > 0) for t in clause):
                v |= 1 << i
        violations.append(v)
    systeme = ()
    survivants = violations
    tours_avec_ex_aequo = 0
    for _ in range(3 * n):
        oracle = [sum((v & h).bit_count() % 2 == 0 for v in survivants) for h in lignes]
        anciens = [residu(n, systeme + (e,), n + 1) for e in equations]
        nouveaux = [raccourci(n, systeme + (e,)) for e in equations]
        assert anciens == nouveaux == oracle
        choix = min(lignes, key=oracle.__getitem__)
        assert choix == min(lignes, key=anciens.__getitem__) == min(lignes, key=nouveaux.__getitem__)
        minimum = nouveaux[choix]
        tours_avec_ex_aequo += nouveaux.count(minimum) > 1
        systeme += (equations[choix],)
        survivants = [v for v in survivants if (v & choix).bit_count() % 2 == 0]
    solutions = violations.count(0)
    assert minimum == raccourci(n, systeme) == residu(n, systeme, n + 1) == solutions
    assert (minimum > 0) == any(v == 0 for v in violations)
    return solutions, 3 * n * len(lignes), tours_avec_ex_aequo


def experience():
    systemes = [verifier_systemes(n) for n in range(4)]
    # Multiensembles de zéro à trois clauses, sans tautologie ni littéral doublé.
    # Dans le catalogue, la clause vide, les unités et les quatre binaires.
    clauses = [(), (-1,), (1,), (-2,), (2,), *product((-1, 1), (-2, 2))]
    decisions = Counter()
    scores = ex_aequo = 0
    for taille in range(4):
        for formule in combinations_with_replacement(clauses, taille):
            compte, nombre, egalites = verifier_choix(formule, 2)
            decisions[compte] += 1
            scores += nombre
            ex_aequo += egalites
    assert set(decisions) == set(range(5))
    return {
        "portee": "Relèvement entier spécialisé sur le cube et produit tronqué. Aucune construction de plan, interpolation d’Hermite ou sparsification.",
        "systemes": systemes,
        "choix": {
            "modele": "Toutes les lignes binaires distinctes, ordre numérique, préfixe initial vide, 3n tours. Vérification d’une variante finie de la sélection, sans reconstruire les contrôles initiaux du manuscrit.",
            "n": 2,
            "clauses_par_formule": [0, 1, 2, 3],
            "formules": sum(decisions.values()),
            "scores_candidats_compares": scores,
            "tours_avec_plusieurs_minimiseurs": ex_aequo,
            "derniers_minima_reutilises_et_recomptes": sum(decisions.values()),
            "formules_selon_le_compte_final": dict(sorted(decisions.items())),
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiver", action="store_true", help="écrire les résultats vérifiés")
    args = parser.parse_args()
    resultat = experience()
    texte = json.dumps(resultat, indent=2, ensure_ascii=False) + "\n"
    if args.archiver:
        ARCHIVE.write_text(texte, encoding="utf-8")
    if ARCHIVE.read_text(encoding="utf-8") != texte:
        raise SystemExit("Le résultat diffère de l’archive.")
    total = sum(ligne["systemes_ordonnes"] for ligne in resultat["systemes"])
    print(f"{total} systèmes et {resultat['choix']['formules']} formules vérifiés.")
