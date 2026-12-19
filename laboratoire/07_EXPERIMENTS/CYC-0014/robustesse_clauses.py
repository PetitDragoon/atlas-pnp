"""Comparer le DIMACS historique et deux extensions par une clause impliquée."""

from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from chaine import compiler_noeud, feuilles, geometrie, lire_dimacs, localiser, selectionner


ICI = Path(__file__).resolve().parent
SOURCE = ICI.parent / "CYC-0012" / "contre-exemple-3-donnees.cnf"
LOCALISEUR = ICI.parents[2] / "experiences" / "localiser_parite_multibranche.py"
PORTS = (1, 2, 3, 4)
NOMS_BLOC = set(range(1, 11))


def satisfait(clauses, vrais):
    return all(any((lit > 0) == (abs(lit) in vrais) for lit in c) for c in clauses)


def modeles_du_bloc(clauses):
    """Énumérer toutes les affectations, indépendamment des deux détecteurs."""
    noms = sorted(NOMS_BLOC)
    modeles = set()
    for bits in product((0, 1), repeat=len(noms)):
        vrais = frozenset(v for v, bit in zip(noms, bits) if bit)
        if satisfait(clauses, vrais):
            modeles.add(vrais)
    return modeles


def verifier_localiseur(fichier, indices, support):
    sortie = subprocess.check_output(
        [sys.executable, "-B", str(LOCALISEUR), "--cnf", str(fichier)], text=True
    )
    bloc, = json.loads(sortie)
    assert bloc["clauses"] == sorted(i + 1 for i in indices)
    assert bloc["ports"] == bloc["bord"] == list(PORTS)
    assert (bloc["garde"], bloc["active"], bloc["parite"]) == (4, 0, 0)
    assert bloc["liaisons"] == [] and set(map(tuple, bloc["support"])) == support
    assert bloc["conditions_exterieures"] == {
        "".join(map(str, mot)): ([[]] if mot in support else [])
        for mot in product((0, 1), repeat=4)
    }
    return {k: bloc[k] for k in ("clauses", "ports", "garde", "active", "parite", "liaisons")}


def verifier_fichier(fichier, indices, modeles_reference, ajout):
    clauses = lire_dimacs(fichier)
    locales = [clauses[i] for i in sorted(indices)]
    assert {abs(lit) for c in locales for lit in c} == NOMS_BLOC
    # Garder tous les noms, y compris privés, contrôle l'implication elle-même.
    modeles = modeles_du_bloc(locales)
    assert modeles == modeles_reference
    support = {tuple(int(v in modele) for v in PORTS) for modele in modeles}
    assert len(modeles) == len(support) == 12
    assert support == {mot for mot in product((0, 1), repeat=4)
                       if mot[3] or sum(mot[:3]) % 2 == 0}
    exterieurs = {abs(lit) for c in clauses for lit in c} - NOMS_BLOC
    assert any(satisfait(clauses, modele | exterieurs) for modele in modeles)

    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    indice = localiser(plan, indices)
    assert feuilles(plan, indice) == indices
    assert set(geo.variables(geo.bords[indice])) == set(PORTS)
    verdicts = {}
    for lieu, noeud in (("bloc", indice), ("racine", plan.racine)):
        desc = compiler_noeud(clauses, plan, geo, noeud)
        attendu = "refus" if ajout == (7, -10) else "affine"
        assert desc.statut == attendu
        verdict = dict(noeud=noeud, statut=desc.statut, tables=desc.stats["tables"],
                       groupes_retenus=desc.stats["retenus"])
        if desc.statut == "refus":
            certificat = desc.motif["resolution"]
            assert certificat["noeud"] == noeud
            assert len(certificat["resolvante"]) > 3
            verdict["pivot"] = certificat["pivot"]
            verdict["resolvante"] = certificat["resolvante"]
        elif lieu == "bloc":
            for mot in product((0, 1), repeat=4):
                vrais = {v for v, bit in zip(PORTS, mot) if bit}
                assert desc.accepte(vrais) == (mot in support)
            verdict["branches"] = desc.branches
        else:
            assert not geo.bords[noeud] and desc.accepte(set())
            verdict["sat"] = True
        verdicts[lieu] = verdict

    return dict(ajout=ajout, occurrences=len(clauses), modeles_bloc=len(modeles),
                mots_admis=len(support), compilateur=verdicts,
                multibranche=verifier_localiseur(fichier, indices, support))


def campagne():
    clauses = lire_dimacs(SOURCE)
    assert len(clauses) == 74
    indices = set(range(19))
    modeles = modeles_du_bloc(clauses[:19])
    releves = [verifier_fichier(SOURCE, indices, modeles, None)]
    with TemporaryDirectory() as dossier:
        for ajout in ((7, -8), (7, -10)):
            variante = Path(dossier) / "variante.cnf"
            with variante.open("w", encoding="ascii") as fichier:
                print("p cnf", 17, len(clauses) + 1, file=fichier)
                for clause in (*clauses, ajout):
                    print(*clause, 0, file=fichier)
            releves.append(verifier_fichier(variante, indices | {len(clauses)}, modeles, ajout))
    return dict(source_sha256=sha256(SOURCE.read_bytes()).hexdigest(),
                ordre_variables_modeles=sorted(NOMS_BLOC),
                modeles_communs=sorted("".join(str(int(v in m)) for v in sorted(NOMS_BLOC))
                                       for m in modeles),
                essais=releves)


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
