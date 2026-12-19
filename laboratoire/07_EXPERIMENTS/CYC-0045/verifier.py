"""Vérifier les certificats de CYC-0045, sans utiliser le générateur de preuves.

Exemples : verifier.py preuve instance.cnf preuve.json
           verifier.py modele instance.cnf modele.json
           verifier.py cloture instance.cnf
           verifier.py autotest

En DIMACS, les axiomes sont numérotés à partir de 1 dans l'ordre du fichier.
Chaque pas JSON donne deux « parents », un « pivot » positif et une « clause ».
Le champ « root » désigne la clause vide. Un modèle utilise le champ « model ».
La clôture énumère toutes les résolvantes non tautologiques de largeur ≤3
accessibles à partir des axiomes de largeur ≤3, jusqu'au point fixe.
"""

import argparse
import json
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path


class CertificatInvalide(ValueError):
    """Erreur localisée dans l'instance ou dans le certificat."""


def _clause(litteraux):
    if not isinstance(litteraux, (list, tuple, set, frozenset)):
        raise CertificatInvalide("Une clause doit être une collection de littéraux.")
    if any(type(lit) is not int or lit == 0 for lit in litteraux):
        raise CertificatInvalide("Littéral nul ou non entier dans une clause.")
    clause = frozenset(litteraux)
    if any(-lit in clause for lit in clause):
        raise CertificatInvalide("Clause tautologique.")
    return clause


def lire_dimacs(chemin):
    entete, courant, clauses = None, [], []
    for numero, ligne in enumerate(Path(chemin).read_text().splitlines(), 1):
        texte = ligne.strip()
        if not texte or texte.startswith("c"):
            continue
        mots = texte.split()
        if mots[0] == "p":
            if entete is not None or len(mots) != 4 or mots[1] != "cnf":
                raise CertificatInvalide(f"En-tête DIMACS invalide à la ligne {numero}.")
            entete = tuple(map(int, mots[2:]))
            if min(entete) < 0:
                raise CertificatInvalide("En-tête DIMACS négatif.")
            continue
        if entete is None:
            raise CertificatInvalide("En-tête DIMACS manquant avant les clauses.")
        for mot in mots:
            lit = int(mot)
            if abs(lit) > entete[0]:
                raise CertificatInvalide(f"Variable hors limites à la ligne {numero}.")
            if lit:
                courant.append(lit)
            else:
                clauses.append(_clause(courant))
                courant.clear()
    if entete is None or courant or len(clauses) != entete[1]:
        raise CertificatInvalide("DIMACS incomplet ou nombre de clauses incorrect.")
    return entete[0], clauses


def verifier_preuve(clauses, preuve):
    """Rejouer tous les pas, puis parcourir le cône déclaré depuis sa racine."""
    if not isinstance(preuve, dict) or not isinstance(preuve.get("steps"), list):
        raise CertificatInvalide("Champ steps absent ou invalide.")
    noeuds = [None] + [_clause(clause) for clause in clauses]
    nombre_axiomes = len(noeuds) - 1
    if any(len(clause) > 4 for clause in noeuds[1:]):
        raise CertificatInvalide("Axiome de largeur supérieure à quatre.")
    parents = {}
    for numero, pas in enumerate(preuve["steps"], nombre_axiomes + 1):
        if not isinstance(pas, dict):
            raise CertificatInvalide(f"Pas {numero} invalide.")
        paire, pivot = pas.get("parents"), pas.get("pivot")
        if not isinstance(paire, list) or len(paire) != 2:
            raise CertificatInvalide(f"Pas {numero} : deux parents requis.")
        if any(type(i) is not int or not 1 <= i < numero for i in paire):
            raise CertificatInvalide(f"Pas {numero} : parent inconnu ou non antérieur.")
        if type(pivot) is not int or pivot <= 0:
            raise CertificatInvalide(f"Pas {numero} : pivot positif requis.")
        gauche, droite = (noeuds[i] for i in paire)
        if -pivot in gauche:
            gauche, droite = droite, gauche
        if pivot not in gauche or -pivot not in droite:
            raise CertificatInvalide(f"Pas {numero} : pivot absent ou de même signe.")
        attendue = (gauche - {pivot}) | (droite - {-pivot})
        declaree = _clause(pas.get("clause"))
        if attendue != declaree or len(declaree) > 4:
            raise CertificatInvalide(f"Pas {numero} : résolvante inexacte ou trop large.")
        noeuds.append(declaree)
        parents[numero] = paire

    racine = preuve.get("root")
    if type(racine) is not int or not 1 <= racine < len(noeuds) or noeuds[racine]:
        raise CertificatInvalide("La racine doit désigner une clause vide vérifiée.")
    cone, pile = set(), [racine]
    while pile:
        numero = pile.pop()
        if numero not in cone:
            cone.add(numero)
            pile.extend(parents.get(numero, ()))
    return {
        "etapes_generees": len(parents),
        "etapes_cone": sum(i in parents for i in cone),
        "axiomes_cone": sum(i <= nombre_axiomes for i in cone),
        "clauses_distinctes_generees": len({noeuds[i] for i in parents}),
        "clauses_distinctes_cone": len({noeuds[i] for i in cone}),
        "quartiques_generees": len({noeuds[i] for i in parents if len(noeuds[i]) == 4}),
        "quartiques_cone": len({noeuds[i] for i in cone if len(noeuds[i]) == 4}),
        "largeur_max": max(map(len, noeuds[1:])),
    }


