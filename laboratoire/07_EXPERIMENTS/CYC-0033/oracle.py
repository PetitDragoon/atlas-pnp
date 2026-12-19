"""Contrôles indépendants du cycle 0033 par énumération et cooccurrence brute."""

import argparse
import json
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from random import Random

# Charger d'abord les modules propres au cycle, avant les imports des anciens cycles.
import cycle_xor
import decision
import comparaison


ICI = Path(__file__).resolve().parent


def nom_vrai(masque, nom):
    return bool(masque & (1 << (nom - 1)))


def bit_litteral(masque, lit):
    return int(nom_vrai(masque, abs(lit)) == (lit > 0))


def enumerer(formule, bord):
    """Évaluer chaque affectation totale sur toutes les clauses, sans prétraitement."""
    noms = {abs(lit) for clause in formule for lit in clause}
    assert noms == set(range(1, max(noms) + 1))
    gabarits = [(sum(1 << (v - 1) for v in set(c) if v > 0),
                 sum(1 << (-v - 1) for v in set(c) if v < 0)) for c in formule]
    modeles = defaultdict(set)
    for masque in range(1 << len(noms)):
        if all((masque & pos) or (~masque & neg) for pos, neg in gabarits):
            mot = tuple(bit_litteral(masque, lit) for lit in bord)
            modeles[mot].add(masque)
    return modeles


def transporter(masque, image):
    return sum(1 << (abs(lit) - 1) for nom, lit in image.items()
               if nom_vrai(masque, nom) == (lit > 0))


def oracle_composantes(formule):
    """Relier deux noms d'un score si leurs ensembles d'indices ont un élément commun."""
    incidences = defaultdict(set)
    litteraux = []
    for i, clause in enumerate(formule):
        for lit in clause:
            incidences[abs(lit)].add(i)
            litteraux.append(lit)
    scores = {v: min(litteraux.count(v), litteraux.count(-v)) for v in incidences}
    groupes = [{v} for v in incidences]
    for u, v in combinations(incidences, 2):
        if scores[u] == scores[v] and incidences[u] & incidences[v]:
            premier = next(g for g in groupes if u in g)
            second = next(g for g in groupes if v in g)
            if premier is not second:
                premier.update(second)
                groupes.remove(second)
    return scores, sorted(tuple(sorted(g)) for g in groupes)


def verifier_certificat(formule, cert):
    domaine = set(cert.domaine)
    assert set(cert.vrais) <= domaine
    indices = tuple(i for i, c in enumerate(formule, 1)
                    if any(abs(lit) in domaine for lit in c))
    assert cert.indices == indices
    assert cert.clauses == tuple(formule[i - 1] for i in indices)
    signes = set(cert.vrais) | {-v for v in domaine - set(cert.vrais)}
    assert all(signes.intersection(c) for c in cert.clauses)


def verifier_comptage(formule):
    releve = comparaison.compter(formule)
    scores, groupes = oracle_composantes(formule)
    assert releve.scores == scores and sorted(releve.composantes) == groupes
    for cert in releve.certificats:
        assert cert.domaine in groupes
        verifier_certificat(formule, cert)
    return releve


def eprouver_comptage():
    melange = ((1, 2, 3), (1, 2, 3), (-1,), (-2,), (-3, -3), (-3,), (4,),
               (-5,), (6, 6), (-6, -6), (-6,), (4, 7), (4, 1, 3))
    releve = verifier_comptage(melange)
    assert releve.scores == {1: 1, 2: 1, 3: 3, 4: 0, 5: 0, 6: 2, 7: 0}
    assert set(releve.composantes) == {(1, 2), (3,), (4, 7), (5,), (6,)}

    # (1,2,3) est couverte par deux domaines disjoints, dont un touche le bord signé.
    partage = ((-2, 3), (2, -3), (1, 2, 3), (1, 2, 3), (4,))
    certs = verifier_comptage(partage).certificats
    assert {c.domaine for c in certs} == {(1,), (2, 3), (4,)}
    reste_libre, _ = comparaison.retirer(partage, certs, ())
    reste_bord, admis = comparaison.retirer(partage, certs, (-1, 4))
    assert not reste_libre and reste_bord == ((4,),)
    assert tuple(c.domaine for c in admis) == ((2, 3),)
    rng = Random(33173)
    total = 120
    for _ in range(total):
        def litteral():
            return rng.choice((-1, 1)) * rng.randint(1, 7)
        formule = tuple(tuple(litteral() for _ in range(rng.randint(1, 3)))
                        for _ in range(rng.randint(1, 14)))
        verifier_comptage(formule)
    return dict(scores_melange=releve.scores, composantes_melange=releve.composantes,
                domaines_du_partage=[c.domaine for c in certs], reste_avec_bord=reste_bord,
                formules_aleatoires=total, graine=33173)


