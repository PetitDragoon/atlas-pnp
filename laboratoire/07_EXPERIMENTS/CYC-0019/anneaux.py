"""Campagne CYC-0019 du 28 novembre 2026 sur les anneaux uniformes et dispersés."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb, isqrt
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0012"))
from campagne import emballer, feuilles, geometrie, localiser, portes_ou_et, sat, selectionner

sys.path.insert(0, str(ICI.parent / "CYC-0014"))
from espaces import compiler
from reduction import reduire, verifier_domaine


def noms(clauses):
    return {abs(lit) for clause in clauses for lit in clause}


def construire(n, r, disperse, renomme):
    if n < 3 or r < 3:
        raise ValueError("La construction demande n et r au moins égaux à trois.")
    clauses, indices, bord, modele = portes_ou_et(n, False)
    portes = [clauses[i] for i in sorted(indices)]
    anciens = sorted(noms(portes))
    if disperse and (r <= len(anciens) or any(r % i == 0 for i in range(2, isqrt(r) + 1))):
        raise ValueError("Le rayon dispersé doit être premier et dépasser 4n−2.")
    anneau = range(max(anciens) + 1, max(anciens) + 1 + r)
    locales = portes.copy()
    for rang, v in enumerate(anciens, 1):
        pas = rang if disperse else 1
        lit = v if v in modele else -v
        locales.extend((lit, -h, anneau[(i + pas) % r]) for i, h in enumerate(anneau))
    return emballer(locales, bord, modele.intersection(anciens), renomme)


def inspecter_anneau(locales, n, r, disperse, modele):
    """Retrouver les anciens noms par les clauses binaires, y compris après permutation."""
    anciens = noms(c for c in locales if len(c) == 2)
    frais = noms(locales) - anciens
    assert len(anciens) == 4 * n - 2 and len(frais) == r
    portes, arcs = [], {v: {} for v in anciens}
    for clause in locales:
        if noms([clause]) <= anciens:
            portes.append(clause)
            continue
        lit, = (l for l in clause if abs(l) in anciens)
        assert (lit > 0) == (abs(lit) in modele)
        origine, = (-l for l in clause if l < 0 and -l in frais)
        cible, = (l for l in clause if l in frais)
        assert origine not in arcs[abs(lit)]
        arcs[abs(lit)][origine] = cible
    assert len(portes) == 9 * n - 8
    for successeur in arcs.values():
        marques = set()
        courant = min(frais)
        while courant not in marques:
            marques.add(courant)
            courant = successeur[courant]
        assert marques == frais and courant == min(frais)
    multiplicites = Counter(arete for successeur in arcs.values() for arete in successeur.items())
    assert set(multiplicites.values()) == {1 if disperse else len(anciens)}
    return tuple(portes), frais


def dimacs(clauses):
    lignes = [f"p cnf {max(noms(clauses))} {len(clauses)}"]
    lignes.extend(" ".join(map(str, (*c, 0))) for c in clauses)
    return "\n".join(lignes) + "\n"


def instance(n, r, disperse, renomme):
    clauses, indices, ports, modele = construire(n, r, disperse, renomme)
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    i = localiser(plan, indices)
    assert i != plan.racine and feuilles(plan, i) == indices
    locales = tuple(clauses[j] for j in sorted(indices))
    exterieures = tuple(c for j, c in enumerate(clauses) if j not in indices)
    bord = set(geo.variables(geo.bords[i]))
    assert set(ports) == bord == noms(locales) & noms(exterieures)
    assert not geo.bords[plan.racine]
    assert set(plan.ordre[:len(noms(locales) - bord)]) == noms(locales) - bord
    portes, frais = inspecter_anneau(locales, n, r, disperse, modele)
    for vrais in (modele - frais, modele | frais):
        assert all(any((lit > 0) == (abs(lit) in vrais) for lit in c) for c in clauses)
    assert len(locales) == 9 * n - 8 + r * (4 * n - 2)
    assert len(exterieures) == comb(4 * n - 1 + r, 2)
    return clauses, locales, ports, portes, frais, plan, i


def verdict(sortie, i):
    releve = dict(statut=sortie.statut, tables=sortie.stats["tables"],
                  parites_retenues=sortie.stats["retenus"])
    if sortie.statut == "refus":
        motif = sortie.motif["resolution"]
        pivot = motif["pivot"]
        pos, neg = set(motif["positive"]), set(motif["negative"])
        assert pivot in pos and -pivot in neg and motif["noeud"] == i
        resolvante = (pos - {pivot}) | (neg - {-pivot})
        assert set(motif["resolvante"]) == resolvante and len(resolvante) > 3
        assert all(-lit not in resolvante for lit in resolvante)
        releve["resolution"] = motif
    else:
        releve["branches"] = sortie.branches
    return releve


def forme(clauses):
    return {tuple(sorted(clause)) for clause in clauses}


def paires_repetees(locales, bord):
    tiers = defaultdict(set)
    for c in forme(locales):
        if len(c) == 3:
            for paire in combinations(c, 2):
                if set(map(abs, paire)).isdisjoint(bord):
                    autre, = set(c).difference(paire)
                    tiers[paire].add(abs(autre))
    return {paire for paire, autres in tiers.items() if len(autres) >= 2}


def controler_certificats(clauses, bord, certificats, residu):
    courantes = forme(clauses)
    releves = []
    for cert in certificats:
        domaine = set(cert.domaine)
        vrais = set(cert.vrais)
        assert vrais <= domaine and domaine and domaine.isdisjoint(bord)
        touches = {c for c in courantes if any(abs(l) in domaine for l in c)}
        assert set(cert.clauses) == touches and touches
        affectation = vrais | {-v for v in domaine - vrais}
        assert all(affectation.intersection(c) for c in touches)
        courantes -= touches
        releves.append(dict(methode=cert.methode, domaine=cert.domaine,
                            vrais=cert.vrais, retraits=len(touches)))
    assert courantes == forme(residu)
    return releves


def inventorier(locales, bord, frais):
    """Essayer indépendamment toutes les affectations partielles du plus petit bloc."""
    prives = sorted(noms(locales) - set(bord))
    couverts = {lit: sum(1 << i for i, c in enumerate(locales) if lit in c)
                for v in prives for lit in (v, -v)}
    essais = 0
    admis = []
    for valeurs in product((-1, 0, 1), repeat=len(prives)):
        if not any(valeurs):
            continue
        essais += 1
        touchees = satisfaites = 0
        for v, bit in zip(prives, valeurs):
            if bit:
                touchees |= couverts[v] | couverts[-v]
                satisfaites |= couverts[bit * v]
        if satisfaites == touchees:
            admis.append(tuple(v * bit for v, bit in zip(prives, valeurs) if bit))
    signes = {tuple(sorted(frais)), tuple(-v for v in sorted(frais))}
    assert set(admis) == signes
    return dict(affectations_non_vides=essais, autarcies_signees=admis)


def mesurer(n, r, disperse, renomme):
    clauses, locales, bord, portes, frais, plan, i = instance(n, r, disperse, renomme)
    repetees = paires_repetees(locales, bord)
    if disperse:
        assert not repetees
    else:
        assert len(repetees) == r and noms(repetees) == frais
    assert frais.isdisjoint(bord)
    cert_fourni = verifier_domaine(locales, frais)
    assert cert_fourni and set(cert_fourni.domaine) == frais
    controler_certificats(locales, bord, [cert_fourni], portes)
    attendu = {((tuple(sorted(bord[:-1])), 0),), (((bord[-1],), 1),)}
    oracle = {}
    for bits in product((False, True), repeat=n + 1):
        oracle[bits] = sat(locales, dict(zip(bord, bits)))
        assert oracle[bits] == (bits[-1] or sum(bits[:-1]) % 2 == 0)
        assert sat(portes, dict(zip(bord, bits))) == oracle[bits]
    assert sat(clauses, {})
    donnees = dict(n=n, r=r, famille="dispersé" if disperse else "uniforme",
                   presentation="R" if renomme else "I", clauses=len(clauses),
                   feuilles=len(locales), methode_arbre=plan.methode, bord=list(bord),
                   pas=list(range(1, 4 * n - 1)) if disperse else [1],
                   paires_privees_signees_repetees=len(repetees),
                   modeles_globaux_constants_verifies=2, mots_controles=len(oracle),
                   mots_admis=sum(oracle.values()),
                   appels_dpll=dict(bloc_brut=len(oracle), portes=len(oracle), racine=1))
    if n == 3 and r == 3:
        donnees["inventaire_prive"] = inventorier(locales, bord, frais)
    temoin = compiler(portes, bord, indice=i)
    assert temoin.statut == "affine" and not temoin.visibles and set(temoin.branches) == attendu
    donnees["domaine_fourni"] = dict(domaine=cert_fourni.domaine, vrais=cert_fourni.vrais,
                                     retraits=len(cert_fourni.clauses), **verdict(temoin, i))
    for lieu, formule, frontiere, indice in (("bloc", locales, bord, i),
                                            ("racine", clauses, (), plan.racine)):
        traitements = {}
        for nom, elargi in (("brut", None), ("paires", False), ("elargi", True)):
            if elargi is None:
                residu, certificats = formule, ()
            else:
                residu, certificats = reduire(formule, frontiere, elargi=elargi)
            trace = controler_certificats(formule, frontiere, certificats, residu)
            desc = compiler(residu, frontiere, indice=indice)
            mesure = dict(clauses=len(residu), certificats=trace, **verdict(desc, indice))
            if lieu == "bloc":
                if elargi and not disperse:
                    cert, = certificats
                    assert cert.methode == "composante" and set(cert.domaine) == frais
                    assert forme(residu) == forme(portes)
                    assert not desc.visibles and set(desc.branches) == attendu
                    for bits, resultat in oracle.items():
                        assert desc.accepte({v for v, bit in zip(bord, bits) if bit}) == resultat
                else:
                    assert not certificats and desc.statut == "refus"
            elif desc.statut != "refus":
                assert desc.accepte(set())
                mesure["mot_vide_accepte"] = True
            traitements[nom] = mesure
        donnees[lieu] = dict(noeud=indice, traitements=traitements)
    return donnees


def campagne():
    cas = ((3, 3, False), (3, 11, True), (3, 11, False),
           (4, 5, False), (4, 17, True), (5, 7, False), (5, 19, True))
    fichier = dimacs(construire(3, 11, True, False)[0])
    releves = [mesurer(n, r, disperse, renomme)
               for n, r, disperse in cas for renomme in (False, True)]
    return fichier, dict(dimacs="anneau-disperse.cnf",
                         sha256=sha256(fichier.encode("ascii")).hexdigest(), releves=releves)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true")
    args = parser.parse_args()
    fichier, mesures = campagne()
    contenu = json.dumps(mesures, ensure_ascii=False, indent=2) + "\n"
    if args.ecrire:
        (ICI / "anneau-disperse.cnf").write_text(fichier, encoding="ascii")
        (ICI / "anneaux.json").write_text(contenu, encoding="utf-8")
    else:
        print(contenu, end="")
