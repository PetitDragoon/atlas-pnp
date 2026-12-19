"""Contrôles finis à partir des x originaux, sans réutiliser l'algèbre du compteur."""

from collections import Counter
from dataclasses import dataclass
from typing import Optional

from recollement import Arbre, Clause, Equations, compter


@dataclass(frozen=True)
class Instance:
    n: int
    equations: Equations
    clauses: tuple[Clause, ...]


def egal(observe, attendu, objet):
    if observe != attendu:
        raise AssertionError(f"{objet} : obtenu {observe!r}, attendu {attendu!r}")


def engendrer(vecteurs):
    ensemble = {0}
    for v in vecteurs:
        ensemble |= {u ^ v for u in ensemble}
    return ensemble


def nombre_solutions(n, equations):
    """Second calcul, pour inclusion-exclusion. Pivots de poids faible."""
    lignes = [a | (b << n) for a, b in equations]
    rang = 0
    for i in range(n):
        pivot = next((j for j in range(rang, len(lignes)) if lignes[j] >> i & 1), None)
        if pivot is None:
            continue
        lignes[rang], lignes[pivot] = lignes[pivot], lignes[rang]
        for j in range(rang + 1, len(lignes)):
            if lignes[j] >> i & 1:
                lignes[j] ^= lignes[rang]
        rang += 1
    return 0 if any(lignes[rang:]) else 1 << (n - rang)


def inclusion_exclusion(instance, feuilles, bord, eta, libres, fibre):
    lignes = list(instance.equations)
    for j, vecteur in enumerate(bord):
        original = sum(1 << i for k, i in enumerate(libres) if vecteur >> k & 1)
        lignes.append((original, eta >> j & 1))
    familles = []
    for f in feuilles:
        familles.append([(1 << (abs(lit) - 1), int(lit < 0)) for lit in instance.clauses[f]])
    total = 0
    for choix in range(1 << len(feuilles)):
        contraintes = lignes.copy()
        for j, famille in enumerate(familles):
            if choix >> j & 1:
                contraintes.extend(famille)
        signe = (-1) ** choix.bit_count()
        total += signe * nombre_solutions(instance.n, contraintes)
    quotient, reste = divmod(total, fibre)
    egal(reste, 0, "taille des fibres pour inclusion-exclusion")
    return quotient


