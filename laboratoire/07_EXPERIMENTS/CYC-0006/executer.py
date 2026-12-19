"""Géométrie d'un arbre de clauses, exécution exacte et oracle du cycle CYC-0006."""

from collections import Counter
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0004" / "deux_cnf"))
from supports import FAUX, Mesures, clause_reduite, conjonction, projeter


def bits(masque):
    while masque:
        bit = masque & -masque
        yield bit
        masque ^= bit


@dataclass
class Geometrie:
    noms: tuple
    indices: dict
    dedans: list
    bords: list
    domaines: list

    def variables(self, masque):
        return tuple(self.noms[bit.bit_length() - 1] for bit in bits(masque))


def geometrie(clauses, plan):
    noms = tuple(sorted({abs(lit) for clause in clauses for lit in clause}))
    indices = {nom: 1 << i for i, nom in enumerate(noms)}
    dedans = []
    feuilles = []
    parents = [0] * len(plan.noeuds)
    for i, (g, d) in enumerate(plan.noeuds):
        if g == -1:
            if not 0 <= d < len(clauses):
                raise ValueError("Indice d’occurrence invalide")
            feuilles.append(d)
            masque = 0
            for lit in clauses[d]:
                masque |= indices[abs(lit)]
        else:
            if not 0 <= g < i or not 0 <= d < i or g == d:
                raise ValueError("Mauvais postordre binaire")
            parents[g] += 1
            parents[d] += 1
            masque = dedans[g] | dedans[d]
        dedans.append(masque)
    if sorted(feuilles) != list(range(len(clauses))):
        raise ValueError("Les feuilles doivent couvrir chaque occurrence exactement une fois")
    if plan.noeuds and (parents[-1] or any(p != 1 for p in parents[:-1])):
        raise ValueError("Un nœud interne est partagé ou déconnecté")
    if plan.racine != (len(plan.noeuds) - 1 if plan.noeuds else None):
        raise ValueError("Racine incorrecte")

    # Les variables de l'extérieur d'un fils sont celles de son frère ou de l'extérieur.
    bords = [0] * len(dedans)
    for i in reversed(range(len(dedans))):
        g, d = plan.noeuds[i]
        if g != -1:
            bords[g] = dedans[g] & (bords[i] | dedans[d])
            bords[d] = dedans[d] & (bords[i] | dedans[g])
    domaines = [
        dedans[i] if g == -1 else bords[g] | bords[d]
        for i, (g, d) in enumerate(plan.noeuds)
    ]
    return Geometrie(noms, indices, dedans, bords, domaines)


def decrire(plan, geo):
    fusions = [i for i, (g, _) in enumerate(plan.noeuds) if g != -1]
    description = {
        "noeuds": len(geo.bords),
        "variables": len(geo.noms),
        "b": max((b.bit_count() for b in geo.bords), default=0),
        "union_enfants_max": max((geo.domaines[i].bit_count() for i in fusions), default=0),
        "domaine_max_feuilles_incluses": max((m.bit_count() for m in geo.domaines), default=0),
    }
    if plan.format == "dense":
        description.update(
            cellules_max_prevues=(1 << description["b"]) if plan.noeuds else 0,
            inspections_prevues=sum(1 << m.bit_count() for m in geo.domaines),
            inspections_fusions_prevues=sum(1 << geo.domaines[i].bit_count() for i in fusions),
        )
    return description


def images_bit(domaine, sous_masque):
    """Image de chaque bit d'une affectation d'union dans une clé compacte."""
    rang = 0
    images = []
    for bit in bits(domaine):
        image = 0
        if bit & sous_masque:
            image = 1 << rang
            rang += 1
        images.append(image)
    return images


def table_feuille(clause, geo, domaine, bord):
    images = images_bit(domaine, bord)
    indice = {bit: i for i, bit in enumerate(bits(domaine))}
    positifs = negatifs = 0
    for lit in clause:
        bit = 1 << indice[geo.indices[abs(lit)]]
        if lit > 0:
            positifs |= bit
        else:
            negatifs |= bit
    support = bytearray(1 << bord.bit_count())
    for mot in range(1 << domaine.bit_count()):
        if mot & positifs or ~mot & negatifs:
            cle = sum(images[b.bit_length() - 1] for b in bits(mot))
            support[cle] = 1
    return support


def fusion_dense(gauche, droite, bords, domaine):
    bg, bd, bp = bords
    ig = images_bit(domaine, bg)
    idr = images_bit(domaine, bd)
    ip = images_bit(domaine, bp)
    parent = bytearray(1 << bp.bit_count())
    parent[0] = gauche[0] & droite[0]
    g = d = p = 0
    # En code de Gray, un seul bit de l'union change à chaque itération.
    for k in range(1, 1 << domaine.bit_count()):
        i = (k & -k).bit_length() - 1
        g ^= ig[i]
        d ^= idr[i]
        p ^= ip[i]
        if gauche[g] and droite[d]:
            parent[p] = 1
    return parent


