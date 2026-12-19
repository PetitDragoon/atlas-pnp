"""Retrouver le cercle et compter depuis un DIMACS entier, sans ordre fourni."""

import argparse
from itertools import combinations, groupby, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'experiences'))
from essai_localisation_parite import lire_dimacs_avec_taille


def normaliser(brute):
    signes = []
    for _, groupe in groupby(sorted(brute, key=abs), key=abs):
        premier = next(groupe)
        if any(x != premier for x in groupe):
            return None  # tautologie
        signes.append(premier)
    return tuple(signes)


def support(clause):
    return tuple(map(abs, clause))


def decomposer(n, clauses):
    normalisees = []
    for brute in clauses:
        c = normaliser(brute)
        if c is None:
            continue
        if len(c) > 3:
            return None, [], 0, 'largeur_superieure_a_trois'
        normalisees.append(c)
    uniques = [c for c, _ in groupby(sorted(normalisees))]
    fenetres, reste = [], []
    for noms, groupe in groupby(sorted(uniques, key=support), key=support):
        lignes = list(groupe)
        opposee = tuple(-x for x in noms)
        if len(noms) == 3 and noms in lignes and opposee in lignes:
            fenetres.append(noms)
            reste.extend(c for c in lignes if c not in (noms, opposee))
        else:
            reste.extend(lignes)
    if n < 5 or len(fenetres) != n:
        return None, reste, len(fenetres), 'nombre_de_fenetres'

    voisins = [[] for _ in range(n + 1)]
    paires = sorted(p for f in fenetres for p in combinations(f, 2))
    for (u, v), groupe in groupby(paires):
        if sum(1 for _ in groupe) == 2:
            voisins[u].append(v)
            voisins[v].append(u)
    if any(len(vs) != 2 for vs in voisins[1:]):
        return None, reste, n, 'voisinages'
    ordre = [1, min(voisins[1])]
    while len(ordre) < n:
        a, b = voisins[ordre[-1]]
        suivant = b if a == ordre[-2] else a
        if suivant == ordre[0]:
            return None, reste, n, 'cycle_non_couvrant'
        ordre.append(suivant)
    boucle = ordre + ordre[:2]
    reconstruites = sorted(tuple(sorted(boucle[i:i + 3])) for i in range(n))
    if ordre[0] not in voisins[ordre[-1]] or reconstruites != fenetres:
        return None, reste, n, 'fenetres_incoherentes'
    return ordre, reste, n, None


def transfert(fixes):
    """Transfert du 35 : les deux bits de départ et les deux derniers bits."""
    def autorises(valeur):
        return (0, 1) if valeur == -1 else (valeur,)

    etats = {(a, b, a, b): 1 for a, b in product(autorises(fixes[0]), autorises(fixes[1]))}
    for impose in fixes[2:]:
        suite = {}
        for (a, b, x, y), nombre in etats.items():
            for z in autorises(impose):
                if not x == y == z:
                    etat = (a, b, y, z)
                    suite[etat] = suite.get(etat, 0) + nombre
        etats = suite
    return sum(nombre for (a, b, x, y), nombre in etats.items()
               if not (x == y == a or y == a == b))


def resoudre(n, clauses, une_exception=False):
    ordre, reste, h, erreur = decomposer(n, clauses)
    resultat = {'supports_opposes': h}
    if erreur:
        return dict(resultat, statut='DECOMPOSITION_REFUSEE', raison=erreur)
    resultat.update(ordre=ordre, supplementaires=reste)
    centre, exception = (), None
    if reste:
        intersection = [l for l in reste[0] if all(l in c for c in reste[1:])]
        if len(intersection) >= 2 and all(len(c) == 3 for c in reste):
            centre = tuple(intersection[:2])
        elif une_exception:
            # Au moins une des deux premières règles est dans le groupe principal.
            for clause in reste[:2]:
                if len(clause) != 3:
                    continue
                for paire in combinations(clause, 2):
                    hors = [c for c in reste if len(c) != 3 or not all(l in c for l in paire)]
                    if len(hors) == 1:
                        centre, exception = paire, hors[0]
                        break
                if centre:
                    break
            if len(reste) == 1 and not centre:
                exception = reste[0]
        if not centre and exception is None:
            raison = 'arite_du_reste' if any(len(c) != 3 for c in reste) else 'paire_absente'
            return dict(resultat, statut='DECOMPOSITION_REFUSEE', raison=raison)

    position = [0] * (n + 1)
    for i, v in enumerate(ordre):
        position[v] = i
    termes = []

    def compter_faux(coefficient, *groupes):
        fixes = [-1] * n
        for groupe in groupes:
            for lit in groupe:
                i, bit = position[abs(lit)], int(lit < 0)
                if fixes[i] not in (-1, bit):
                    termes.append({'signe': coefficient, 'valeur': 0, 'transfert': False})
                    return 0
                fixes[i] = bit
        valeur = transfert(fixes)
        termes.append({'signe': coefficient, 'valeur': valeur, 'transfert': True})
        return coefficient * valeur

    # Chaque terme impose la fausseté de ses littéraux. Pour forcer un pétale
    # à être vrai, on ajoute donc sa négation à la fixation W.
    petales_negatifs = [-lit for c in reste if c != exception for lit in c if lit not in centre]

    def compte_groupe(signe, condition):
        valeur = compter_faux(signe, condition)
        if centre:
            valeur += compter_faux(-signe, condition, centre)
            valeur += compter_faux(signe, condition, centre, petales_negatifs)
        return valeur

    total = compte_groupe(1, ())
    if exception is not None:
        total += compte_groupe(-1, exception)
    return dict(resultat, statut='COMPTE_CERTIFIE', centre=centre, exception=exception,
                modeles=total, termes=termes, transferts=sum(t['transfert'] for t in termes))


def depuis_dimacs(fichier, une_exception=False):
    n, clauses = lire_dimacs_avec_taille(fichier)
    return resoudre(n, clauses, une_exception)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dimacs', type=Path)
    parser.add_argument('--une-exception', action='store_true')
    args = parser.parse_args()
    # Les champs DIMACS et les comptes exacts peuvent légitimement dépasser 4 300 chiffres décimaux.
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    try:
        resultat = depuis_dimacs(args.dimacs, args.une_exception)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(resultat, ensure_ascii=False))
