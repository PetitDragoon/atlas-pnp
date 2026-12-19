"""Témoin de parité conditionnelle sur le véritable arbre de CYC-0006."""

from argparse import ArgumentParser
from dataclasses import dataclass
from itertools import combinations, product
from random import Random

from fusion import calculer
from choix import planifier_ordre
from regle import selectionner


@dataclass
class Instance:
    clauses: tuple
    bloc: frozenset
    x: tuple
    a: int
    privees: tuple
    gardes: tuple


def construire(n, permuter=False, renommer=False):
    if n < 3:
        raise ValueError("La chaîne requiert n ≥ 3.")
    noms = list(range(1, 3 * n + 2))
    if renommer:
        Random(8000 + n).shuffle(noms)
    x = tuple(noms[:n])
    a = noms[n]
    privees = tuple(noms[n + 1:2 * n])
    gardes = tuple(noms[2 * n:])

    etiquetees = []
    precedente = x[0]
    for entree, sortie in zip(x[1:], privees):
        for u, v, w in product(range(2), repeat=3):
            if w != u ^ v:
                clause = tuple(-z if valeur else z for z, valeur in
                               zip((precedente, entree, sortie), (u, v, w)))
                etiquetees.append((clause, True))
        precedente = sortie
    etiquetees.append(((a, -privees[-1]), True))
    etiquetees.extend((c, False) for c in combinations((*x, a, *gardes), 2))
    if permuter:
        Random(202608 + n).shuffle(etiquetees)
        etiquetees = [(c[::-1], bloc) for c, bloc in etiquetees]
    return Instance(tuple(c for c, _ in etiquetees),
                    frozenset(i for i, (_, b) in enumerate(etiquetees) if b),
                    x, a, privees, gardes)


def localiser(plan, bloc):
    """Compter les feuilles internes et extérieures du bloc sous chaque nœud."""
    comptes = []
    candidats = []
    for i, (g, d) in enumerate(plan.noeuds):
        if g == -1:
            dedans, total = int(d in bloc), 1
        else:
            dedans = comptes[g][0] + comptes[d][0]
            total = comptes[g][1] + comptes[d][1]
        comptes.append((dedans, total))
        if dedans == total == len(bloc):
            candidats.append(i)
    assert len(candidats) == 1
    return candidats[0]


def feuilles(plan, indice):
    resultat = set()
    pile = [indice]
    while pile:
        g, d = plan.noeuds[pile.pop()]
        if g == -1:
            assert d not in resultat
            resultat.add(d)
        else:
            pile.extend((g, d))
    return resultat


def bord_recompte(clauses, indices):
    dedans, dehors = set(), set()
    for j, c in enumerate(clauses):
        (dedans if j in indices else dehors).update(map(abs, c))
    return dedans & dehors


def sat(clauses, affectation):
    """Oracle DPLL sur les clauses signées. Aucune opération de résolution."""
    while True:
        residu = []
        unites = []
        for clause in clauses:
            if any(affectation.get(abs(lit)) == (lit > 0) for lit in clause):
                continue
            libres = tuple(lit for lit in clause if abs(lit) not in affectation)
            if not libres:
                return False
            if len(libres) == 1:
                unites.append(libres[0])
            residu.append(libres)
        if not residu:
            return True
        if not unites:
            pivot = abs(min(residu, key=len)[0])
            return any(sat(residu, {**affectation, pivot: valeur})
                       for valeur in (False, True))
        for lit in unites:
            nom, valeur = abs(lit), lit > 0
            if nom in affectation and affectation[nom] != valeur:
                return False
            affectation[nom] = valeur
        clauses = residu


def cnf_non_bornee(clauses, ordre):
    """Davis–Putnam sans plafond, hors moteur, seulement pour les petits blocs."""
    formule = {frozenset(c) for c in clauses}
    for pivot in ordre:
        positives = [c - {pivot} for c in formule if pivot in c]
        negatives = [c - {-pivot} for c in formule if -pivot in c]
        formule = {c for c in formule if pivot not in c and -pivot not in c}
        for gauche in positives:
            for droite in negatives:
                reunion = gauche | droite
                if all(-lit not in reunion for lit in reunion):
                    formule.add(reunion)
    return formule


def oracle_bloc(instance, locales):
    cnf = cnf_non_bornee(locales, instance.privees)
    n = len(instance.x)
    bord = (*instance.x, instance.a)
    interdites = set()
    admises = 0
    for valeurs in product((False, True), repeat=n + 1):
        cle = dict(zip(bord, valeurs))
        attendu = valeurs[-1] or sum(valeurs[:-1]) % 2 == 0
        assert sat(locales, cle.copy()) == attendu
        if attendu:
            admises += 1
        else:
            interdites.add(frozenset(-v if t else v for v, t in cle.items()))
    assert cnf == interdites
    assert len(cnf) == 2 ** (n - 1)
    return admises, len(cnf)


