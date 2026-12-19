"""Décider une CNF par quotas, flot et élimination de variables à deux voisins."""

import argparse
from collections import Counter, defaultdict, deque
from itertools import chain, combinations, product
import json
from pathlib import Path

from contraintes_quotas import Quota, extraire
from elimination_deux_voisins import essayer_elimination
from essai_localisation_parite import lire_dimacs_avec_taille
from orientation_quotas import preparer, resoudre_flot


def normaliser(clauses):
    distinctes = set()
    for clause in clauses:
        lits = frozenset(clause)
        if not any(-lit in lits for lit in lits):
            distinctes.add(tuple(sorted(lits)))
    return sorted(distinctes)


def simplifier(lignes, imposes):
    """Propager les unités, y compris celles provenant des observations."""
    occurrences = defaultdict(list)
    restantes = [len(c) for c in lignes]
    satisfaites = [False] * len(lignes)
    file = deque(imposes)
    for i, c in enumerate(lignes):
        if not c:
            return None, {}
        if len(c) == 1:
            file.append(c[0])
        for lit in c:
            occurrences[lit].append(i)

    valeurs = {}
    while file:
        lit = file.popleft()
        nom, valeur = abs(lit), lit > 0
        if nom in valeurs:
            if valeurs[nom] != valeur:
                return None, valeurs
            continue
        valeurs[nom] = valeur
        for i in occurrences[lit]:
            satisfaites[i] = True
        for i in occurrences[-lit]:
            if satisfaites[i]:
                continue
            restantes[i] -= 1
            if restantes[i] == 0:
                return None, valeurs
            if restantes[i] == 1:
                file.append(next(x for x in lignes[i] if abs(x) not in valeurs))
    residu = {tuple(lit for lit in c if abs(lit) not in valeurs)
              for i, c in enumerate(lignes) if not satisfaites[i]}
    return sorted(residu), valeurs


def composantes(quotas):
    """Deux quotas partageant une variable sont traités dans la même composante."""
    par_variable = defaultdict(list)
    for i, quota in enumerate(quotas):
        for lit in quota.lits:
            par_variable[abs(lit)].append(i)

    visites = set()
    for depart in range(len(quotas)):
        if depart in visites:
            continue
        indices = [depart]
        visites.add(depart)
        for i in indices:
            for lit in quotas[i].lits:
                for voisin in par_variable.pop(abs(lit), ()):
                    if voisin not in visites:
                        indices.append(voisin)
                        visites.add(voisin)
        yield [quotas[i] for i in indices]


def restreindre(quotas, valeurs):
    """Conserver les quotas du montage d'origine quand une observation enlève des fils."""
    residu = []
    for q in quotas:
        libres = tuple(lit for lit in q.lits if abs(lit) not in valeurs)
        vrais = sum(valeurs[abs(lit)] == (lit > 0) for lit in q.lits if abs(lit) in valeurs)
        bas, haut = max(0, q.bas - vrais), min(len(libres), q.haut - vrais)
        if haut < bas:
            return None
        if bas or haut < len(libres):
            residu.append(Quota(libres, bas, haut))
    return residu


def preparer_composantes(quotas):
    return sorted((preparer(groupe) for groupe in composantes(quotas)),
                  key=lambda p: len(p.branchements))


def cout_plans(plans):
    tailles = [len(p.branchements) for p in plans]
    return max(tailles, default=0), sum(1 << k for k in tailles)


def temoin_par_polarites(quotas):
    """Essayer les réglages constants puis favoriser les signes réclamés sans opposition."""
    souhaits = set()
    noms = set()
    for quota in quotas:
        noms.update(map(abs, quota.lits))
        if quota.bas > 0:
            souhaits.update(quota.lits)
        if quota.haut < len(quota.lits):
            souhaits.update(-lit for lit in quota.lits)
    for essai in ("tout_eteint", "tout_allume", "polarites"):
        if essai == "polarites":
            modele = {v: v in souhaits and -v not in souhaits for v in noms}
        else:
            modele = dict.fromkeys(noms, essai == "tout_allume")
        if all(q.bas <= sum(modele[abs(lit)] == (lit > 0) for lit in q.lits) <= q.haut
               for q in quotas):
            return essai, modele
    return None, None