def controle(instance: Instance, arbre: Optional[Arbre], detail=False):
    n, equations, clauses = instance.n, instance.equations, instance.clauses
    compte, p, racine = compter(n, equations, clauses, arbre)
    solutions_h = [
        x for x in range(1 << n)
        if all((x & a).bit_count() % 2 == b for a, b in equations)
    ]
    def clause_fausse(x, clause):
        return not any(((x >> (abs(lit) - 1)) & 1) != (lit < 0) for lit in clause)

    fausses = {
        x: sum(clause_fausse(x, c) << i for i, c in enumerate(clauses))
        for x in solutions_h
    }
    direct = sum(masque == 0 for masque in fausses.values())
    egal(compte, direct, "compte global sur les x originaux")
    egal(p is None, not solutions_h, "compatibilité de H")
    mesures = Counter({"passages": 1, "x_originaux_enumeres": 1 << n})
    rapport = {"compte": compte}
    if p is None:
        mesures["incompatibles"] = 1
        return mesures, rapport

    # Les paramètres annoncés par Gauss sont des variables libres originales.
    # Observer directement les x aux points z=0 et z=e_j donne les formes.
    d = len(p.libres)
    coord = {x: sum(((x >> i) & 1) << j for j, i in enumerate(p.libres)) for x in solutions_h}
    inverse = {z: x for x, z in coord.items()}
    egal(len(inverse), len(solutions_h), "injectivité des coordonnées libres")
    egal(set(inverse), set(range(1 << d)), "surjectivité des coordonnées libres")
    x0 = inverse[0]
    formes = [
        sum((((inverse[1 << j] ^ x0) >> i) & 1) << j for j in range(d))
        for i in range(n)
    ]
    egal(p.variables, [((x0 >> i) & 1, a) for i, a in enumerate(formes)], "formes affines")
    for x, z in coord.items():
        variation = sum(((a & z).bit_count() % 2) << i for i, a in enumerate(formes))
        egal(variation ^ x0, x, "paramétrisation sur chaque point")
    if racine is None:
        egal((arbre, clauses), (None, ()), "conjonction vide")
        mesures["conjonctions_vides_compatibles"] = 1
        return mesures, rapport

    variables = [{abs(lit) - 1 for lit in c} for c in clauses]
    toutes = set(range(len(clauses)))
    tables = []
    largeurs = []
    dimensions = []

    def parcourir(sous_arbre, noeud):
        if isinstance(sous_arbre, int):
            egal(len(noeud.enfants), 0, "feuille")
            feuilles = [sous_arbre]
        else:
            egal(len(noeud.enfants), len(sous_arbre), "arité")
            feuilles = []
            for sous, fils in zip(sous_arbre, noeud.enfants):
                feuilles.extend(parcourir(sous, fils))
        internes = set().union(*(variables[i] for i in feuilles))
        externes = set().union(*(variables[i] for i in toutes.difference(feuilles)))
        espace = engendrer(formes[i] for i in internes)
        dehors = engendrer(formes[i] for i in externes)
        bord = espace & dehors
        egal(engendrer(noeud.espace), espace, "espace local")
        egal(1 << len(noeud.espace), len(espace), "base locale libre")
        egal(engendrer(noeud.bord), bord, "espace de bord")
        egal(1 << len(noeud.bord), len(bord), "base de bord libre")
        largeurs.append(len(noeud.bord))
        if len(noeud.enfants) == 2:
            gauche, droite = noeud.enfants
            taille = len(engendrer(gauche.bord + droite.bord))
            egal(1 << noeud.dimension_fusion, taille, "nombre de contributions parcourues")
            dimensions.append(noeud.dimension_fusion)
            mesures["fusions"] += 1
            mesures["indices_theta"] += taille

        # Deux solutions donnent la même évaluation locale ssi elles ont
        # les mêmes valeurs sur les variables originales des feuilles internes.
        masque_vars = sum(1 << i for i in internes)
        masque_feuilles = sum(1 << i for i in feuilles)
        groupes = [set() for _ in range(len(bord))]
        for x, z in coord.items():
            if fausses[x] & masque_feuilles == 0:
                eta = sum(((z & v).bit_count() % 2) << j for j, v in enumerate(noeud.bord))
                groupes[eta].add(x & masque_vars)
        attendue = list(map(len, groupes))
        egal(noeud.table, attendue, f"chaque case des feuilles {feuilles}")
        mesures["tables"] += 1
        mesures["cases"] += len(attendue)
        mesures["cases_nulles"] += attendue.count(0)
        if detail:
            fibre = len(solutions_h) // len(espace)
            ie = [
                inclusion_exclusion(instance, feuilles, noeud.bord, eta, p.libres, fibre)
                for eta in range(len(bord))
            ]
            egal(ie, attendue, "inclusion-exclusion par rang sur les x")
            mesures["cases_inclusion_exclusion"] += len(ie)
            tables.append({"feuilles": feuilles, "base_bord": noeud.bord,
                           "table": noeud.table, "dimension_fusion": noeud.dimension_fusion})
        return feuilles

    egal(sorted(parcourir(arbre, racine)), sorted(toutes), "couverture des feuilles")
    w = max(largeurs)
    q = max(dimensions, default=0)
    if q > 2 * w:
        raise AssertionError(f"dimension de fusion {q} > 2 × {w}")
    mesures[f"largeur_{w}"] = 1
    rapport.update(largeur=w, dimension_fusion_max=q, facteur_invisible=1 << (d - len(racine.espace)))
    if detail:
        rapport["tables"] = tables
    return mesures, rapport
