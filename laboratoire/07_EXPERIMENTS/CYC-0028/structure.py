"""Contrôler sur les occurrences les fibres, le premier tour et la vue du tore."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, groupby
import json
from pathlib import Path

from campagne import familles, historique
from alphabet import campagne as verifier_alphabet
from sonde import Sonde, analyser, sous_clauses


ICI = Path(__file__).resolve().parent
H = set(range(11, 36))
P, Q = 72, 73


def controle_base(source):
    pieces = ICI.parent / "CYC-0025" / "alphabet.json"
    ancien = verifier_alphabet()
    assert ancien == json.loads(pieces.read_text(encoding="utf-8"))
    assert ancien["unites_impliquees"] == [4, 7]
    assert ancien["unites_par_contre_modele"] == 90
    assert ancien["cycles_par_couche"] == [5, 5]
    assert ancien["longueur_cycle"] == 5 and ancien["composante_reunie"] == 25
    fibre = set(ancien["noms_vrais_fibre_libre"])
    assert fibre == {1, 2, 3, 4, 6, 7, 8, 9, *range(36, 68)}
    assert all(any(abs(v) not in H and (abs(v) in fibre) == (v > 0) for v in c)
               for c in source)
    ancres = Counter()
    indices = []
    for i, c in enumerate(source, 1):
        interieurs = [v for v in c if abs(v) in H]
        if interieurs:
            assert len(interieurs) == 2 and len(set(map(abs, interieurs))) == 2
            assert min(interieurs) < 0 < max(interieurs)
            (ancre,) = [v for v in c if abs(v) not in H]
            ancres[ancre] += 1
            indices.append(i)
    assert indices == list(range(47, 297)) and ancres[1] == ancres[2] == 25
    return dict(sha256_dimacs=sha256(historique.SOURCE.read_bytes()).hexdigest(),
                alphabet_rejoue=ancien, occurrences_par_ancre=dict(sorted(ancres.items())),
                indices_touches_inclusifs=[47, 296], constantes_H_valides=[False, True])


def premier_tour(clauses, p, q):
    """Réécrire les clauses littéralement, puis appeler l'oracle SAT historique."""
    f = {frozenset(c) for c in clauses if all(-v not in c for v in c)}
    assert any({p, q} <= c for c in f) and frozenset((p, q)) not in f
    f.update((frozenset((-p,)), frozenset((-q,))))
    mode = "propagation unitaire"
    while frozenset() not in f:
        unites = {next(iter(c)) for c in f if len(c) == 1}
        if any(-v in unites for v in unites):
            break
        if not unites:
            residu = [tuple(sorted(c)) for c in f if len(c) == 2]
            assert not historique.sat(residu, {})
            mode = "résidu binaire incompatible"
            break
        faux = {-v for v in unites}
        f = {c - faux for c in f if c.isdisjoint(unites)}
    assert Sonde(clauses).conflit((-p, -q))
    return mode


def minimales(c, resultat):
    """Recalculer les minimales par inclusion puis vérifier la routine de la vue."""
    prises = {frozenset(c)}
    prises.update(frozenset((v,)) for v in c if v in resultat.unites)
    prises.update(frozenset(p) for p in combinations(sorted(c), 2) if p in resultat.paires)
    lignes = {d for d in prises if not any(e < d for e in prises)}
    assert lignes == set(map(frozenset, sous_clauses(tuple(sorted(c)), resultat.unites,
                                                     resultat.paires)))
    return lignes


def intervalles(indices):
    resultat = []
    for _, groupe in groupby(enumerate(indices), key=lambda paire: paire[1] - paire[0]):
        valeurs = [v for _, v in groupe]
        resultat.append([valeurs[0], valeurs[-1]])
    return resultat


def verifier_jonction(originales, h, graine=None):
    clauses, image, ordre = historique.presenter(originales, graine)
    if graine is not None:
        def espacer(lit):
            nom = 10**12 + 101 * abs(lit)
            return nom if lit > 0 else -nom

        clauses = tuple(tuple(map(espacer, c)) for c in clauses)
        image = {v: espacer(w) for v, w in image.items()}

    # Aucune coordonnée historique n'entre dans la découverte.
    resultat = analyser(clauses)
    domaine = {abs(image[v]) for v in H}
    p, q = image[P], image[Q]
    mode = premier_tour(clauses, p, q)
    assert tuple(sorted((p, q))) in resultat.paires
    assert {image[4], image[7]} <= resultat.unites
    assert tuple(sorted(domaine)) in resultat.candidats
    cert, = (c for c in resultat.certificats if set(c.domaine) == domaine)
    indices = historique.certificat_brut(clauses, cert)
    assert sorted(ordre[i - 1] + 1 for i in indices) == [*range(47, 297), 301]
    assert image[h] in {v if v in cert.vrais else -v for v in domaine}
    compte = Counter()
    for i in indices:
        c = clauses[i - 1]
        if ordre[i - 1] + 1 == 301:
            attendu = frozenset((p, q))
            cle = "paire_des_gardes"
        else:
            ancre, = (v for v in c if abs(v) not in domaine)
            if ancre in (image[4], image[7]):
                attendu = frozenset((ancre,))
                cle = "unite_exterieure"
            else:
                attendu = frozenset(c)
                cle = "ternaire_entiere"
        assert minimales(c, resultat) == {attendu}
        compte[cle] += 1
    return dict(h=h, graine=graine, noms_espaces=graine is not None, premier_tour=mode,
                tours=resultat.tours, lignes_par_occurrence_touchee=dict(sorted(compte.items())),
                domaine_certifie=cert.domaine, vrais_certificat=cert.vrais,
                indices_bruts_base_un_intervalles_inclusifs=intervalles(indices))


def experience():
    source = tuple(historique.lire_dimacs(historique.SOURCE))
    fichier = ICI.parent / "CYC-0025" / "tore-1597.cnf"
    archive = tuple(historique.lire_dimacs(fichier))
    assert archive == source[:296] + historique.GARDE + ((P, Q, 11),) + source[296:]
    base = controle_base(source)
    raccords = []
    for h in sorted(H):
        ajustee = archive[:300] + ((P, Q, h),) + archive[301:]
        raccords.append(verifier_jonction(ajustee, h))
        if h in (11, 35):
            raccords.append(verifier_jonction(ajustee, h, graine=28000 + h))
    premiers = {}
    for nom, a, b, h in familles():
        gardes = tuple((P, *c) for c in a) + tuple((Q, *c) for c in b)
        clauses = source[:296] + gardes + ((P, Q, h),) + source[296:]
        assert historique.sat(a, {}) and historique.sat(b, {}) and not historique.sat(a + b, {})
        premiers[nom] = dict(h=h, taille_W=len(historique.variables(a + b)),
                             premier_tour=premier_tour(clauses, P, Q))
    return dict(base=base, sha256_1597=sha256(fichier.read_bytes()).hexdigest(),
                raccords_1597=raccords, premier_tour_familles=premiers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true")
    ecrire = parser.parse_args().ecrire
    contenu = (json.dumps(experience(), indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    fichier = ICI / "structure.json"
    if ecrire:
        fichier.write_bytes(contenu)
    else:
        assert fichier.read_bytes() == contenu
    print(sha256(contenu).hexdigest(), fichier.name)
