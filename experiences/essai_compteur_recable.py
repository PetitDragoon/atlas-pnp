"""Comparer deux câblages sur les mêmes 24 formules anonymisées de la fiche 45."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from unittest.mock import patch

import decor_parite
from essai_bloc_cache import chercher, controler_cible
from projections_sat import variables
from reperage_portes import candidats_portes
from tomographie_parite import analyser


EMPREINTE_SELECTEUR = "7a265b5fdcc967c9150dd4c7f8f353f416275dcbfe32cc255f24e9f78f055a1a"


def recabler(formule):
    """Sur le second étage seulement, transformer q = p XOR C en C = p XOR q."""
    assert len(formule) == 74 and formule[18] == (4, -6)
    assert variables(formule[9:18]) == {3, 5, 6, 9, 10}
    permutation = {3: 6, 6: 3, -3: -6, -6: -3}
    etage = [tuple(permutation.get(lit, lit) for lit in c) for c in formule[9:18]]
    return formule[:9] + etage + formule[18:]


def paire(graine):
    original = decor_parite.montage("irregulier", graine)
    source = recabler(decor_parite.historique())
    # Seul le fichier d'entrée du générateur est remplacé pendant le montage.
    with patch.object(decor_parite, "historique", return_value=source):
        recable = decor_parite.montage("irregulier", graine)
    assert original[1:] == recable[1:]  # indices plantés, ports et rôle signé
    indices = original[1]
    assert any(original[0][i] != recable[0][i] for i in indices)
    assert all(original[0][i] == recable[0][i] for i in range(74) if i not in indices)
    return original, recable


def campagne():
    empreinte = sha256(Path(__file__).with_name("reperage_portes.py").read_bytes()).hexdigest()
    assert empreinte == EMPREINTE_SELECTEUR
    bilans = {nom: dict(formules=0, propositions=0, blocs_confirmes=0,
                        reperages_exacts=0, autres_blocs_confirmes=0,
                        reconnaissances_bloc_fourni=0, reglages_controles=0)
              for nom in ("original", "recable")}
    for graine in range(24):
        original, recable = paire(graine)
        for nom, montage in (("original", original), ("recable", recable)):
            clauses, indices, ports, garde, active, parite = montage
            # Le programme d'origine reçoit uniquement les 74 clauses.
            confirmes, propositions, _, _ = chercher(clauses, candidats_portes)
            # Ouvrir le corrigé après la recherche. Ce contrôle énumère les
            # 1 024 affectations brutes et vérifie les 16 mots visibles.
            bord, diagnostic = controler_cible(clauses, indices, ports, garde, active, parite)
            bloc = [c for i, c in enumerate(clauses) if i in indices]
            guide = analyser(bloc, bord)
            bilan = bilans[nom]
            bilan["formules"] += 1
            bilan["propositions"] += propositions
            bilan["blocs_confirmes"] += len(confirmes)
            bilan["reperages_exacts"] += confirmes == {indices: (bord, diagnostic)}
            bilan["autres_blocs_confirmes"] += len(confirmes.keys() - {indices})
            bilan["reconnaissances_bloc_fourni"] += (
                guide["statut"] == "exact" and guide["compte"] == 12
                and guide["candidats"] == [diagnostic]
            )
            bilan["reglages_controles"] += 2 ** len(bord)
    return {"sha256_selecteur": empreinte, "graines": [0, 23], "bilans": bilans}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dimacs", type=int, metavar="GRAINE",
                        help="afficher seulement la formule recâblée et anonymisée")
    args = parser.parse_args()
    if args.dimacs is None:
        print(json.dumps(campagne(), ensure_ascii=False, indent=2))
    else:
        formule = paire(args.dimacs)[1][0]
        print("p cnf", max(variables(formule)), len(formule))
        for clause in formule:
            print(*clause, 0)
