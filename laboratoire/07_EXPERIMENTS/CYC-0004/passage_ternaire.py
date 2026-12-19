"""Supports de 3-CNF conditionnés sur un ensemble qui rencontre les clauses ternaires."""

from itertools import product
import json
from pathlib import Path
from random import Random
import sys
from time import perf_counter_ns

sys.path.insert(0, str(Path(__file__).parent / "deux_cnf"))
from supports import Mesures, clause_reduite, conjonction, decrire, projeter


def normaliser(c):
    lits = set(c)
    return None if any(-a in lits for a in lits) else tuple(sorted(lits))


def couverture(clauses):
    ternaires = [frozenset(map(abs, c)) for c in clauses if c is not None and len(c) == 3]

    def chercher(reste, budget):
        if not reste:
            return ()
        if not budget:
            return None
        for v in sorted(reste[0]):
            suite = chercher([c for c in reste if v not in c], budget - 1)
            if suite is not None:
                return (v, *suite)
        return None

    for taille in range(len(ternaires) + 1):
        solution = chercher(ternaires, taille)
        if solution is not None:
            return tuple(sorted(solution))
    raise AssertionError("Couverture absente.")


def calculer(clauses, arbre):
    noeuds = decrire(clauses, arbre)
    simplifiees = [normaliser(c) for c in clauses]
    d = couverture(simplifiees)
    fixes = set(d)
    lignes = [[] for _ in noeuds]
    paires = 0
    for valeurs in product((False, True), repeat=len(d)):
        assign = dict(zip(d, valeurs))
        conditionnelles = []
        for i, t in enumerate(noeuds):
            if t.feuille is not None:
                c = simplifiees[t.feuille]
                if c is None or any(assign.get(abs(v)) == (v > 0) for v in c):
                    f = ()
                else:
                    restant = clause_reduite(tuple(v for v in c if abs(v) not in fixes))
                    f = () if restant is None else (restant,)
                actuelles = t.interieur
            else:
                f = conjonction(c for j in t.enfants for c in conditionnelles[j])
                actuelles = set().union(*(noeuds[j].bord for j in t.enfants))
            compteurs = Mesures()
            f = projeter(f, actuelles.difference(t.bord, fixes), compteurs)
            paires += compteurs.paires
            conditionnelles.append(f)
            lignes[i].append((assign, f))
    return d, noeuds, lignes, paires


def satisfait(clauses, valeurs):
    return all(any(valeurs[abs(v)] == (v > 0) for v in c) for c in clauses)


def campagne():
    rng = Random(4004)
    cas = [((1, 2, 3), (-1, 4, 5), (-2,), (2,)),
           ((1, 2, 3), (4, 5, 6), (-1,), (-4,)),
           ((1, -1, 2), (3, 3, -4), (), (1,))]
    for _ in range(90):
        cas.append(tuple(tuple(rng.choice((-1, 1)) * v for v in rng.sample(range(1, 7), rng.randint(1, 3)))
                         for _ in range(4)))
    total = cles = paires = maximum = pic_clauses = branches = 0
    for clauses in cas:
        for arbre in (((0, 1), (2, 3)), (0, (1, (2, 3)))):
            d, noeuds, lignes, travail = calculer(clauses, arbre)
            maximum = max(maximum, len(d))
            paires += travail
            branches += 1 << len(d)
            desc = []
            for i, t in enumerate(noeuds):
                indices = ([t.feuille] if t.feuille is not None else
                           [j for enfant in t.enfants for j in desc[enfant]])
                desc.append(indices)
                internes = sorted(t.interieur)
                f = [clauses[j] for j in indices]
                temoins = set()
                for vals in product((False, True), repeat=len(internes)):
                    x = dict(zip(internes, vals))
                    if satisfait(f, x):
                        temoins.add(tuple(x[v] for v in t.bord))
                pic_clauses = max(pic_clauses, sum(len(restant) for _, restant in lignes[i]))
                for cle in product((False, True), repeat=len(t.bord)):
                    visible = dict(zip(t.bord, cle))
                    observe = any(all(visible.get(v, b) == b for v, b in a.items())
                                  and satisfait(restant, visible) for a, restant in lignes[i])
                    assert observe == (cle in temoins), (clauses, arbre, t.bord, cle)
                    cles += 1
            total += 1
    return dict(formules=len(cas), passages=total, cles=cles, plus_grande_couverture=maximum,
                branches_conditionnelles=branches, paires_de_resolution=paires,
                max_clauses_toutes_branches_par_noeud=pic_clauses)


if __name__ == "__main__":
    debut = perf_counter_ns()
    print(json.dumps(campagne(), ensure_ascii=False, sort_keys=True))
    print(f"Durée de campagne avec oracle : {(perf_counter_ns()-debut)/1e6:.1f} ms", file=sys.stderr)