def verifier_modele(n, clauses, certificat):
    if not isinstance(certificat, dict) or not isinstance(certificat.get("model"), list):
        raise CertificatInvalide("Champ model absent ou invalide.")
    modele = certificat["model"]
    if (len(modele) != n or any(type(lit) is not int for lit in modele)
            or {abs(lit) for lit in modele} != set(range(1, n + 1))):
        raise CertificatInvalide("Le modèle doit signer exactement une fois chaque variable.")
    signes = set(modele)
    compteur = 0
    for compteur, clause in enumerate(clauses, 1):
        if not _clause(clause) & signes:
            raise CertificatInvalide(f"Le modèle falsifie l'axiome {compteur}.")
    return {"variables": n, "axiomes_satisfaits": compteur}


def cloture_ternaire(clauses):
    clauses = [_clause(clause) for clause in clauses]
    connues = {clause for clause in clauses if len(clause) <= 3}
    front = connues.copy()
    tailles = [len(connues)]
    while front:
        par_litteral = defaultdict(set)
        for clause in connues:
            for lit in clause:
                par_litteral[lit].add(clause)
        nouvelles = set()
        for gauche in front:
            for pivot in gauche:
                for droite in par_litteral[-pivot]:
                    candidate = (gauche - {pivot}) | (droite - {-pivot})
                    if len(candidate) <= 3 and not any(-lit in candidate for lit in candidate):
                        nouvelles.add(candidate)
        front = nouvelles - connues
        connues.update(front)
        tailles.append(len(connues))
    return {
        "tailles_successives": tailles,
        "nombre_clauses": len(connues),
        "par_largeur": dict(sorted(Counter(map(len, connues)).items())),
        "vide": frozenset() in connues,
        "axiomes_largeur_sup_3": sum(len(clause) > 3 for clause in clauses),
    }


