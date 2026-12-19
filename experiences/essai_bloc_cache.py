"""Essai de repérage dans une formule complète. Exécution sans dépendance externe."""

import argparse
from collections import Counter
from itertools import product
import json

from decor_parite import montage
from projections_sat import projeter, variables
from reperage_portes import candidats_degres, candidats_portes
from tomographie_parite import analyser


def chercher(clauses, selecteur):
    """Le détecteur ne reçoit ni découpage, ni bord, ni identité de la garde."""
    propositions = selecteur(clauses)
    confirmes = {}
    pic_alloues = 0
    max_support = 0
    for indices in propositions:
        bloc = [c for i, c in enumerate(clauses) if i in indices]
        reste = [c for i, c in enumerate(clauses) if i not in indices]
        bord = sorted(variables(bloc) & variables(reste))
        if len(bord) != 4:
            continue
        verdict = analyser(bloc, bord)
        pic_alloues = max(pic_alloues, verdict["stats"]["total_alloues"])
        max_support = max(max_support, verdict["stats"]["accessibles"])
        if verdict["statut"] == "exact":
            confirmes[indices] = (bord, verdict["candidats"][0])
    return confirmes, len(propositions), pic_alloues, max_support


def controler_cible(clauses, indices, bord, garde, active, parite):
    """Recompter les seize réglages à partir des clauses brutes, côté correction."""
    bloc = [c for i, c in enumerate(clauses) if i in indices]
    assert len(clauses) == 74 and len(bloc) == 19
    frontiere = sorted(bord)
    position = frontiere.index(garde)
    attendus = {
        mot for mot in product((0, 1), repeat=4)
        if mot[position] != active or (sum(mot) - mot[position]) % 2 == parite
    }
    assert len(attendus) == 12 and projeter(bloc, frontiere) == attendus
    return frontiere, dict(garde=garde, active=active, parite=parite, manquant=None)


def campagne():
    compteurs = {}
    for graine in range(24):
        for cas in ("historique", "irregulier", "decor_seul"):
            source = "irregulier" if cas == "decor_seul" else cas
            clauses, indices, bord, garde, active, parite = montage(source, graine)
            indices = frozenset(indices)
            if cas == "decor_seul":
                clauses = [c for i, c in enumerate(clauses) if i not in indices]

            sorties = {
                nom: chercher(clauses, selecteur)
                for nom, selecteur in (("degres", candidats_degres), ("portes", candidats_portes))
            }
            if cas != "decor_seul":
                attendu = controler_cible(clauses, indices, bord, garde, active, parite)
            for nom, (trouves, annonces, pic, support) in sorties.items():
                bilan = compteurs.setdefault((cas, nom), Counter())
                bilan["essais"] += 1
                bilan["propositions"] += annonces
                bilan["blocs_confirmes"] += len(trouves)
                bilan["max_noeuds_alloues_par_projection"] = max(
                    bilan["max_noeuds_alloues_par_projection"], pic
                )
                bilan["max_noeuds_du_support_final"] = max(
                    bilan["max_noeuds_du_support_final"], support
                )
                if cas == "decor_seul":
                    bilan["essais_avec_annonce_confirmee"] += bool(trouves)
                else:
                    bilan["reussites_uniques_exactes"] += trouves == {indices: attendu}
                    bilan["blocs_confirmes_hors_cible"] += len(trouves.keys() - {indices})
    return {f"{cas}/{nom}": dict(compte) for (cas, nom), compte in compteurs.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dimacs", type=int, metavar="GRAINE",
                        help="émettre le témoin irrégulier anonymisé, sans corrigé")
    options = parser.parse_args()
    if options.dimacs is None:
        print(json.dumps(campagne(), ensure_ascii=False, indent=2))
    else:
        formule = montage("irregulier", options.dimacs)[0]
        print("p cnf", max(variables(formule)), len(formule))
        for clause in formule:
            print(*clause, 0)
