"""Contrôles des descripteurs sur les occurrences d'origine et les plans du cycle 6."""

import argparse
from collections import Counter
from dataclasses import asdict
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import sys
from time import perf_counter

from fusion import calculer

DOSSIER = Path(__file__).resolve().parent
CYCLE6 = DOSSIER.parent / "CYC-0006"
sys.path.insert(0, str(CYCLE6))
from campagne import GRAINES, empreinte, hors_chronometrages, transformer
from choix import Plan
from regle import selectionner


ARCHIVE6 = CYCLE6 / "mesures.json"
ARCHIVE8 = DOSSIER / "mesures_positifs.json"
TAILLES = (5, 8, 16, 24, 32, 48)


def mots(variables):
    for valeurs in product((False, True), repeat=len(variables)):
        yield frozenset(v for v, valeur in zip(variables, valeurs) if valeur)


def lit_vrai(lit, mot):
    return lit in mot if lit > 0 else -lit not in mot


def lire(cnf, mot):
    return all(any(lit_vrai(lit, mot) for lit in clause) for clause in cnf)


def sous_arbres(clauses, plan):
    """Retrouver les occurrences et le bord de chaque sous-arbre par comptage."""
    portees = [set(map(abs, clause)) for clause in clauses]
    totaux = Counter(v for portee in portees for v in portee)
    actifs = {}
    for i, (g, d) in enumerate(plan.noeuds):
        if g == -1:
            indices, frequences = [d], Counter(portees[d])
        else:
            indices, frequences = actifs.pop(g)
            droite, freq_d = actifs.pop(d)
            indices = indices + droite
            frequences = frequences + freq_d
        actifs[i] = indices, frequences
        bord = frozenset(v for v, k in frequences.items() if k < totaux[v])
        yield i, indices, frozenset(frequences), bord


def oracle_exhaustif(locales, variables, bord, etat):
    """Projeter tous les modèles des occurrences puis comparer chacune des clés."""
    acceptes = {m & bord for m in mots(sorted(variables)) if lire(locales, m)}
    cles = 1 << len(bord)
    assert tuple(sorted(bord)) == etat.bord
    assert all(abs(v) in bord for c in etat.cnf for v in c)
    for m in mots(sorted(bord)):
        assert lire(etat.cnf, m) == (m in acceptes)
    if etat.statut == "non_constant":
        assert etat.vrai <= bord and etat.vrai in acceptes
        assert etat.faux <= bord and etat.faux not in acceptes
    elif etat.statut == "vrai":
        assert len(acceptes) == cles
    elif etat.statut == "faux":
        assert not acceptes
    else:
        assert etat.statut == "indetermine"
    return cles, len(acceptes)


def cardinal_gauche(cnf, bord, pivot):
    """Compter les clés vraies de l'enfant à partir de ses paires de variables."""
    # Pivot faux : les variables fausses forment un ensemble indépendant.
    # Dans l'ordre numérique, les premières paires du bucket forment des
    # étoiles complètes successives puis une étoile éventuellement incomplète.
    sommets = set(bord) - {pivot}
    voisins = {v: set() for v in sommets}
    for c in cnf:
        assert len(c) == 3 and pivot in c
        a, b = set(c) - {pivot}
        voisins[a].add(b)
        voisins[b].add(a)
    singletons_universels = 0
    for v in sorted(sommets):
        degre = len(voisins[v] & sommets)
        if degre < len(sommets) - 1:
            # Sur les sommets restants, chaque arête doit être incidente à v.
            assert all(not (voisins[u] & (sommets - {v})) for u in sommets - {v})
            autres = len(sommets) - 1
            independants = singletons_universels + (1 << autres) + (1 << (autres - degre))
            return (1 << (len(bord) - 1)) + independants
        singletons_universels += 1
        sommets.remove(v)
    # Le graphe résiduel était complet : le vide et les singletons conviennent.
    return (1 << (len(bord) - 1)) + singletons_universels + 1