def autotest():
    clauses = [[1], [-1], [2, 3, 4], [-2, 5, 6]]
    quartique = {"parents": [3, 4], "pivot": 2, "clause": [3, 4, 5, 6]}
    vide = {"parents": [1, 2], "pivot": 1, "clause": []}
    resultat = verifier_preuve(clauses, {"steps": [quartique, quartique, vide], "root": 7})
    if (resultat["quartiques_generees"], resultat["quartiques_cone"]) != (1, 0):
        raise RuntimeError("Échec de la distinction des quartiques distinctes dans le cône.")
    axiomes = [[2, 3, 4], [-2, 5, 6], [-3], [-4], [-5], [-6]]
    pas = [
        {"parents": [2, 1], "pivot": 2, "clause": [3, 4, 5, 6]},
        {"parents": [7, 3], "pivot": 3, "clause": [4, 5, 6]},
        {"parents": [8, 4], "pivot": 4, "clause": [5, 6]},
        {"parents": [9, 5], "pivot": 5, "clause": [6]},
        {"parents": [10, 6], "pivot": 6, "clause": []},
    ]
    cone = verifier_preuve(axiomes, {"steps": pas, "root": 11})
    if (cone["quartiques_cone"], cone["etapes_cone"], cone["axiomes_cone"]) != (1, 5, 6):
        raise RuntimeError("Décompte incorrect des ancêtres de la clause vide.")
    if verifier_modele(2, [[1, -2], [2]], {"model": [2, 1]})["axiomes_satisfaits"] != 2:
        raise RuntimeError("Échec du contrôle d'un modèle témoin.")
    invalides = [
        (verifier_preuve, (clauses, {"steps": [dict(vide, parents=[1, 5])], "root": 5})),
        (verifier_preuve, (clauses, {"steps": [dict(vide, pivot=2)], "root": 5})),
        (verifier_preuve, (clauses, {"steps": [dict(vide, parents=[1, 1])], "root": 5})),
        (verifier_preuve, (clauses, {"steps": [dict(vide, clause=[3])], "root": 5})),
        (verifier_preuve, (clauses, {"steps": [dict(quartique, clause=[])], "root": 5})),
        (verifier_preuve, (clauses, {"steps": [vide], "root": 1})),
        (verifier_preuve, ([[1, 2], [-1, -2]], {"steps": [dict(vide, clause=[2, -2])], "root": 3})),
        (verifier_preuve, ([[1, 2, 3], [-1, 4, 5, 6], []],
                           {"steps": [dict(vide, clause=[2, 3, 4, 5, 6])], "root": 3})),
        (verifier_modele, (2, [[1]], {"model": [1, -1]})),
        (verifier_modele, (2, [[1]], {"model": [1]})),
        (verifier_modele, (2, [[1, 2]], {"model": [-1, -2]})),
    ]
    for verifier, arguments in invalides:
        try:
            verifier(*arguments)
        except CertificatInvalide:
            continue
        raise RuntimeError("Un certificat volontairement altéré a été accepté.")
    cube = []
    for z, (a, b, c, d) in enumerate(product((1, -1), repeat=4), 5):
        cube.extend(([a, 2 * b, z], [-z, 3 * c, 4 * d]))
    fermeture = cloture_ternaire(cube)
    if fermeture["tailles_successives"] != [32, 160, 160] or fermeture["vide"]:
        raise RuntimeError("Échec de la fermeture ternaire du cube.")
    bloc_restreint = cube.copy()
    bloc_restreint[1] = [-5, 3, 21]
    bloc_restreint.append([-21, 4])
    fermeture_bloc = cloture_ternaire(bloc_restreint)
    if fermeture_bloc["par_largeur"] != {2: 1, 3: 185} or fermeture_bloc["vide"]:
        raise RuntimeError("Échec de la fermeture ternaire du bloc restreint.")
    return {
        "rejets_attendus": len(invalides),
        "cloture_cube": fermeture,
        "cloture_bloc_restreint": fermeture_bloc,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    commandes = parser.add_subparsers(dest="action", required=True)
    for action, aide in (("preuve", "Rejouer une réfutation DAG"),
                         ("modele", "Évaluer un modèle complet"),
                         ("cloture", "Saturer en largeur trois")):
        commande = commandes.add_parser(action, help=aide)
        commande.add_argument("dimacs", type=Path)
        if action != "cloture":
            commande.add_argument("certificat", type=Path)
    commandes.add_parser("autotest", help="Tester la clôture et le rejet des certificats altérés")
    args = parser.parse_args()
    try:
        if args.action == "autotest":
            bilan = autotest()
        else:
            n, clauses = lire_dimacs(args.dimacs)
            if args.action == "cloture":
                bilan = cloture_ternaire(clauses)
            else:
                certificat = json.loads(args.certificat.read_text())
                if args.action == "preuve":
                    bilan = verifier_preuve(clauses, certificat)
                else:
                    bilan = verifier_modele(n, clauses, certificat)
    except (ValueError, OSError) as exc:
        print(f"Vérification refusée : {exc}", file=sys.stderr)
        return 1
    print(json.dumps(bilan, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