def support_krom(clause, enfants, domaine, bord, geo, mesures):
    if clause is None:
        lectures = sum(len(f) for f in enfants)
        formule = conjonction(c for f in enfants for c in f)
    else:
        lectures = 1
        c = clause_reduite(tuple(clause))
        formule = () if c is None else (c,)
    mesures["clauses_lues_entree"] += lectures
    pic = len(formule)
    for v in geo.variables(domaine & ~bord):
        if formule in ((), FAUX):
            break
        clauses_pivot = len(formule)
        mesures["clauses_lues_pivots"] += clauses_pivot
        m = Mesures()
        formule = projeter(formule, {v}, m)
        lectures += clauses_pivot + m.paires
        mesures["pivots"] += m.pivots
        mesures["paires_resolues"] += m.paires
        mesures["resolvantes_non_tautologiques"] += m.resolvantes_non_tautologiques
        pic = max(pic, m.pic_clauses)
    return formule, pic, lectures


def oracle_noeud(clauses, occurrences, occurrences_var, totaux, geo, i, format_, support):
    """Relire les occurrences, énumérer les affectations locales et projeter leurs modèles."""
    locales = [clauses[k] for k in occurrences]
    compte = Counter(v for k in occurrences for v in occurrences_var[k])
    bord = tuple(sorted(v for v in compte if compte[v] < totaux[v]))
    if bord != geo.variables(geo.bords[i]):
        raise AssertionError(("frontière", i, bord))
    variables = sorted(compte)
    cles = set()
    for valeurs in product((False, True), repeat=len(variables)):
        affectation = dict(zip(variables, valeurs))
        if all(any(affectation[abs(lit)] == (lit > 0) for lit in c) for c in locales):
            cles.add(tuple(affectation[v] for v in bord))
    if format_ == "krom" and any(abs(lit) not in bord for c in support for lit in c):
        raise AssertionError(("symbole Krom hors bord", i))
    for cle in product((False, True), repeat=len(bord)):
        if format_ == "dense":
            indice = sum(1 << j for j, valeur in enumerate(cle) if valeur)
            accepte = bool(support[indice])
        else:
            affectation = dict(zip(bord, cle))
            accepte = all(any(affectation[abs(lit)] == (lit > 0) for lit in c) for c in support)
        if accepte != (cle in cles):
            raise AssertionError(("support", i, cle, locales))
    return 1 << len(bord)


def executer(clauses, plan, geo, *, variables_oracle=0):
    """Le temps d'exécution additionne les durées par nœud et exclut l'oracle."""
    if plan.format not in ("krom", "dense"):
        raise ValueError(f"Format non pris en charge : {plan.format}")
    actifs, feuilles = {}, {}
    occurrences_var = [{abs(lit) for lit in c} for c in clauses]
    totaux = Counter(v for vs in occurrences_var for v in vs)
    mesures = Counter()
    pic_support = pic_inter = pic_vrai = pic_tout_vrai = 0
    noeud_tout_vrai = None
    duree = duree_oracle = 0.0
    for i, (g, d) in enumerate(plan.noeuds):
        debut = perf_counter()
        domaine, bord = geo.domaines[i], geo.bords[i]
        est_feuille = g == -1
        enfants = () if est_feuille else (actifs.pop(g), actifs.pop(d))
        if plan.format == "krom":
            support, pic, visites = support_krom(clauses[d] if est_feuille else None,
                                                 enfants, domaine, bord, geo, mesures)
            mesures["inspections_feuilles" if est_feuille else "inspections_fusions"] += visites
            pic_inter = max(pic_inter, pic)
        else:
            visitees = 1 << domaine.bit_count()
            mesures["inspections_feuilles" if est_feuille else "inspections_fusions"] += visitees
            if est_feuille:
                support = table_feuille(clauses[d], geo, domaine, bord)
            else:
                support = fusion_dense(*enfants, (geo.bords[g], geo.bords[d], bord), domaine)
            vraies = support.count(1)
            pic_vrai = max(pic_vrai, vraies)
            if vraies == len(support) and vraies > pic_tout_vrai:
                pic_tout_vrai, noeud_tout_vrai = vraies, i
        pic_support = max(pic_support, len(support))
        actifs[i] = support
        duree += perf_counter() - debut
        if variables_oracle:
            debut_oracle = perf_counter()
            # Si un enfant dépasse le plafond, son parent le dépasse également.
            if geo.dedans[i].bit_count() <= variables_oracle:
                feuilles[i] = (d,) if est_feuille else feuilles.pop(g) + feuilles.pop(d)
                mesures["cles_oracle"] += oracle_noeud(
                    clauses, feuilles[i], occurrences_var, totaux, geo, i, plan.format, support)
                mesures["noeuds_oracle"] += 1
            elif not est_feuille:
                feuilles.pop(g, None)
                feuilles.pop(d, None)
            duree_oracle += perf_counter() - debut_oracle
    verdict = True
    if plan.noeuds:
        racine = actifs[plan.racine]
        verdict = bool(racine[0]) if plan.format == "dense" else racine != FAUX
    resultat = dict(mesures, verdict_sat=verdict, enregistrements_max=pic_support,
                    duree_execution_s=duree, duree_oracle_local_s=duree_oracle)
    if plan.format == "krom":
        resultat.update(clauses_intermediaires_max=pic_inter,
                        inspections_total=sum(mesures[k] for k in
                                              ("clauses_lues_entree", "clauses_lues_pivots",
                                               "paires_resolues")))
    else:
        resultat.update(cles_vraies_max=pic_vrai, cellules_table_toute_vraie_max=pic_tout_vrai,
                        noeud_table_toute_vraie_max=noeud_tout_vrai,
                        inspections_total=mesures["inspections_feuilles"] + mesures["inspections_fusions"])
    return resultat