def mesurer(n, graine, archives):
    original = list(combinations(range(1, n + 1), 3))
    clauses, _ = transformer(original, graine)
    debut = perf_counter()
    plan = selectionner(clauses)
    choix_s = perf_counter() - debut
    debut = perf_counter()
    _, etats, travail, refus = calculer(clauses, plan)
    calcul_s = perf_counter() - debut
    assert refus is None and etats[-1].bord == () and etats[-1].statut == "vrai"
    assert travail.noeuds == len(etats) == 2 * comb(n, 3) - 1

    debut = perf_counter()
    triees = [tuple(sorted(c)) for c in clauses]
    variables_clauses = [frozenset(c) for c in clauses]
    pivot = plan.ordre[0]
    bucket = {k for k, c in enumerate(clauses) if pivot in c}
    gauche = None
    cles_exhaustives = noeuds_exhaustifs = paires_mots = 0
    for i, inds, vs, bord in sous_arbres(clauses, plan):
        etat = etats[i]
        assert etat.bord == tuple(sorted(bord))
        # Les coordonnées privées mises à 1 satisfont simultanément toute
        # occurrence qui en contient. Relire les seules clauses entièrement au bord.
        visibles = {triees[k] for k in inds if variables_clauses[k] <= bord}
        assert tuple(sorted(visibles)) == etat.cnf
        if visibles:
            assert etat.statut == "non_constant" and etat.vrai <= bord and etat.faux <= bord
            # Revenir aux clauses d'entrée. Ce prolongement est maximal pour les
            # triplets positifs, donc son échec exclut tout témoin du mot faux.
            prives = vs - bord
            assert lire((clauses[k] for k in inds), etat.vrai | prives)
            assert not lire((clauses[k] for k in inds), etat.faux | prives)
            paires_mots += 1
        else:
            assert etat.statut == "vrai"
        if n <= 8:
            cles, _ = oracle_exhaustif([clauses[k] for k in inds], vs, bord, etat)
            cles_exhaustives += cles
            noeuds_exhaustifs += 1
        if len(inds) == len(bucket) and set(inds) == bucket:
            indice = plan.noeuds[i][0]
            fils = etats[indice]
            assert indice >= 0 and len(fils.bord) == n and fils.statut == "non_constant"
            assert len(fils.cnf) == len(bucket) // 2
            vraies = cardinal_gauche(fils.cnf, fils.bord, pivot)
            if n <= 16:
                assert vraies == sum(lire(fils.cnf, mot) for mot in mots(fils.bord))
            gauche = dict(indice=indice, parent=i, bord=len(fils.bord),
                          clauses=len(fils.cnf), litteraux=sum(map(len, fils.cnf)),
                          cellules_table=1 << len(fils.bord), cles_vraies=vraies)
    assert gauche is not None and travail.paires == 0
    comparaison = None
    if (n, graine) in archives:
        ancien = archives[n, graine]
        assert empreinte(clauses) == ancien["entree_sha256"]
        assert empreinte(plan.noeuds) == ancien["arbre_sha256"]
        assert empreinte(plan.ordre) == ancien["ordre_sha256"]
        assert ancien["cellules_max_prevues"] == gauche["cellules_table"]
        comparaison = dict(arbre_sha256=ancien["arbre_sha256"], execution=ancien["execution"],
                           cellules=ancien["cellules_max_prevues"],
                           inspections=ancien["inspections_prevues"])
        if ancien["execution"] == "complete":
            dense = ancien["mesures"]
            assert dense["enregistrements_max"] == comparaison["cellules"]
            assert dense["inspections_total"] == comparaison["inspections"]
            assert dense["verdict_sat"]
    return dict(n=n, graine=graine, occurrences=len(clauses), **asdict(travail),
                statuts=dict(Counter(e.statut for e in etats)), gauche=gauche,
                noeuds_oracle_exhaustif=noeuds_exhaustifs, cles_oracle_exhaustif=cles_exhaustives,
                noeuds_filtre=len(etats), paires_mots_relues=paires_mots, archive6=comparaison,
                duree_choix_s=choix_s, duree_calcul_s=calcul_s, duree_controle_s=perf_counter() - debut)


def plan_impose(arbre):
    noeuds = []

    def visiter(t):
        if isinstance(t, int):
            noeuds.append((-1, t))
        else:
            g, d = t
            gauche = visiter(g)
            droite = visiter(d)
            noeuds.append((gauche, droite))
        return len(noeuds) - 1

    visiter(arbre)
    return Plan("dense", tuple(noeuds), (), None, 0.0)


def controler_signe(clauses, plan=None):
    plan, etats, travail, refus = calculer(clauses, plan)
    cles = 0
    cardinalites = {}
    for i, inds, vs, bord in sous_arbres(clauses, plan):
        if i >= len(etats):
            break
        quantite, vraies = oracle_exhaustif([clauses[k] for k in inds], vs, bord, etats[i])
        cles += quantite
        cardinalites[i] = vraies
    return etats, travail, refus, cles, cardinalites


