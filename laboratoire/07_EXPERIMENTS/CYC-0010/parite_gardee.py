"""Contrôles sur le sélecteur historique et oracle indépendant par clauses."""

import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0008"))
from adversaire import bord_recompte, construire, feuilles, localiser, sat
from fusion import calculer
from executer import geometrie
from regle import selectionner
from moteur import compiler, compiler_noeud


def oracle(clauses, bord, resultat):
    admises = 0
    for bits in product((False, True), repeat=len(bord)):
        cle = dict(zip(bord, bits))
        valeur = sat(clauses, cle.copy())
        assert resultat.accepte({v for v in bord if cle[v]}) == valeur
        admises += valeur
    return admises


def mesurer(n, renommage):
    instance = construire(n, permuter=renommage, renommer=renommage)
    clauses = instance.clauses
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    bloc = localiser(plan, instance.bloc)
    indices = feuilles(plan, bloc)
    assert indices == instance.bloc
    bord = (*instance.x, instance.a)
    assert bord_recompte(clauses, indices) == set(bord)
    assert set(geo.variables(geo.bords[bloc])) == set(bord)
    # Les étiquettes n'ont servi qu'à identifier le résultat à comparer.
    sortie = compiler_noeud(clauses, plan, geo, bloc)
    assert sortie.statut == "affine" and not sortie.visibles
    assert {frozenset((frozenset(noms), rhs) for noms, rhs in branche)
            for branche in sortie.branches} == {
                frozenset([(frozenset(instance.x), 0)]),
                frozenset([(frozenset([instance.a]), 1)])}
    assert sortie.stats["paquets"] == n - 1
    root = compiler_noeud(clauses, plan, geo, plan.racine)
    assert root.statut != "refus" and root.accepte(set())
    _, _, _, arret = calculer(clauses, plan)
    assert arret is not None and feuilles(plan, arret.noeud) <= indices
    local = [clauses[j] for j in sorted(indices)]
    admises = oracle(local, bord, sortie) if n <= 8 else None
    if admises is not None:
        assert admises == 3 * 2 ** (n - 1)
    return dict(n=n, renomme=renommage, clauses=len(clauses), noeud=bloc,
                feuilles=len(indices), bord=len(bord), ancien_arret=arret.noeud,
                travail=sortie.stats, racine=root.statut, cles_admises=admises)


def parcours_sans_etiquettes():
    """Demander systématiquement le support de chaque nœud, sous refus partiel."""
    bilan = Counter()
    for n in (3, 4, 5):
        clauses = construire(n).clauses
        plan = selectionner(clauses)
        geo = geometrie(clauses, plan)
        for i in range(len(plan.noeuds)):
            resultat = compiler_noeud(clauses, plan, geo, i)
            bilan[resultat.statut] += 1
            bord = geo.variables(geo.bords[i])
            if resultat.statut != "refus" and len(bord) <= 8:
                oracle([clauses[j] for j in feuilles(plan, i)], bord, resultat)
                bilan["noeuds_oracle"] += 1
                bilan["cles_oracle"] += 2 ** len(bord)
    return dict(bilan)


def tables_et_formules():
    """Toutes les tables ternaires, tous les bords, puis des entrées mélangées."""
    noms = (7, 10**45 + 27, 209)
    interdites = [tuple(-v if bit else v for v, bit in zip(noms, bits))
                  for bits in product(range(2), repeat=3)]
    bilan = Counter()
    for masque in range(256):
        clauses = [c for i, c in enumerate(interdites) if masque >> i & 1]
        for sous in range(8):
            bord = tuple(v for i, v in enumerate(noms) if sous >> i & 1)
            resultat = compiler(clauses, bord)
            assert resultat.statut != "refus"
            oracle(clauses, bord, resultat)
            bilan["projections_ternaires"] += 1
            bilan["cles_ternaires"] += 2 ** len(bord)

    rng = Random(101027)
    for _ in range(240):
        clauses = [tuple(rng.choice((-1, 1)) * rng.randrange(1, 8)
                         for _ in range(rng.choices((0, 1, 2, 3), (1, 6, 20, 55))[0]))
                   for _ in range(rng.randrange(1, 25))]
        bord = tuple(v for v in range(1, 8) if rng.randrange(2))
        resultat = compiler(clauses, bord)
        bilan["formules_" + resultat.statut] += 1
        if resultat.statut != "refus":
            oracle(clauses, bord, resultat)
            bilan["cles_aleatoires"] += 2 ** len(bord)
    return dict(bilan)


if __name__ == "__main__":
    resultats = [mesurer(n, renomme)
                 for n in (3, 4, 5, 6, 7, 8, 16, 32, 64)
                 for renomme in (False, True)]
    print(json.dumps(dict(gardee=resultats, parcours=parcours_sans_etiquettes(),
                          controles=tables_et_formules()), ensure_ascii=False, indent=2))
