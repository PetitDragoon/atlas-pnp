"""Compte exact sur un cercle 1..n. Les littéraux DIMACS décrivent des clauses."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0032"))
from recouvrements import Compteur  # Même compteur d’affectations partielles que CYC-0032.


def normaliser(n, clauses):
    if type(n) is not int or n < 5:
        raise ValueError("Le cercle doit avoir au moins cinq positions.")
    distinctes = {}
    lignes = litteraux = 0
    for brute in clauses:
        c = tuple(brute)
        lignes += 1
        litteraux += len(c)
        if (len(c) != 3 or any(type(v) is not int or not 1 <= abs(v) <= n for v in c)
                or len({abs(v) for v in c}) != 3):
            raise ValueError("Une clause doit porter sur trois lampes distinctes du cercle.")
        distinctes[tuple(sorted(c, key=abs))] = None
    return list(distinctes), {"clauses_lues": lignes, "litteraux_lus": litteraux,
                              "doublons": lignes - len(distinctes)}


def verifier_bloc_complet(clauses):
    signes = {}
    lectures = 0
    for c in clauses:
        for v in c:
            lectures += 1
            if abs(v) in signes and signes[abs(v)] != v:
                return None, {"reconnu": False, "raison": "polarites", "litteraux_examines": lectures}
            signes[abs(v)] = v
    r = len(signes)
    reconnu = r >= 3 and len(clauses) == comb(r, 3)
    return (signes if reconnu else None,
            {"reconnu": reconnu, "raison": "complet" if reconnu else "nombre_de_supports",
             "ports": r, "litteraux_examines": lectures})


def compter_quota(n, signes, fixes=None):
    """Admettre au plus deux lampes ayant la valeur qui falsifie leur littéral."""
    fixes = {} if fixes is None else fixes

    def touche(v, bit):
        return v in signes and bit == int(signes[v] < 0)

    def valeurs(v):
        return (fixes[v],) if v in fixes else (0, 1)

    couche = {(a, b, a, b, touche(1, a) + touche(2, b)): 1 for a, b in product(valeurs(1), valeurs(2))}
    additions = extensions = 0
    for v in range(3, n + 1):
        suite = Counter()
        for (a, b, x, y, k), nombre in couche.items():
            for z in valeurs(v):
                extensions += 1
                suivant = k + touche(v, z)
                if x == y == z or suivant > 2:
                    continue
                suite[a, b, y, z, suivant] += nombre
                additions += 1
        couche = suite
    total = 0
    for (a, b, x, y, _), nombre in couche.items():
        if x != y or y != a:
            if y != a or a != b:
                total += nombre
                additions += 1
    return total, {"transferts_quota": 1, "extensions": extensions, "additions_dp": additions}


def trouver_centres(clauses, budget):
    """Recherche complète par profondeur croissante, puis affectation unique."""
    paires = [list(combinations(c, 2)) for c in clauses]
    index = defaultdict(int)
    for i, options in enumerate(paires):
        for p in options:
            index[p] |= 1 << i
    plein = (1 << len(clauses)) - 1
    cout = {"paires_indexees": 3 * len(clauses), "noeuds_par_profondeur": [],
            "branches_creees": 0, "paires_d_affectation_examinees": 0}
    for limite in range(min(budget, len(clauses)) + 1):
        cout["noeuds_par_profondeur"].append(0)
        pile = [(plein, ())]
        while pile:
            restants, choix = pile.pop()
            cout["noeuds_par_profondeur"][-1] += 1
            if restants == 0:
                groupes = {p: [] for p in choix}
                for i, options in enumerate(paires):
                    for p in choix:
                        cout["paires_d_affectation_examinees"] += 1
                        if p in options:
                            groupes[p].append(i)
                            break
                return [(p, ids) for p, ids in groupes.items() if ids], cout
            if len(choix) < limite:
                i = (restants & -restants).bit_length() - 1
                for p in reversed(paires[i]):
                    pile.append((restants & ~index[p], choix + (p,)))
                    cout["branches_creees"] += 1
    return None, cout


def masque(litteraux):
    z = u = 0
    for v in litteraux:
        if v > 0:
            z |= 1 << (v - 1)
        else:
            u |= 1 << (-v - 1)
    return None if z & u else (z, u)


def facteurs_centres(clauses, groupes):
    facteurs = []
    for centre, indices in groupes:
        if len(indices) == 1:
            facteurs.append([(-1, masque(clauses[indices[0]]))])
        else:
            complement = list(centre)
            for i in indices:
                petale = next(v for v in clauses[i] if v not in centre)
                complement.append(-petale)
            facteurs.append([(-1, masque(centre)), (1, masque(complement))])
    return facteurs


def developper(n, facteurs):
    # La branche identité de chaque facteur recopie les mêmes coefficients.
    coeffs = {(0, 0): 1}
    cout = Counter(transitions_examinees=0, identites_recopiees=0,
                   contradictions=0, destinations_deja_presentes=0, cles_annulees=0,
                   cles_max=1, bits_max_coefficient=1)
    for termes in facteurs:
        suite = coeffs.copy()
        cout["identites_recopiees"] += len(coeffs)
        for (a, b), c in coeffs.items():
            for signe, fixation in termes:
                cout["transitions_examinees"] += 1
                if fixation is None or a & fixation[1] or b & fixation[0]:
                    cout["contradictions"] += 1
                    continue
                cle = (a | fixation[0], b | fixation[1])
                if cle in suite:
                    cout["destinations_deja_presentes"] += 1
                suite[cle] = suite.get(cle, 0) + signe * c
                cout["bits_max_coefficient"] = max(cout["bits_max_coefficient"], abs(suite[cle]).bit_length())
        coeffs = {k: c for k, c in suite.items() if c}
        cout["cles_annulees"] += len(suite) - len(coeffs)
        cout["cles_max"] = max(cout["cles_max"], len(coeffs))
    compteur = Compteur(n)
    total = 0
    valeurs = [] if len(coeffs) <= 9 else None
    for (z, u), c in sorted(coeffs.items()):
        lits = [k if (z >> (k-1)) & 1 else -k for k in range(1, n+1) if ((z | u) >> (k-1)) & 1]
        valeur = compteur.compter(lits)
        total += c * valeur
        if valeurs is not None:
            valeurs.append({"litteraux_faux": lits, "coefficient": c, "compte": valeur})
    cout["cles_finales"] = len(coeffs)
    cout["feuilles_du_produit_non_elague"] = prod(1 + len(f) for f in facteurs)
    return total, dict(cout), dict(compteur.couts), valeurs


def compter(n, entree, budget=2, strategie="auto"):
    if type(budget) is not int or budget < 0:
        raise ValueError("Le budget de centres doit être un entier positif ou nul.")
    if strategie not in {"auto", "centres", "fusion", "quota"}:
        raise ValueError("Stratégie inconnue.")
    clauses, lecture = normaliser(n, entree)
    t = len(clauses)
    # Aucun parcours dédié aux quadruples d'indices. Une fixation construite
    # par le produit peut néanmoins représenter l'intersection de quatre clauses.
    bilan = {"n": n, "t_distinct": t, "lecture": lecture, "budget": budget,
             "quartets_possibles": comb(t, 4), "quartets_enumeres_explicitement": 0,
             "sous_familles_non_vides_d_indices": (1 << t) - 1}
    if strategie in {"auto", "quota"}:
        signes, controle = verifier_bloc_complet(clauses)
        bilan["reconnaissance_quota"] = controle
        if signes:
            total, couts = compter_quota(n, signes)
            return {**bilan, "methode": "quota", "modeles": total, "cout_quota": couts,
                    "appels_fixations": 0, "transitions_symboliques": 0}
        if strategie == "quota":
            return {**bilan, "methode": "hors_raccourci", "modeles": None}
    groupes = None
    if strategie in {"auto", "centres"}:
        groupes, cout = trouver_centres(clauses, budget)
        bilan["selection_centres"] = cout
    if groupes is None:
        facteurs = [[(-1, masque(c))] for c in clauses]
        methode = "fusion"
    else:
        facteurs = facteurs_centres(clauses, groupes)
        methode = "centres"
        bilan["groupes"] = [{"paire": list(p), "clauses": [i+1 for i in ids]} for p, ids in groupes]
    total, expansion, appels, valeurs = developper(n, facteurs)
    return {**bilan, "methode": methode, "modeles": total, "developpement": expansion,
            "compteur": appels, "appels_fixations": appels["appels"],
            "transitions_symboliques": expansion["transitions_examinees"], "petite_trace": valeurs}
