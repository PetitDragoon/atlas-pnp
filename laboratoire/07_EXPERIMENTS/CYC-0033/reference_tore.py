"""Rejouer les tores archivés avec le comptage gelé et auditer les retraits sur indices bruts."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from comptage import certificats_structurels, certifier, compter, lire_dimacs, retirer
from croissance import CAS as CAS_CROISSANCE, anonymiser, construire, dimacs, noms
from directions import CAS as CAS_DIRECTIONS, construire_directions
from oracle_cadical import modele_sat

ICI = Path(__file__).resolve().parent
ARCHIVES = ICI.parent / "CYC-0030"
FICHIER = ARCHIVES / "tore-11x11-pas-paralleles.cnf"
SORTIE = ICI / "reference_tore.json"


def presenter(source, graine):
    """Appliquer exactement le renommage et le mélange d'occurrences de CYC-0030."""
    with TemporaryDirectory() as travail:
        chemin = Path(travail) / "entier.cnf"
        if graine is None:
            chemin.write_bytes(dimacs(source).encode("ascii"))
            image = {v: v for v in noms(source)}
            ordre = list(range(len(source)))
        else:
            image, ordre = anonymiser(source, graine, chemin)
        contenu = chemin.read_bytes()
        return tuple(lire_dimacs(chemin)), image, ordre, sha256(contenu).hexdigest()


def intervalles(valeurs):
    """Intervalles fermés et disjoints, en numérotation DIMACS à partir de un."""
    plages = []
    for v in sorted(valeurs):
        if plages and plages[-1][-1] + 1 == v:
            plages[-1][-1] = v
        else:
            plages.append([v, v])
    return plages


def decodage(domaine, inverse):
    return sorted(inverse[v] for v in domaine)


def controler_certificat(brutes, source, cert, inverse, ordre):
    domaine = set(cert.domaine)
    signes = {v if v in cert.vrais else -v for v in domaine}
    indices = tuple(i for i, c in enumerate(brutes, 1) if not domaine.isdisjoint(map(abs, c)))
    assert indices == cert.indices and tuple(brutes[i - 1] for i in indices) == cert.clauses
    assert all(not signes.isdisjoint(c) for c in cert.clauses)
    anciens = set(decodage(domaine, inverse))
    origines = sorted(ordre[i - 1] + 1 for i in indices)
    assert origines == [i for i, c in enumerate(source, 1) if not anciens.isdisjoint(map(abs, c))]
    return dict(domaine_origine=intervalles(anciens), vrais_dimacs=sorted(cert.vrais),
                occurrences=len(indices), indices_origine=intervalles(origines),
                sha256_indices_dimacs=sha256(json.dumps(indices).encode("ascii")).hexdigest())


def relation(brutes, ports, largeur):
    mots = []
    for bits in product((0, 1), repeat=len(ports)):
        hyp = tuple(lit if bit else -lit for bit, lit in zip(bits, ports))
        if modele_sat(brutes, hyp, largeur) is not None:
            mots.append("".join(map(str, bits)))
    return mots


def politiques(brutes, certificats, ports, inverse, ordre, mots_initiaux=None):
    resultat = {}
    for nom, bord in (("libre", ()), ("protege", ports)):
        residu, admis = retirer(brutes, certificats, bord)
        indices = {i for c in admis for i in c.indices}
        assert residu == tuple(c for i, c in enumerate(brutes, 1) if i not in indices)
        groupes = sorted(intervalles(decodage(c.domaine, inverse)) for c in admis)
        bilan = dict(domaines_origine=groupes, retraits=len(indices), reste=len(residu))
        if mots_initiaux is not None:
            mots = relation(residu, ports, max(inverse)) if indices else mots_initiaux
            bilan.update(indices_origine=intervalles(ordre[i - 1] + 1 for i in indices),
                         mots_oui=mots)
            if bord:
                assert mots == mots_initiaux
        resultat[nom] = bilan
    return resultat


