"""Repérer un domaine par les seules occurrences binaires du DIMACS entier."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from random import Random
import sys
from tempfile import TemporaryDirectory

from liens_litteral import retirer_par_ancre
from reduction import verifier_domaine

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "experiences"))
from essai_localisation_parite import lire_dimacs


def relever(clauses):
    """Lire les largeurs brutes en un parcours, y compris les clauses du décor."""
    actifs, en_binaire = set(), set()
    nb_binaires = 0
    for clause in clauses:
        noms = {abs(lit) for lit in clause}
        actifs.update(noms)
        if len(clause) == 2:
            en_binaire.update(noms)
            nb_binaires += 1
    return actifs - en_binaire, len(actifs), len(en_binaire), nb_binaires


def diagnostiquer(clauses):
    domaine, nb_noms, en_binaire, nb_binaires = relever(clauses)
    cert = verifier_domaine(clauses, domaine) if domaine else None
    resultat = dict(clauses=len(clauses), noms=nb_noms, binaires=nb_binaires,
                    noms_en_binaire=en_binaire, groupes=int(bool(domaine)),
                    domaine=sorted(domaine), certificat=None)
    if cert is None:
        return resultat, set()

    # Contrôler le témoin sur chaque occurrence d'origine, avant tout retrait.
    vrais = set(cert.vrais)
    signes = {v if v in vrais else -v for v in domaine}
    indices = set()
    for i, clause in enumerate(clauses):
        if any(abs(lit) in domaine for lit in clause):
            if signes.isdisjoint(clause):
                return resultat, set()
            indices.add(i)
    resultat["certificat"] = dict(vrais=sorted(vrais), retirees=len(indices),
                                  restantes=len(clauses) - len(indices))
    return resultat, indices


def anonymiser(clauses, graine, fichier):
    rng = Random(graine)
    noms = sorted({abs(lit) for clause in clauses for lit in clause})
    permutation = noms.copy()
    rng.shuffle(permutation)
    inverses = set(rng.sample(noms, len(noms) // 2))
    image = {v: -w if v in inverses else w for v, w in zip(noms, permutation)}
    ordre = list(range(len(clauses)))
    rng.shuffle(ordre)
    with fichier.open("w", encoding="ascii") as sortie:
        print("p cnf", max(noms), len(ordre), file=sortie)
        for origine in ordre:
            c = [image[abs(lit)] if lit > 0 else -image[abs(lit)] for lit in clauses[origine]]
            rng.shuffle(c)
            print(*c, 0, file=sortie)
    return image, ordre


def essai(fichier, image, ordre, taille_bloc, auxiliaires, retraits, groupes_ancres, ancre_reussit):
    clauses = lire_dimacs(fichier)
    mesure, indices = diagnostiquer(clauses)
    # Le corrigé n'intervient qu'après la découverte et la vérification sur fichier entier.
    attendu = {abs(image[h]) for h in auxiliaires}
    assert set(mesure["domaine"]) == attendu and mesure["groupes"] == 1
    assert mesure["certificat"] is not None and len(indices) == retraits
    assert mesure["certificat"]["restantes"] == len(clauses) - retraits
    assert {ordre[i] for i in indices} == set(range(19, taille_bloc))

    # Ce second détecteur est rejoué au bloc historique, puis sur la même entrée entière.
    locales = [c for j, c in zip(ordre, clauses) if j < taille_bloc]
    dehors = [c for j, c in zip(ordre, clauses) if j >= taille_bloc]
    bord = {abs(lit) for c in locales for lit in c} & {abs(lit) for c in dehors for lit in c}
    assert len(bord) == 4
    mesure["ancre"] = {}
    for lieu, formule, frontiere, nombre in (
        ("bloc", locales, bord, groupes_ancres[0]),
        ("entier", clauses, set(), groupes_ancres[1]),
    ):
        _, cert, _, compte = retirer_par_ancre(formule, frontiere)
        assert compte == nombre
        if ancre_reussit:
            assert cert and set(cert.domaine) == attendu and len(cert.clauses) == retraits
        else:
            assert cert is None
        mesure["ancre"][lieu] = dict(clauses=len(formule), groupes=compte,
                                     retirees=len(cert.clauses) if cert else 0)
    mesure["sha256_dimacs"] = sha256(fichier.read_bytes()).hexdigest()
    return mesure


def campagne():
    releves = []
    with TemporaryDirectory() as dossier:
        for nom, taille_bloc, taille_domaine, nb_retraits, ancres, ancre_reussit in (
            ("tore-5x5.cnf", 269, 25, 250, (188, 296), False),
            ("anneau-disperse.cnf", 129, 11, 110, (75, 127), True),
        ):
            source = ICI / nom
            originales = lire_dimacs(source)
            noms = {abs(lit) for c in originales for lit in c}
            auxiliaires = set(range(11, 11 + taille_domaine))
            for graine in (None, 19, 899):
                if graine is None:
                    fichier, image, ordre = source, {v: v for v in noms}, list(range(len(originales)))
                else:
                    fichier = Path(dossier) / nom
                    image, ordre = anonymiser(originales, graine, fichier)
                    assert {image[v] < 0 for v in auxiliaires} == {False, True}
                    assert {abs(image[v]) for v in auxiliaires} != auxiliaires
                mesure = essai(fichier, image, ordre, taille_bloc, auxiliaires,
                               nb_retraits, ancres, ancre_reussit)
                releves.append(dict(source=nom, graine=graine, **mesure))
    return releves


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, help="examiner un DIMACS entier sans corrigé")
    args = parser.parse_args()
    sortie = campagne() if args.cnf is None else diagnostiquer(lire_dimacs(args.cnf))[0]
    print(json.dumps(sortie, ensure_ascii=False, indent=2))
