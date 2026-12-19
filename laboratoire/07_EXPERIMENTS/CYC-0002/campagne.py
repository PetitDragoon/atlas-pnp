"""Lancer avec python3 -B campagne.py. Le JSON déterministe est écrit sur stdout."""

import json
import math
import random
from collections import Counter
from itertools import product
from unittest.mock import patch

import recollement
from oracle import Instance, controle, egal, engendrer


def equilibre(indices):
    if len(indices) == 1:
        return indices[0]
    milieu = len(indices) // 2
    return equilibre(indices[:milieu]), equilibre(indices[milieu:])


def peigne(indices):
    arbre = indices[0]
    for indice in indices[1:]:
        arbre = (arbre, indice)
    return arbre


def cas_figes():
    trois = ((0, 1), 2)
    unitaires = ((1,), (2,), (3,))
    parite = ((7, 0),)
    familles = [
        ("aucune_variable", Instance(0, (), ()), None, 1),
        ("ligne_nulle_impossible", Instance(0, ((0, 1),), ()), None, 0),
        ("incompatible", Instance(2, ((1, 0), (1, 1)), ((2,),)), 0, 0),
        ("conjonction_vide", Instance(5, (), ()), None, 32),
        ("rang_fort", Instance(12, tuple((1 << i, i % 2) for i in range(11)), ()), None, 2),
        ("rang_plein", Instance(5, tuple((1 << i, i % 2) for i in range(5)), ()), None, 1),
        ("clause_vide", Instance(3, (), ((),)), 0, 0),
        ("constante_fausse", Instance(4, ((1, 1),), ((-1,),)), 0, 0),
        ("constante_vraie", Instance(4, ((1, 1),), ((1,),)), 0, 8),
        ("aucun_parametre_vraie", Instance(1, ((1, 0),), ((-1,),)), 0, 1),
        ("aucun_parametre_fausse", Instance(1, ((1, 0),), ((1,),)), 0, 0),
        ("clause_dupliquee", Instance(4, (), ((1, 2, 3),) * 2), (0, 1), 14),
        ("litteraux_repetes", Instance(3, (), ((1, 1, 1), (-1, 2, 1))), (0, 1), 4),
        ("dependance_collective", Instance(4, parite, unitaires), trois, 0),
        ("dependance_compatible", Instance(4, parite, ((1,), (2,), (-3,))), trois, 2),
        ("translation_non_nulle", Instance(4, ((7, 1),), unitaires), trois, 2),
        ("clauses_mixtes", Instance(4, parite, ((1, 2, 3), (-1, -2, 3))), (0, 1), 4),
        ("noeuds_unaires", Instance(4, parite, unitaires), (((0,), (1,)), ((2,),)), 0),
        ("trois_litteraux_distincts",
         Instance(6, parite + ((16, 0), (32, 0)), tuple((i, 5, 6) for i in (1, 2, 3))),
         trois, 0),
    ]
    # a_i,b_i,c_i pour i=1,...,4 et c_i=a_i+b_i. Tous les a,b sont forcés à 1.
    lignes = tuple(((1 << i) | (1 << (4 + i)) | (1 << (8 + i)), 0) for i in range(4))
    clauses = tuple((i,) for i in range(1, 9)) + tuple((-i,) for i in range(9, 13))
    arbre = ((equilibre(range(4)), equilibre(range(4, 8))), equilibre(range(8, 12)))
    familles.append(("largeur_quatre", Instance(12, lignes, clauses), arbre, 1))
    return familles


def temoins():
    mesures = Counter()
    rapports = {}
    for nom, instance, arbre, attendu in cas_figes():
        compteurs, rapport = controle(instance, arbre, detail=True)
        egal(rapport["compte"], attendu, nom)
        mesures.update(compteurs)
        rapports[nom] = {
            "n": instance.n, "H": instance.equations, "clauses": instance.clauses,
            "arbre": arbre, "attendu": attendu, **rapport,
        }
    ref = rapports["dependance_collective"]
    feuilles = [t for t in ref["tables"] if len(t["feuilles"]) == 1]
    droites = [engendrer(t["base_bord"]) for t in feuilles]
    egal([u & v for i, u in enumerate(droites) for v in droites[i + 1:]], [{0}] * 3,
         "intersections deux à deux")
    naif = math.prod(sum(t["table"]) for t in feuilles) * ref["facteur_invisible"]
    egal((naif, ref["compte"]), (2, 0), "contre-exemple au produit des trois tables isolées")
    egal((rapports["largeur_quatre"]["largeur"], rapports["largeur_quatre"]["dimension_fusion_max"]),
         (4, 8), "fusion à deux fois la largeur")
    return mesures, rapports, {"produit_des_comptes_isoles_avec_facteur_invisible": naif,
                              "compte_exact": ref["compte"], "temoin": "dependance_collective"}


