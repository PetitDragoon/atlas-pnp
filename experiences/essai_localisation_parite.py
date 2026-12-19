"""Localiser une parité gardée sur un DIMACS, ou rejouer le banc sans argument."""

import argparse
from collections import Counter
import json
from pathlib import Path

from essai_bloc_cache import chercher
from localiser_parite import candidats_quatre_ports


def localiser(clauses):
    return chercher(clauses, candidats_quatre_ports)


def lire_dimacs_avec_taille(chemin):
    """Lire le nombre de noms déclarés et les clauses, y compris sur un flux."""
    clauses = []
    clause = []
    entete = None
    with chemin.open(encoding="utf-8") as fichier:
        for ligne in fichier:
            mots = ligne.split()
            if not mots or mots[0] == "c":
                continue
            if mots[:2] == ["p", "cnf"] and entete is None and len(mots) == 4:
                entete = tuple(map(int, mots[2:]))
                if min(entete) < 0:
                    raise ValueError("Les tailles DIMACS doivent être positives ou nulles.")
                continue
            if entete is None:
                raise ValueError("En-tête p cnf manquant.")
            for mot in mots:
                lit = int(mot)
                if abs(lit) > entete[0]:
                    raise ValueError("Variable hors de la déclaration DIMACS.")
                if lit:
                    clause.append(lit)
                else:
                    clauses.append(tuple(clause))
                    clause = []
    if entete is None or clause or len(clauses) != entete[1]:
        raise ValueError("En-tête ou terminaison des clauses incohérents.")
    return entete[0], clauses


def lire_dimacs(chemin):
    return lire_dimacs_avec_taille(chemin)[1]


def diagnostic_fichier(chemin):
    solutions, propositions, _, _ = localiser(lire_dimacs(chemin))
    blocs = [
        dict(clauses=sorted(i + 1 for i in indices), ports=bord, **diagnostic)
        for indices, (bord, diagnostic) in solutions.items()
    ]
    return dict(candidats=propositions, blocs=sorted(blocs, key=lambda b: b["clauses"]))


def campagne():
    from controles_parite_locale import montage_controle, montage_double
    from essai_compteur_recable import paire
    from projections_sat import projeter

    bilans = {}

    def mesurer(cas, clauses, etiquettes):
        # Les étiquettes ne sont ouvertes qu'après localisation.
        solutions, propositions, _, _ = localiser(clauses)
        attendues = {}
        for indices, ports, garde, active, parite in etiquettes:
            attendues[frozenset(indices)] = (
                sorted(ports), dict(garde=garde, active=active, parite=parite, manquant=None)
            )
        for indices, (ports, diagnostic) in solutions.items():
            # Contrôle indépendant de la certification symbolique de chaque résultat.
            support = projeter([clauses[i] for i in sorted(indices)], ports)
            g = ports.index(diagnostic["garde"])
            assert len(support) == 12 and all(
                mot[g] != diagnostic["active"] or (sum(mot) - mot[g]) % 2 == diagnostic["parite"]
                for mot in support
            )
        compte = bilans.setdefault(cas, Counter())
        compte["essais"] += 1
        compte["resultats_exacts"] += solutions == attendues
        compte["blocs_attendus"] += len(attendues)
        compte["blocs_confirmes"] += len(solutions)
        compte["blocs_supplementaires"] += len(solutions.keys() - attendues.keys())
        compte["propositions"] += propositions

    for graine in (*range(24), *range(128, 136)):
        original, recable = paire(graine)
        lot = "initial" if graine < 24 else "reserve"
        for nom, montage in (("original", original), ("recable", recable)):
            clauses, *correction = montage
            mesurer(f"{lot}/{nom}", clauses, [correction])
        if graine < 24:
            clauses, indices, *_ = recable
            mesurer("decor_seul", [c for i, c in enumerate(clauses) if i not in indices], [])
            clauses, *correction = montage_controle(graine)
            mesurer("autre_cablage", clauses, [correction])
            clauses, *_ = montage_controle(graine, intact=False)
            mesurer("leurre", clauses, [])
    clauses, corrections = montage_double(0)
    mesurer("deux_compteurs", clauses, corrections)
    return bilans


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, help="formule DIMACS, sans indices ni corrigé")
    args = parser.parse_args()
    resultat = diagnostic_fichier(args.cnf) if args.cnf is not None else campagne()
    print(json.dumps(resultat, ensure_ascii=False, indent=2))
