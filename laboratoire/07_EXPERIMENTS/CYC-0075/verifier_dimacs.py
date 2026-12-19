"""Vérifier les clauses exportées et compter les cycles par leurs demi-chemins."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "experiences"))
from reseau_glace import reseau


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def lire_clause(ligne):
    entiers = tuple(map(int, ligne.split()))
    exiger(entiers and entiers[-1] == 0, "clause incomplète")
    exiger(all(1 <= abs(i) <= 864 for i in entiers[:-1]), "variable hors domaine")
    return entiers[:-1]


def verifier_quota(clauses, incidentes):
    exiger(len(incidentes) == 4, "site de degré différent de quatre")
    exiger(all(abs(i) in incidentes for c in clauses for i in c), "quota non local")
    for bits in product((False, True), repeat=4):
        valeurs = dict(zip(incidentes, bits))
        accepte = all(any(valeurs[abs(i)] == (i > 0) for i in c) for c in clauses)
        exiger(accepte == (sum(bits) == 2), "table de vérité du quota incorrecte")


def verifier_direction(clause, aretes):
    """Orienter chaque arête pour que son littéral soit faux, puis suivre les arcs."""
    exiger(len(clause) in (4, 6, 8, 10, 12), "longueur hors du plafond")
    suivants = {}
    for lit in clause:
        exiger(abs(lit) != 1, "présence de la liaison lue")
        a, b = aretes[abs(lit) - 1]
        u, v = (a, b) if lit < 0 else (b, a)
        exiger(u not in suivants, "deux sorties sur le support")
        suivants[u] = v
    exiger(set(suivants.values()) == set(suivants), "support déséquilibré")
    depart = next(iter(suivants))
    u = depart
    visites = set()
    while u not in visites:
        visites.add(u)
        u = suivants[u]
    exiger(u == depart and len(visites) == len(clause), "support non simple ou disjoint")


def compter_demi_chemins(adjacences):
    """Joindre deux chemins de même longueur du minimum à son site opposé."""
    comptes = Counter()
    for depart in range(len(adjacences)):
        chemins = [(depart, 1 << depart)]
        for longueur in range(1, 7):
            suivants = []
            groupes = defaultdict(list)
            for u, masque in chemins:
                for v in adjacences[u]:
                    bit = 1 << v
                    if v <= depart or masque & bit:
                        continue
                    nouveau = masque | bit
                    suivants.append((v, nouveau))
                    # Seuls les sommets intérieurs des deux chemins doivent être disjoints.
                    groupes[v].append(masque ^ (1 << depart))
            if longueur >= 2:
                comptes[2 * longueur] += sum(
                    (premier & second) == 0
                    for groupe in groupes.values()
                    for premier, second in combinations(groupe, 2)
                )
            chemins = suivants
    return comptes


def verifier(chemin):
    sites, aretes = reseau(6)
    exiger(len(sites) == 432 and len(aretes) == 864, "dimensions incorrectes")
    exiger(len(set(aretes)) == 864, "liaisons parallèles")
    incidentes = [[] for _ in sites]
    adjacences = [[] for _ in sites]
    for e, (a, b) in enumerate(aretes):
        exiger(a % 2 == 0 and b % 2 == 1, "bipartition incorrecte")
        incidentes[a].append(e + 1)
        incidentes[b].append(e + 1)
        if e:
            adjacences[a].append(b)
            adjacences[b].append(a)
    supports = {}
    reference = Counter()
    with chemin.open(encoding="ascii") as entree:
        exiger(next(entree).split() == ["p", "cnf", "864", "115171"], "en-tête inattendu")
        clauses = map(lire_clause, entree)
        exiger(next(clauses) == (1,), "lecture incorrecte")
        for site in incidentes:
            verifier_quota([next(clauses) for _ in range(8)], site)
            exiger(sum((i - 1) % 4 < 2 for i in site) == 2, "P ne respecte pas le quota")
        n = 1 + 8 * len(sites)
        for clause in clauses:
            n += 1
            verifier_direction(clause, aretes)
            support = tuple(sorted(abs(i) for i in clause))
            signes = frozenset(i for i in clause if i > 0)
            if support in supports:
                premiere = supports[support]
                exiger(premiere is not None and signes == set(support) - premiere,
                       "direction dupliquée ou troisième clause")
                supports[support] = None
            else:
                supports[support] = signes
            if all(((abs(i) - 1) % 4 < 2) == (i < 0) for i in clause):
                reference[len(clause)] += 1
    exiger(n == 115171, "nombre de clauses incohérent")
    exiger(all(s is None for s in supports.values()), "direction absente")
    inventaire = Counter(map(len, supports))
    comptage = compter_demi_chemins(adjacences)
    exiger(all(comptage[k] == inventaire[k] for k in range(4, 13, 2)), "inventaire incomplet")
    exiger(reference and min(reference) == 12, "minimum incorrect pour P")
    print("Supports par longueur (demi-chemins) :", sorted(comptage.items()))
    print("Supports dirigés dans P au plafond douze :", sorted(reference.items()))
    print(n, "clauses vérifiées")


if __name__ == "__main__":
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("cnf", type=Path)
    verifier(arguments.parse_args().cnf)