def familles_exhaustives():
    # 17 listes de lignes, dont certaines définissent le même espace affine.
    systemes = [()] + [((a, b),) for a, b in product(range(8), range(2))]
    clauses = [
        tuple((i + 1) * signe for i, signe in enumerate(signes) if signe)
        for signes in product((-1, 0, 1), repeat=3)
    ]
    paires = Counter()
    triples = Counter()
    for lignes in systemes:
        for paire in product(clauses, repeat=2):
            mesures, _ = controle(Instance(3, lignes, paire), (0, 1))
            paires.update(mesures)
        for lits in product((-3, -2, -1, 1, 2, 3), repeat=3):
            instance = Instance(3, lignes, tuple((lit,) for lit in lits))
            mesures, gauche = controle(instance, ((0, 1), 2))
            triples.update(mesures)
            mesures, droite = controle(instance, (0, (1, 2)))
            triples.update(mesures)
            egal(gauche["compte"], droite["compte"], "deux parenthésages ordonnés")
    egal(paires["passages"], 17 * 27 ** 2, "exhaustion des paires")
    egal(triples["passages"], 17 * 6 ** 3 * 2, "exhaustion des triples")
    return paires, triples


def echantillons():
    mesures = Counter()
    graines = (20261127, 83, 452)
    multi_largeurs = 0
    arbres_distincts = Counter()
    for graine in graines:
        rng = random.Random(graine)
        for j in range(32):
            n = rng.randint(4, 8)
            m = rng.randint(4, 8)
            point = rng.randrange(1 << n)
            masques = [rng.randrange(1 << n) for _ in range(rng.randint(0, n - 1))]
            lignes = tuple((a, (a & point).bit_count() % 2) for a in masques)
            if j % 5 == 1 and lignes:
                lignes += lignes[:1]  # Équation redondante.
            if j % 11 == 0:
                lignes += ((0, 1),)
            clauses = tuple(
                tuple(rng.choice((-1, 1)) * rng.randint(1, n) for _ in range(rng.randint(1, 3)))
                for _ in range(m)
            )
            instance = Instance(n, lignes, clauses)
            indices = list(range(m))
            permutation = rng.sample(indices, len(indices))
            arbres = dict.fromkeys((equilibre(indices), peigne(indices), peigne(indices[::-1]),
                                    equilibre(permutation)))
            comptes = set()
            largeurs = set()
            for arbre in arbres:
                nombre, rapport = controle(instance, arbre)
                comptes.add(rapport["compte"])
                if "largeur" in rapport:
                    largeurs.add(rapport["largeur"])
                mesures.update(nombre)
            egal(len(comptes), 1, "invariance sur les arbres du même échantillon")
            multi_largeurs += len(largeurs) > 1
            arbres_distincts[len(arbres)] += 1
    profil = {"graines": graines, "instances": 32 * len(graines),
              "instances_par_nombre_arbres_distincts": arbres_distincts,
              "instances_avec_largeurs_differentes": multi_largeurs}
    return mesures, profil


def sensibilite():
    """Une case corrompue dont le partenaire vaut zéro reste invisible à la racine."""
    remplir_initial = recollement.remplir
    def omettre_case(noeud, dehors):
        remplir_initial(noeud, dehors)
        if noeud.dimension_fusion == 2:
            noeud.table[0] = 0

    def ignorer_invisible(n, equations, clauses, arbre):
        _, p, racine = recollement.compter(n, equations, clauses, arbre)
        return racine.table[0], p, racine

    def echec_attendu(instance, arbre, cible, remplacement, controle_attendu):
        with patch(cible, remplacement):
            try:
                controle(instance, arbre)
            except AssertionError as erreur:
                if not str(erreur).startswith(controle_attendu):
                    raise
                return str(erreur)
        raise AssertionError(f"Erreur injectée non détectée : {cible}")

    return {
        "case_interne_sans_effet_sur_la_racine": echec_attendu(
            Instance(4, ((7, 0),), ((1,), (2,), (3,))), ((0, 1), 2),
            "recollement.remplir", omettre_case, "chaque case des feuilles [0, 1]"),
        "facteur_invisible_omis": echec_attendu(
            Instance(4, (), ((1, 2, 3),) * 2), (0, 1),
            "oracle.compter", ignorer_invisible, "compte global sur les x originaux"),
    }


def campagne():
    t, rapports, naif = temoins()
    p, trip = familles_exhaustives()
    e, profil = echantillons()
    return {
        "cycle": "CYC-0002", "version": 1, "ecarts": 0,
        "total": t + p + trip + e, "passages_par_famille": {
            "temoins": t, "paires_exhaustives": p, "triples_exhaustifs_deux_arbres": trip,
            "echantillons": e,
        },
        "profil_echantillons": profil, "temoins": rapports, "fusion_naive": naif,
        "erreurs_injectees_detectees": sensibilite(),
    }


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2, sort_keys=True))
