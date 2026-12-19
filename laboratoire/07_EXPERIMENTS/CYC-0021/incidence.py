"""Recherche d'autarcies par profils identiques du noyau d'incidence sur F₂."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0002"))
sys.path.insert(0, str(ICI.parent / "CYC-0019"))
sys.path.insert(0, str(ICI.parents[2] / "experiences"))
from essai_localisation_parite import lire_dimacs
from recollement import gauss
from reduction import normaliser_formule, verifier_domaine


@dataclass(frozen=True)
class Certificat:
    """Domaine et noms vrais, clauses brutes touchées et leurs positions en base un."""

    domaine: tuple[int, ...]
    vrais: tuple[int, ...]
    clauses: tuple[tuple[int, ...], ...]
    indices: tuple[int, ...]


def profils_structurels(clauses, noms_actifs=()):
    """Renvoyer rang, dimension, classes de profils non nuls et classes centrées.

    Les formes des coordonnées sont paramétrées sur les seuls noms actifs
    après normalisation. Les masques utilisent des colonnes denses, même
    lorsque les identifiants DIMACS sont très grands ou espacés.
    """
    formule = normaliser_formule(clauses)
    noms = sorted(set(noms_actifs) | {abs(lit) for clause in formule for lit in clause})
    colonnes = {nom: i for i, nom in enumerate(noms)}
    lignes = tuple(sum(1 << colonnes[abs(lit)] for lit in clause) for clause in formule)
    parametres = gauss(len(noms), tuple((ligne, 0) for ligne in lignes))
    assert parametres is not None
    classes = defaultdict(list)
    for nom, (_, forme) in zip(noms, parametres.variables):
        if forme:
            classes[forme].append(nom)
    domaines = tuple(sorted(tuple(groupe) for groupe in classes.values()))
    centres = []
    for domaine in domaines:
        indicatrice = sum(1 << colonnes[nom] for nom in domaine)
        if all((ligne & indicatrice).bit_count() % 2 == 0 for ligne in lignes):
            centres.append(domaine)
    dimension = len(parametres.libres)
    return len(noms) - dimension, dimension, domaines, tuple(centres)


def domaines_structurels(clauses, noms_actifs=()):
    """Renvoyer (rang, dimension, domaines centrés), avant tout test signé."""
    rang, dimension, _, centres = profils_structurels(clauses, noms_actifs)
    return rang, dimension, centres


def certifier(clauses, domaine):
    """Tester les restrictions brutes via CYC-0019 puis relire les occurrences.

    Une tautologie sur un nom extérieur peut encore imposer un littéral
    au domaine. Hors des classes structurelles, refuser les projections
    non tautologiques de largeur supérieure à deux ou un nom inactif
    dans la projection normalisée.
    """
    noms = set(domaine)
    indices, touchees, restrictions = [], [], []
    for indice, clause in enumerate(clauses, 1):
        clause = tuple(clause)
        restriction = tuple(lit for lit in clause if abs(lit) in noms)
        if restriction:
            distincts = set(restriction)
            if len(distincts) > 2 and not any(-lit in distincts for lit in distincts):
                return None
            indices.append(indice)
            touchees.append(clause)
            restrictions.append(restriction)
    temoin = verifier_domaine(restrictions, noms)
    if temoin is None:
        return None
    vrais = set(temoin.vrais)
    signes = {nom if nom in vrais else -nom for nom in noms}
    if not all(any(lit in signes for lit in clause) for clause in touchees):
        return None
    return Certificat(temoin.domaine, temoin.vrais, tuple(touchees), tuple(indices))


def chercher(clauses):
    """Renvoyer (rang, dimension, domaines centrés, certificats bruts validés).

    Seule entrée : les clauses du DIMACS entier, dans leur ordre original.
    Un domaine structurel peut échouer au test signé. Chaque certificat
    conserve les occurrences répétées et les tautologies touchées.
    """
    brutes = tuple(tuple(clause) for clause in clauses)
    rang, dimension, domaines = domaines_structurels(brutes)
    certificats = []
    for domaine in domaines:
        certificat = certifier(brutes, domaine)
        if certificat is not None:
            certificats.append(certificat)
    return rang, dimension, domaines, tuple(certificats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, required=True, help="chemin du DIMACS entier")
    args = parser.parse_args()
    rang, dimension, domaines, certificats = chercher(lire_dimacs(args.cnf))
    sortie = dict(rang=rang, dimension=dimension, domaines_centres=domaines,
                  certificats=[dict(domaine=c.domaine, vrais=c.vrais,
                                    indices_clauses_base_un=c.indices) for c in certificats])
    print(json.dumps(sortie, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
