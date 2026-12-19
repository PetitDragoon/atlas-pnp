"""Reconnaître la famille de CYC-0049 et construire sa réfutation depuis la CNF."""

import argparse
import json
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

# Le noyau de résolution et le vérificateur audités du cycle précédent.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0045"))
from solveur import Bloc, Cellule, Preuve, canon, obligations, verifier_cycle
from verifier import lire_dimacs

SIGNATURES = set(product((1, -1), repeat=4)) - {(1, 1, 1, 1)}


def reconnaitre(clauses):
    occurrences = defaultdict(list)
    for numero, clause in enumerate(clauses, 1):
        if len(clause) != 3 or len({abs(lit) for lit in clause}) != 3:
            raise ValueError("Chaque clause doit porter sur trois variables distinctes.")
        for lit in clause:
            occurrences[abs(lit)].append((numero, lit))

    # Un lien relie les deux clauses contenant un même nom de degré deux.
    liens = defaultdict(list)
    nb_liens = 0
    for positions in occurrences.values():
        if len(positions) == 2:
            (i, a), (j, b) = positions
            if a != -b:
                raise ValueError("Le pivot doit avoir deux signes opposés.")
            liens[i].append((j, a))
            liens[j].append((i, b))
            nb_liens += 1

    examens_locaux = 0

    def autres(i, *pivots):
        nonlocal examens_locaux
        examens_locaux += len(clauses[i - 1])
        exclus = {abs(p) for p in pivots}
        return canon(x for x in clauses[i - 1] if abs(x) not in exclus)

    def suivant(i, precedent):
        [(j, x)] = [lien for lien in liens[i] if lien[0] != precedent]
        return j, x

    coeurs = {}
    gardes = defaultdict(list)
    proprietaires = {}
    cellules = []
    visites = set()
    for i in range(1, len(clauses) + 1):
        if len(liens[i]) != 1:
            continue
        [(j, sortie)] = liens[i]
        if len(liens[j]) == 1:
            if i < j:
                cellules.append((i, j, sortie))
                visites.update((i, j))
            continue
        interface = autres(i, sortie)
        if any(len(occurrences[abs(x)]) != 4 for x in interface):
            continue
        # Depuis les sélecteurs, lire dans l'ordre le pont, le relais, la garde.
        milieu, moins_y = suivant(j, i)
        fin, moins_z = suivant(milieu, j)
        if len(liens[fin]) != 1 or len({i, j, milieu, fin}) != 4:
            raise ValueError("Chaîne de quatre clauses attendue.")
        a, b = autres(fin, moins_z)
        (c,) = autres(milieu, moins_y, moins_z)
        (d,) = autres(j, sortie, moins_y)
        axes = (a, b, c, d)
        if len({abs(x) for x in axes}) != 4:
            raise ValueError("Les quatre axes doivent être distincts.")
        if axes not in coeurs:
            if any(abs(x) in proprietaires for x in axes):
                raise ValueError("Deux cœurs différents partagent un axe.")
            coeurs[axes] = {}
            proprietaires.update({abs(x): axes for x in axes})
        garde = (Cellule(fin, milieu, -moins_z), -moins_y, Cellule(j, i, -sortie))
        gardes[axes].append(Bloc(axes, coeurs[axes], garde, interface))
        visites.update((i, j, milieu, fin))

    # Dans le témoin du pivot unique commun, deux demi-cellules par cœur
    # n'ont aucun lien de degré deux. Leur seul nom commun à toutes est ce pivot.
    isolees = [i for i in range(1, len(clauses) + 1) if not liens[i]]
    if isolees:
        candidats = set(map(abs, clauses[isolees[0] - 1]))
        for i in isolees[1:]:
            candidats.intersection_update(map(abs, clauses[i - 1]))
        if len(candidats) != 1 or any(len(groupe) != 1 for groupe in gardes.values()):
            raise ValueError("Pivot partagé unique et gardes individuelles attendus.")
        (commun,) = candidats
        moities = defaultdict(list)
        for i in isolees:
            paire = autres(i, commun)
            axes = proprietaires.get(abs(paire[0]))
            if axes is None or proprietaires.get(abs(paire[1])) != axes:
                raise ValueError("Demi-cellule partagée sans cœur.")
            moities[axes].append(i)
        if moities.keys() != gardes.keys():
            raise ValueError("Le pivot partagé doit rencontrer chaque cœur.")
        for i, j in moities.values():
            z = commun if commun in clauses[i - 1] else -commun
            if -z not in clauses[j - 1]:
                raise ValueError("Les deux moitiés doivent opposer le pivot partagé.")
            cellules.append((i, j, z))
            visites.update((i, j))

    for i, j, z in cellules:
        l, r = autres(i, z), autres(j, z)
        axes = proprietaires.get(abs(l[0]))
        if axes is None:
            raise ValueError("Cellule ordinaire sans garde.")
        a, b, c, d = axes
        if abs(a) not in {abs(x) for x in l}:
            i, j, z, l, r = j, i, -z, r, l
        if set(map(abs, l)) != {abs(a), abs(b)} or set(map(abs, r)) != {abs(c), abs(d)}:
            raise ValueError("La cellule ne porte pas sur les axes du cœur.")
        signature = tuple(1 if x in paire else -1
                          for x, paire in ((a, l), (b, l), (c, r), (d, r)))
        if isolees and abs(z) == commun and not (-1 in signature[:2] and -1 in signature[2:]):
            raise ValueError("Chaque moitié au pivot commun doit être vraie aux axes nuls.")
        if signature in coeurs[axes]:
            raise ValueError("Deux cellules portent la même signature.")
        coeurs[axes][signature] = Cellule(i, j, z)

    if len(visites) != len(clauses) or not gardes:
        raise ValueError("Le motif ne couvre pas le fichier.")
    for axes, cases in coeurs.items():
        if cases.keys() != SIGNATURES or any(
            len(occurrences[abs(x)]) != 15 + len(gardes[axes]) for x in axes
        ):
            raise ValueError("Signatures ou degrés du cœur incorrects.")
    blocs = [bloc for groupe in gardes.values() for bloc in groupe]
    k = verifier_cycle(blocs)
    mesures = dict(clauses_indexees=len(clauses), occurrences_indexees=3 * len(clauses),
                   variables_indexees=len(occurrences), liens_degre_deux=nb_liens,
                   cellules_lues=len(cellules), gardes_lues=len(blocs),
                   coeurs_identifies=len(coeurs), liaisons_cycle_verifiees=k,
                   demi_cellules_au_pivot_commun=len(isolees),
                   litteraux_reexamines_dans_autres=examens_locaux)
    return gardes, mesures