def controler_refus(refus, locales):
    p, c, d = refus.pivot, set(refus.positive), set(refus.negative)
    assert p in c and -p in d
    r = (c - {p}) | (d - {-p})
    assert tuple(sorted(r)) == refus.resolvante and len(r) > 3
    assert all(-lit not in r for lit in r)
    # Une clé qui falsifie la résolvante n'a aucune extension sous ces feuilles.
    assert not sat(locales, {abs(lit): lit < 0 for lit in r})
    # Vérifier la projection de la paire, sur chaque mot des coordonnées de r.
    noms = sorted(map(abs, r))
    for valeurs in product((False, True), repeat=len(noms)):
        affectation = dict(zip(noms, valeurs))
        assert sat((c, d), affectation.copy()) == any(
            affectation[abs(lit)] == (lit > 0) for lit in r)


def presentation_structurelle(instance, plan):
    """Remplacer chaque indice d'occurrence par sa clause canonique."""
    return tuple((g, tuple(sorted(instance.clauses[d])) if g == -1 else d)
                 for g, d in plan.noeuds)


def mesurer(n, renommage, plan_canonique, permutations):
    instance = construire(n, permuter=renommage, renommer=renommage)
    clauses = instance.clauses
    plan = selectionner(clauses) if renommage else plan_canonique
    largeur = 2 * n + 1
    assert plan.largeur_induite == largeur
    assert set(plan.ordre[:n - 1]) == set(instance.privees)
    assert plan.methode == ("degre" if largeur <= plan.seuil else "hors_promesse_coeur")
    if largeur > plan.seuil:
        assert plan.taille_coeur == 2 * n + 2
    indice = localiser(plan, instance.bloc)
    indices = feuilles(plan, indice)
    assert indices == instance.bloc
    bord = bord_recompte(clauses, indices)
    assert bord == {*instance.x, instance.a}

    _, etats, travail, refus = calculer(clauses, plan)
    assert refus is not None and len(etats) == refus.noeud
    indices_refus = feuilles(plan, refus.noeud)
    locales_refus = [clauses[j] for j in sorted(indices_refus)]
    controler_refus(refus, locales_refus)
    lieu = ("bloc" if indices_refus == indices else
            "sous-bloc" if indices_refus < indices else "ailleurs")
    # Modèle global obtenu en affectant tous les x, a et gardes à vrai.
    vrais = bord | set(instance.gardes) | set(instance.privees[1::2])
    assert all(any((abs(lit) in vrais) == (lit > 0) for lit in c) for c in clauses)

    cles = oracle_bloc(instance, [clauses[j] for j in sorted(indices)]) if n <= 8 else None
    # Séparer l'effet du changement de noms de celui de l'ordre des occurrences.
    if not renommage:
        plan_perm, perm = permutations
        assert plan.ordre == plan_perm.ordre
        assert presentation_structurelle(instance, plan) == presentation_structurelle(perm, plan_perm)
    # L'ordre témoin fait disparaître d'abord le garde positif a, puis les sorties de XOR.
    ordre = (instance.a, *reversed(instance.privees), *instance.gardes, *instance.x)
    autre = planifier_ordre(clauses, ordre)
    _, autres_etats, _, refus_autre = calculer(clauses, autre)
    assert refus_autre is None and autres_etats[-1].statut == "vrai"
    return (n, "R" if renommage else "I", len(clauses), plan.methode, plan.seuil,
            indice, len(bord), refus.noeud, lieu, len(indices_refus), refus.pivot,
            refus.positive, refus.negative, refus.resolvante, travail.paires,
            cles, autres_etats[-1].statut)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("tailles", type=int, nargs="*", default=[3, 4, 5, 6, 7, 8, 16, 32, 64])
    args = parser.parse_args()
    print("n | présentation | m | méthode | seuil | nœud bloc | bord | premier refus"
          " | position | feuilles du refus | pivot | positive | négative | résolvante"
          " | paires examinées | (admises, clauses sans plafond) | autre racine")
    for n in args.tailles:
        canonique = selectionner(construire(n).clauses)
        perm = construire(n, permuter=True)
        permutations = (selectionner(perm.clauses), perm)
        for renommage in (False, True):
            print(*mesurer(n, renommage, canonique, permutations), sep=" | ", flush=True)


if __name__ == "__main__":
    main()
