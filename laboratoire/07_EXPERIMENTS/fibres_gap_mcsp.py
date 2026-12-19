"""Rejeu de CYC-0007 sur les circuits de CYC-0005 et les transcriptions du cycle."""

from collections import defaultdict
from itertools import combinations
import json

from certificats_gap_mcsp import (
    Circuit, ET, XOR, joindre, separateur_polynome, separateur_support,
    tables_interieures, valeur,
)
from partitions_gap_mcsp import enveloppe_affine, minimum_blocs, portes_variables


def separateur_deux_variables() -> tuple[Circuit, int]:
    # d=t00, d+p=t10, d+r=t01 dans les coordonnées de la forme algébrique.
    dag = Circuit(4)
    un = 5
    produit = dag.ajouter(ET, 2, 1)
    condition = joindre(dag, XOR, [un, 0, produit])
    parite_paire = joindre(dag, XOR, [un, 0, 1, 2, 3])
    return dag, dag.ajouter(ET, parite_paire, condition)


def separateur_rapport_b() -> tuple[Circuit, int]:
    dag = Circuit(8)
    un = 9
    h = [joindre(dag, XOR, [t for t in range(8) if t & s == t]) for s in range(8)]
    a = dag.ajouter(ET, h[1], h[2])
    b = dag.ajouter(ET, a, h[4])
    i, j, k, l = [dag.ajouter(XOR, h[s], un) for s in (3, 5, 6, 7)]
    c = dag.ajouter(ET, i, j)
    f = dag.ajouter(ET, k, l)
    hauts_nuls = dag.ajouter(ET, c, f)
    return dag, dag.ajouter(ET, hauts_nuls, dag.ajouter(XOR, un, b))


def tous_les_fils(dag: Circuit, table: int) -> list[int]:
    fils = [(table >> i) & 1 for i in range(dag.entrees)] + [0, 1]
    for fonction, gauche, droite in dag.portes:
        fils.append(valeur(fonction, fils[gauche], fils[droite]))
    return fils


def controler(dag: Circuit, sortie: int, oui: set[int], admises: set[int]) -> dict:
    valeurs = [tous_les_fils(dag, t) for t in range(1 << dag.entrees)]
    acceptees = {t for t, fils in enumerate(valeurs) if fils[sortie]}
    assert oui <= acceptees <= admises
    produits = [(u, v) for f, u, v in dag.portes if f.bit_count() % 2]
    q = len(produits)
    minimum_volume = 1 << max(0, dag.entrees - q - 1)
    nombre_controles = 0
    resume = {}
    for taille in range(1, len(oui) + 1):
        for choix in combinations(sorted(oui), taille):
            ancres = set(choix)
            kappa = minimum_blocs(ancres, admises)
            v = portes_variables(dag, ancres)
            for priorite_droite in (False, True):
                pivots = []
                for gauche, droite in produits:
                    candidats = (droite, gauche) if priorite_droite else (gauche, droite)
                    constants = [i for i in candidats if len({valeurs[t][i] for t in ancres}) == 1]
                    pivots.append(constants[0] if constants else candidats[0])
                fibres = defaultdict(set)
                for t in acceptees:
                    code = tuple(valeurs[t][pivot] for pivot in pivots)
                    fibres[code].add(t)
                occupees = [cellule for cellule in fibres.values() if cellule & ancres]
                assert all(enveloppe_affine(cellule) == cellule for cellule in fibres.values())
                assert all(len(cellule) >= minimum_volume for cellule in fibres.values())
                assert kappa <= len(occupees) <= 1 << v
                volume = sum(map(len, occupees))
                assert kappa * minimum_volume <= volume <= len(admises)
                nombre_controles += 1
                if ancres == oui and not priorite_droite:
                    resume = dict(kappa=kappa, q=q, v=v, volumes_occupes=sorted(map(len, occupees)),
                                  minimum_par_fibre=minimum_volume, tables_acceptees=len(acceptees))
    return dict(controles=nombre_controles, toutes_les_ancres=resume)


def experience() -> dict:
    oui2, faciles2 = tables_interieures(2)
    oui3, faciles3 = tables_interieures(3)
    historique = separateur_polynome()
    rapport_b = separateur_rapport_b()
    assert all(historique[0].evaluer(t, historique[1]) == rapport_b[0].evaluer(t, rapport_b[1])
               for t in range(256))
    parite = Circuit(4)
    sortie_paire = joindre(parite, XOR, [5, 0, 1, 2, 3])
    partage, sortie = separateur_deux_variables()
    for _ in range(4):
        copie = partage.ajouter(ET, sortie, sortie)
        sortie = partage.ajouter(ET, copie, sortie)
    resultats = {
        "n2_exact": controler(*separateur_deux_variables(), oui2, oui2),
        "n3_historique": controler(*historique, oui3, faciles3),
        "n3_rapport_b": controler(*rapport_b, oui3, faciles3),
        "n3_selon_support": controler(*separateur_support(), oui3, faciles3),
        "n2_parite_sans_non": controler(parite, sortie_paire, oui2, faciles2),
        "n2_sortie_constante": controler(Circuit(4), 5, oui2, faciles2),
        "n2_entrees_repetees_et_partage": controler(partage, sortie, oui2, oui2),
    }
    # Deux blocs disjoints admissibles dont les enveloppes se rencontrent.
    p, r = {0, 1, 2}, {4, 8, 12}
    assert not p & r and enveloppe_affine(p) & enveloppe_affine(r) == {0}
    assert enveloppe_affine(p) | enveloppe_affine(r) <= faciles2
    return resultats


if __name__ == "__main__":
    print(json.dumps(experience(), ensure_ascii=False, indent=2))