def analyser_fixe(cas):
    ajout, graine = cas
    original = tuple(lire_dimacs(FICHIER))
    source = (*original, (4, 11)) if ajout else original
    brutes, image, ordre, empreinte = presenter(source, graine)
    if graine is None and not ajout:
        assert empreinte == sha256(FICHIER.read_bytes()).hexdigest()
    compte = compter(brutes)
    propositions, structure = certificats_structurels(brutes)
    # Les références canoniques ci-dessous servent uniquement à contrôler les résultats découverts.
    inverse = {abs(w): v for v, w in image.items()}
    h = tuple(sorted(abs(image[v]) for v in range(11, 132)))
    ports = tuple(image[v] for v in range(1, 5))
    indice_ajout = ordre.index(len(original)) + 1 if ajout else None
    occ = Counter(l for c in brutes for l in c)
    groupes = defaultdict(list)
    for ancien, lit in image.items():
        pos, neg = occ[lit], occ[-lit]
        score = compte.scores[abs(lit)]
        assert min(pos, neg) == score
        groupes[pos, neg, score].append(ancien)
    par_signes = [dict(positives_origine=p, negatives_origine=q, score=s,
                       noms_origine=intervalles(vs)) for (p, q, s), vs in sorted(groupes.items())]
    fourni = certifier(brutes, h)
    assert fourni is not None
    if ajout:
        assert indice_ajout in fourni.indices
        assert set(brutes[indice_ajout - 1]) == {image[4], image[11]}
    else:
        assert len(brutes) == 9884
    trace_h = controler_certificat(brutes, source, fourni, inverse, ordre)
    assert trace_h["occurrences"] == 1211 + ajout
    assert trace_h["indices_origine"] == [[20, 1229], [1238, 1238]] + ([[9885, 9885]] if ajout else [])
    largeur = max(inverse)
    mots = relation(brutes, ports, largeur)
    assert mots == ["0111", "1011", "1101", "1111"]
    # Le contrôle de l'implication porte dans les deux cas sur le fichier AVANT ajout.
    base = brutes if not ajout else brutes[:indice_ajout - 1] + brutes[indice_ajout:]
    assert modele_sat(base, (), largeur) is not None
    hyp_x4 = (-image[4],)
    hyp_paire = (-image[4], -image[11])
    assert modele_sat(base, hyp_x4, largeur) is None
    assert modele_sat(base, hyp_paire, largeur) is None
    voies = {}
    for nom, domaines, certs in (("comptage", compte.composantes, compte.certificats),
                                 ("structure", propositions, structure)):
        traces = [controler_certificat(brutes, source, c, inverse, ordre) for c in certs]
        for c in certs:
            signes_attendus = {image[v] for v in decodage(c.domaine, inverse)}
            assert {v for v in signes_attendus if v > 0} == set(c.vrais)
        groupes_props = sorted(intervalles(decodage(d, inverse)) for d in domaines)
        h_decouvert = any(c.domaine == h for c in certs)
        assert h_decouvert == (nom == "comptage" or not ajout)
        if h_decouvert:
            assert fourni in certs
        politiques_bord = politiques(brutes, certs, ports, inverse, ordre, mots)
        if nom == "comptage":
            assert politiques_bord["libre"]["retraits"] == 9863 + ajout
            assert politiques_bord["protege"]["retraits"] == 1219 + ajout
            assert politiques_bord["libre"]["mots_oui"] == [
                debut + fin for debut in ("011", "101", "110", "111") for fin in ("0", "1")
            ]
        voies[nom] = dict(propositions_origine=groupes_props,
                          certificats=sorted(traces, key=lambda t: t["domaine_origine"]),
                          H_decouvert=h_decouvert, politiques=politiques_bord)
    return dict(ajout=ajout, graine=graine, clauses=len(brutes), sha256_dimacs=empreinte,
                image_signee_depuis_origine=[image[v] for v in sorted(image)], ports_dimacs=ports,
                indice_dimacs_ajout=indice_ajout, scores_et_occurrences_par_nom=par_signes,
                noms_de_la_paire=[dict(origine=v, image=image[v], positives=occ[abs(image[v])],
                                       negatives=occ[-abs(image[v])]) for v in (4, 11)],
                paire_ajoutee_dimacs=brutes[indice_ajout - 1] if ajout else None,
                cadical_sur_original=dict(sans_hypothese="SAT", hypothese_x4=hyp_x4,
                                          x4_faux="UNSAT", hypotheses_paire=hyp_paire,
                                          paire_fausse="UNSAT"),
                mots_oui=mots, H_fourni=trace_h, voies=voies)