def appliquer_unites(preuve, bloc):
    a, b, c, d = bloc.axes
    special, y, pont = bloc.porte
    na, nb, nc, nd = (preuve.ids[(-x,)] for x in (a, b, c, d))
    t = preuve.res(special.gauche, na, a)
    t = preuve.res(t, nb, b)
    t = preuve.res(t, special.droite, special.pivot)
    t = preuve.res(t, nc, c)
    t = preuve.res(t, pont.gauche, y)
    t = preuve.res(t, nd, d)
    return preuve.res(t, pont.droite, pont.pivot)


def fermer_cycle(preuve, binaires):
    voisins = defaultdict(set)
    implication = {}
    for i in binaires:
        x, y = preuve.lignes[i]
        voisins[abs(x)].add(abs(y))
        voisins[abs(y)].add(abs(x))
        implication[-x, abs(y)] = (y, i)
        implication[-y, abs(x)] = (x, i)
    depart = min(voisins)
    ordre = [min(voisins[depart])]
    precedent = depart
    while ordre[-1] != depart:
        sommet = ordre[-1]
        (suivant,) = voisins[sommet] - {precedent}
        ordre.append(suivant)
        precedent = sommet

    def tour(lit):
        courant, t = implication[lit, ordre[0]]
        for sommet in ordre[1:]:
            suivant, i = implication[courant, sommet]
            t = preuve.res(t, i, courant)
            courant = suivant
        if courant != -lit:
            raise ValueError("Le tour doit revenir au littéral opposé.")
        return t

    return preuve.res(tour(depart), tour(-depart), depart)


def refuter(clauses):
    gardes, cout = reconnaitre(clauses)
    preuve = Preuve(clauses)
    binaires = []
    for groupe in gardes.values():
        # Le premier bloc calcule les quatre unités communes et sa propre binaire.
        binaires.append(obligations(preuve, groupe[0], "selective"))
        binaires.extend(appliquer_unites(preuve, bloc) for bloc in groupe[1:])
    racine = fermer_cycle(preuve, binaires)
    cout.update(arcs_implication_suivis=2 * cout["liaisons_cycle_verifiees"],
                resolutions_tentees=preuve.essais, resolutions_stockees=len(preuve.etapes))
    return {"root": racine, "steps": preuve.etapes}, cout


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dimacs", type=Path)
    parser.add_argument("preuve", type=Path)
    args = parser.parse_args()
    _, clauses = lire_dimacs(args.dimacs)
    certificat, mesures = refuter(clauses)
    args.preuve.write_text(json.dumps(certificat, ensure_ascii=False) + "\n")
    print(json.dumps(mesures, ensure_ascii=False))