def resoudre(clauses, *, imposes=(), exposant=1, exact=False, quotas_seuls=False):
    """Traiter les composantes par flot ou par élimination. Le mode exact complète la recherche.

    Les observations sont des clauses unitaires supplémentaires. Le modèle est donné sur
    tous les noms qui figurent dans les clauses brutes ou dans ces observations.
    quotas_seuls reproduit le précédent algorithme avec son budget de branchement.
    """
    if type(exposant) is not int or exposant < 0:
        raise ValueError("L'exposant doit être un entier positif ou nul.")
    clauses = [tuple(c) for c in clauses]
    imposes = tuple(imposes)
    noms = set()
    taille = 2 + len(clauses)
    for groupe in chain(clauses, (imposes,)):
        for lit in groupe:
            if type(lit) is not int or not lit:
                raise ValueError("Chaque littéral doit être un entier signé non nul.")
            noms.add(abs(lit))
            taille += 1 + abs(lit).bit_length()
    # 2^limite <= taille^exposant, sans flottants ni calcul de cette puissance.
    limite = exposant * (taille.bit_length() - 1)
    plan_public = dict(taille=taille, exposant=exposant, limite_k=limite, k=0, borne_feuilles="0",
                       composantes=[], dans_budget=True, extraction="propagation_seule")
    resultat = dict(statut="UNSAT", plan=plan_public, branches_testees=0, calculs_flot=0, eliminations=[],
                    reconnaissance=dict(cliques=0, deux_sur_quatre=0, clauses_restantes=0))
    lignes = normaliser(clauses)
    residu, valeurs = simplifier(lignes, imposes)
    if residu is None:
        resultat["motif"] = "Contradiction par propagation des unités."
        return resultat
    quotas, resultat["reconnaissance"] = extraire(residu)
    plans = preparer_composantes(quotas)
    plan_public["extraction"] = "apres_propagation"
    if valeurs and any(p.branchements for p in plans):
        bruts, compteurs = extraire(lignes)
        reduits = restreindre(bruts, valeurs)
        if reduits is None:
            resultat["motif"] = "Les valeurs imposées contredisent un quota initial."
            return resultat
        autres = preparer_composantes(reduits)
        if cout_plans(autres) < cout_plans(plans):
            plans = autres
            resultat["reconnaissance"] = compteurs
            plan_public["extraction"] = "avant_propagation"
    listes = [list(p.branchements) for p in plans]
    k = max(map(len, listes), default=0)
    histogramme = Counter(map(len, listes))
    borne = " + ".join(f"{nombre} × 2^{s}" for s, nombre in sorted(histogramme.items())) or "0"
    plan_public.update(composantes=listes, k=k, dans_budget=k <= limite, borne_feuilles=borne)

    indecise = False
    for indice, plan in enumerate(plans):
        noms_choix = plan.branchements
        if len(noms_choix) > limite:
            if not quotas_seuls:
                statut, prolongement, bilan = essayer_elimination(plan.quotas)
                resultat["eliminations"].append(dict(bilan, composante=indice, statut=statut))
                if statut == "UNSAT":
                    resultat["motif"] = "Aucune affectation de la coupure ne prolonge les quotas de cette composante."
                    return resultat
                if statut == "SAT":
                    valeurs.update(prolongement)
                    continue
                temoin, modele = temoin_par_polarites(plan.quotas)
                if temoin is not None:
                    resultat["eliminations"][-1]["temoin_direct"] = temoin
                    valeurs.update(modele)
                    continue
            if not exact:
                # Une autre composante peut encore établir une contradiction.
                indecise = True
                continue
        for bits in product((False, True), repeat=len(noms_choix)):
            resultat["branches_testees"] += 1
            modele_local = resoudre_flot(plan, dict(zip(noms_choix, bits)), compteurs=resultat)
            if modele_local is not None:
                valeurs.update(modele_local)
                break
        else:
            resultat["motif"] = "Aucun branchement de cette composante ne satisfait ses quotas."
            return resultat

    if indecise:
        resultat.update(statut="INCONNU", motif="Une composante dépasse le budget de branchement et reste indécise.")
        return resultat

    # Les noms éliminés avec des tautologies ou des clauses déjà vraies sont libres.
    modele = {v: valeurs.get(v, False) for v in noms}
    if not (all(any(modele[abs(lit)] == (lit > 0) for lit in c) for c in clauses)
            and all(modele[abs(lit)] == (lit > 0) for lit in imposes)):
        raise RuntimeError("Le modèle obtenu échoue sur les clauses brutes ou les observations.")
    resultat.update(statut="SAT", modele=[v if modele[v] else -v for v in sorted(noms)])
    return resultat


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--cnf", type=Path, metavar="FICHIER", help="formule au format DIMACS")
    source.add_argument("--demo", action="store_true", help="les 4 950 paires sur 100 lampes")
    parser.add_argument("--imposer", nargs="+", type=int, default=[], metavar="LIT",
                        help="littéraux à rendre vrais, par exemple --imposer 1 -2")
    parser.add_argument("--exposant", type=int, default=1, metavar="C",
                        help="budget par composante, au plus N puissance C feuilles (défaut 1)")
    parser.add_argument("--exact", action="store_true",
                        help="continuer même au-delà du budget, avec un coût pouvant être exponentiel")
    parser.add_argument("--quotas-seuls", action="store_true",
                        help="reproduire le solveur initial en désactivant l'élimination à deux voisins")
    args = parser.parse_args()
    try:
        if args.demo:
            n, clauses = 100, list(combinations(range(1, 101), 2))
        else:
            n, clauses = lire_dimacs_avec_taille(args.cnf)
        if any(not 1 <= abs(lit) <= n for lit in args.imposer):
            raise ValueError("Observation hors des variables déclarées.")
        resultat = resoudre(clauses, imposes=args.imposer, exposant=args.exposant, exact=args.exact,
                            quotas_seuls=args.quotas_seuls)
    except (ValueError, OSError) as erreur:
        parser.error(str(erreur))
    print(json.dumps(resultat, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