def historique():
    directions = json.loads((ARCHIVES / "directions.json").read_text())
    empreintes = {(d["n"], d["p"], d["alphabet_garde"], d["masque"], d["graine"]):
                  d["sha256_dimacs"] for d in directions}
    sorties = []
    for serie, cas, generateur, graine_archive in (
        ("croissance", CAS_CROISSANCE, construire, 3007),
        ("directions", CAS_DIRECTIONS, construire_directions, 3019),
    ):
        for n, p, w in cas:
            for masque in (False, True):
                source, cible, _, _ = generateur(n, p, w, masque)
                for graine in (None, graine_archive):
                    brutes, image, ordre, empreinte = presenter(source, graine)
                    compte = compter(brutes)
                    if serie == "croissance":
                        ident = f"{n}-{p}-{w}-{'masque' if masque else 'brut'}-{graine or 0}"
                        archive = json.loads((ARCHIVES / f"mesure-{ident}.json").read_text())
                        assert empreinte == archive["sha256_dimacs"]
                    else:
                        assert empreinte == empreintes[n, p, w, masque, graine]
                    inverse = {abs(lit): ancien for ancien, lit in image.items()}
                    h = tuple(sorted(abs(image[v]) for v in cible))
                    fourni = certifier(brutes, h)
                    assert fourni
                    for cert in compte.certificats:
                        controler_certificat(brutes, source, cert, inverse, ordre)
                    trace_h = controler_certificat(brutes, source, fourni, inverse, ordre)
                    decouvert = fourni in compte.certificats
                    ports = tuple(image[v] for v in range(1, n + 2))
                    bilan = politiques(brutes, compte.certificats, ports, inverse, ordre)
                    sorties.append(dict(serie=serie, n=n, p=p, w=w, masque=masque, graine=graine,
                                        clauses=len(brutes), sha256_dimacs=empreinte,
                                        propositions=len(compte.composantes),
                                        certificats=len(compte.certificats),
                                        H_decouvert=decouvert, H_fourni=trace_h["occurrences"],
                                        politiques=bilan))
    return sorties


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="archiver les données du passage")
    parser.add_argument("--processus", type=int, default=2)
    args = parser.parse_args()
    cas = [(ajout, graine) for ajout in (False, True) for graine in (None, 3019)]
    with ProcessPoolExecutor(max_workers=args.processus) as pool:
        futurs = [pool.submit(analyser_fixe, c) for c in cas]
        serie = historique()
        fixes = [f.result() for f in futurs]
    for canonique, signe in zip(fixes[::2], fixes[1::2]):
        assert canonique["scores_et_occurrences_par_nom"] == signe["scores_et_occurrences_par_nom"]
        for voie in canonique["voies"]:
            a, b = canonique["voies"][voie], signe["voies"][voie]
            assert a["propositions_origine"] == b["propositions_origine"]
            assert a["politiques"] == b["politiques"]
            assert [c["indices_origine"] for c in a["certificats"]] == [
                c["indices_origine"] for c in b["certificats"]
            ]
    for canonique, signe in zip(serie[::2], serie[1::2]):
        assert canonique["politiques"] == signe["politiques"]
        assert canonique["H_decouvert"] == signe["H_decouvert"]
    donnees = dict(temoin_fixe=fixes, reprise_CYC_0030=serie)
    contenu = json.dumps(donnees, ensure_ascii=False, indent=2) + "\n"
    if args.ecrire:
        SORTIE.write_text(contenu, encoding="utf-8")
    else:
        assert SORTIE.read_text(encoding="utf-8") == contenu
    print("Tore fixe :", len(fixes), "rejeux. Archives CYC-0030 :", len(serie), "rejeux.")


if __name__ == "__main__":
    main()