def mesurer_reste(formule, bord, mot):
    affectation = {abs(p): bool(b) == (p > 0) for p, b in zip(bord, mot)}
    residu = []
    for c in formule:
        if not any(affectation[abs(v)] == (v > 0) for v in c if abs(v) in affectation):
            reste = tuple(v for v in c if abs(v) not in affectation)
            assert len(reste) == 2
            residu.append(reste)
    arcs = [arc for a, b in residu for arc in ((-a, b), (-b, a))]
    sommets = {v for arc in arcs for v in arc}
    return len(residu), len(sommets), len(arcs)


def eprouver_arcs_repetes():
    """Une occurrence binaire dupliquée ajoute deux visites dans chaque parcours."""
    noyau = ((1, 2), (-1, 2), (1, -2))
    mesures = []
    for oui_attendu, clauses in ((True, noyau), (False, (*noyau, (-1, -2)))):
        temoin = decision.decider(clauses, (), ())
        avec_copie = decision.decider((*clauses, clauses[0]), (), ())
        assert temoin.oui == avec_copie.oui == oui_attendu
        assert temoin.sommets == avec_copie.sommets == 4
        visites = 2 * (len(clauses) + 1)
        assert temoin.visites_aller == temoin.visites_retour == visites - 2
        assert avec_copie.visites_aller == avec_copie.visites_retour == visites
        mesures.append(dict(oui=oui_attendu, visites_par_parcours_sans_copie=visites - 2,
                            visites_par_parcours_avec_copie=visites))
    return mesures


def eprouver_famille(n, k):
    formule, bords, _ = cycle_xor.construire(n, k)
    canoniques = enumerer(formule, bords)
    mots = list(product((0, 1), repeat=n))
    effectifs = [len(canoniques[mot]) for mot in mots]
    assert all(nb == (0 if sum(mot) % 2 else (2 ** (k + 1) if mot[0] else 4))
               for mot, nb in zip(mots, effectifs))
    controles = []
    for graine in (None, 3307):
        clauses, image, ordre = cycle_xor.presenter(formule, graine)
        ports = tuple(image[v] for v in bords)
        if graine is not None:
            assert any(p < 0 for p in ports)
            assert ordre != list(range(len(clauses)))
        for i, c in enumerate(clauses):
            assert Counter(c) == Counter(image[abs(v)] * (1 if v > 0 else -1)
                                         for v in formule[ordre[i]])
        bruts = canoniques if graine is None else enumerer(clauses, ports)
        for mot in mots:
            assert {transporter(m, image) for m in canoniques[mot]} == bruts[mot]
        verifier_comptage(clauses)
        releves = {}
        for voie in comparaison.VOIES:
            residu, certs = comparaison.preparer(clauses, ports, voie)
            if voie == "structure":
                cert, = certs
                verifier_certificat(clauses, cert)
                assert not set(cert.domaine).intersection(map(abs, ports))
                assert sorted(ordre[i - 1] for i in cert.indices) == list(range(4*n, 4*n+3*k))
            else:
                assert not certs
            retires = {i for cert in certs for i in cert.indices}
            assert residu == tuple(c for i, c in enumerate(clauses, 1) if i not in retires)
            oui = non = 0
            profils = {}
            for mot in mots:
                resultat = decision.decider(residu, ports, mot)
                attendu = bruts[mot]
                assert resultat.oui == bool(attendu)
                if attendu:
                    oui += 1
                    vrais = comparaison.relever_modele(clauses, ports, mot, resultat, certs)
                    modele = sum(1 << (v - 1) for v in vrais)
                    assert modele in attendu
                else:
                    non += 1
                nb_clauses, sommets, arcs = mesurer_reste(residu, ports, mot)
                assert resultat.occurrences_lues == len(residu)
                assert resultat.clauses_residuelles == nb_clauses and resultat.sommets == sommets
                assert resultat.arcs_construits == resultat.visites_aller == resultat.visites_retour == arcs
                profils[str(mot[0])] = dict(clauses=nb_clauses, sommets=sommets,
                                             visites_aller=arcs, visites_retour=arcs)
            releves[voie] = dict(oui=oui, non=non, retraits=len(retires), travail_par_x1=profils)
        controles.append(dict(graine=graine, bord=ports, voies=releves))
    return dict(n=n, k=k, affectations_par_presentation=2 ** (2*n+2*k),
                modeles_verifies_par_transport=sum(effectifs), modeles_par_mot=effectifs,
                mots_dans_ordre_binaire=len(mots), presentations=controles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="archiver les résultats calculés")
    args = parser.parse_args()
    archive = ICI / "oracle.json"
    rapport = dict(comptage=eprouver_comptage(), arcs_repetes=eprouver_arcs_repetes(),
                   familles=[eprouver_famille(n, k) for n, k in ((3, 3), (4, 3), (3, 5))])
    contenu = json.dumps(rapport, ensure_ascii=False, indent=2) + "\n"
    if args.ecrire:
        archive.write_text(contenu, encoding="utf-8")
    else:
        assert contenu == archive.read_text(encoding="utf-8")
    print("Trois tailles, six présentations et 120 contrôles aléatoires vérifiés.")


if __name__ == "__main__":
    main()