def cas_signes():
    cas = {}

    # Le pivot 1 possède les deux signes. La résolvante (2,3) retire 00.
    # Avec (-2,-3), le support sur (2,3) est le XOR, non unate.
    clauses = [(1, 2), (-1, 3), (-2, -3), (2, -2), (3, -3)]
    plan = plan_impose((((0, 1), 2), (3, 4)))
    etats, travail, refus, cles, card = controler_signe(clauses, plan)
    assert refus is None and etats[2].cnf == ((2, 3),)
    assert etats[4].statut == "indetermine" and card[4] == 2
    assert etats[4].cnf == ((-3, -2), (2, 3)) and travail.paires >= 1
    cas["xor_apres_resolution"] = dict(cles=cles, paires=travail.paires,
                                        vraies_noeud_4=card[4], statut=etats[4].statut)

    # Une unité visible implique déjà la résolvante sur quatre coordonnées.
    clauses = [(1, 2, 3), (-1, 4, 5), (2,), (2, -2), (3, -3), (4, -4), (5, -5)]
    plan = plan_impose((((0, 2), 1), ((3, 4), (5, 6))))
    etats, travail, refus, cles, _ = controler_signe(clauses, plan)
    assert refus is not None and refus.noeud == 4 and refus.pivot == 1
    assert refus.resolvante == (2, 3, 4, 5)
    i, inds, vs, bord = next(s for s in sous_arbres(clauses, plan) if s[0] == refus.noeud)
    assert bord == {2, 3, 4, 5}
    modeles = {m & bord for m in mots(sorted(vs)) if lire([clauses[k] for k in inds], m)}
    assert modeles == {m for m in mots(sorted(bord)) if 2 in m}
    cas["refus_syntaxique_unite_suffisante"] = dict(prefixe_cles=cles, noeud=i,
        paires=travail.paires, resolvante=refus.resolvante, cles=1 << len(bord), vraies=len(modeles))

    # Seul le troisième essai du certificateur satisfait cette CNF.
    clauses = [(1,), (-2,), (1, 3), (1, -3), (1, -1), (2, -2), (3, -3)]
    plan = plan_impose((((0, 1), (2, 3)), ((4, 5), 6)))
    etats, _, refus, cles, _ = controler_signe(clauses, plan)
    assert refus is None and etats[6].statut == "non_constant" and etats[6].vrai == {1}
    cas["troisieme_essai"] = dict(cles=cles, noeud=6, vrai=sorted(etats[6].vrai))

    # Les deux queues réunies ont quatre occurrences. Leur normalisation
    # élimine une tautologie dans le premier cas et une répétition dans l'autre.
    for nom, autre, attendu in (("resolvante_tautologique", (-1, -2, 4), ()),
                                ("resolvante_repetee", (-1, 3, 4), ((2, 3, 4),))):
        clauses = [(1, 2, 3), autre, (-2, 2), (-3, 3), (-4, 4)]
        plan = plan_impose(((0, 1), ((2, 3), 4)))
        etats, travail, refus, cles, _ = controler_signe(clauses, plan)
        assert refus is None and etats[2].cnf == attendu and travail.paires == 1
        cas[nom] = dict(cles=cles, paires=travail.paires, cnf_noeud_2=attendu)

    for nom, clauses, attendu in (
        ("clause_vide", [(), (1, -1, 2)], "faux"),
        ("litteraux_et_clauses_repetes", [(1, 1, 2), (2, 1, 1), (-1,), (-2,)], "faux"),
        ("unite", [(1,)], "vrai"),
        ("unites_contradictoires", [(1,), (-1,)], "faux"),
        ("tautologie", [(1, 2, -1)], "vrai"),
    ):
        etats, _, refus, cles, _ = controler_signe(clauses)
        assert refus is None and etats[-1].statut == attendu
        cas[nom] = dict(cles=cles, racine=attendu)
    plan, etats, travail, refus = calculer(())
    assert plan.racine is None and not etats and travail.noeuds == 0 and refus is None
    cas["conjonction_vide"] = dict(noeuds=0, racine=None)

    # Sur trois coordonnées, aucune résolvante normalisée ne peut excéder trois.
    triplets = [tuple(s * i for i, s in enumerate(signes, 1))
                for signes in product((-1, 1), repeat=3)]
    totaux = Counter()
    for k in range(9):
        for clauses in combinations(triplets, k):
            etats, travail, refus, cles, _ = controler_signe(clauses)
            assert refus is None
            sat = not clauses or etats[-1].statut == "vrai"
            assert sat == (len(clauses) < 8)
            totaux.update(formules=1, noeuds=len(etats), cles=cles, paires=travail.paires, sat=int(sat))
    cas["sous_formules_cube_3"] = dict(totaux)
    return cas


def campagne():
    archives = {(c["n"], c["graine"]): c for c in json.loads(ARCHIVE6.read_text())["cas"]
                if c["famille"] == "triplets_positifs"}
    return dict(triplets=[mesurer(n, g, archives) for n in TAILLES for g in GRAINES],
                cas_signes=cas_signes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    option = parser.add_mutually_exclusive_group()
    option.add_argument("--sortie", type=Path)
    option.add_argument("--verifier", action="store_true")
    args = parser.parse_args()
    rapport = campagne()
    texte = json.dumps(rapport, indent=2, ensure_ascii=False) + "\n"
    if args.verifier:
        reference = json.loads(ARCHIVE8.read_text())
        assert hors_chronometrages(json.loads(texte)) == hors_chronometrages(reference)
        print("18 plans positifs et les cas signés reproduits hors chronométrages.")
    elif args.sortie:
        args.sortie.write_text(texte)
    else:
        print(texte, end="")
