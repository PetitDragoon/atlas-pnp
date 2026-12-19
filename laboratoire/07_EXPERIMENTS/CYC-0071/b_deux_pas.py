"""Décider pour chaque décagone si deux pas suffisent dans toute orientation."""
from collections import Counter
from itertools import combinations
import sys

from b_supports import ARETES, VOISINS, RACINE, catalogue, circuits, masque

sys.path.insert(0, str(RACINE / "laboratoire/07_EXPERIMENTS/CYC-0025"))
from oracle_cadical import modele_sat


def contraintes():
    resultat = [(1,)]
    for voisins in VOISINS:
        variables = [e + 1 for _, e in voisins]
        for triple in combinations(variables, 3):
            resultat.append(triple)
            resultat.append(tuple(-x for x in triple))
    return resultat


def literaux(ordre):
    return tuple((e + 1) * (1 if i % 2 == 0 else -1)
                 for i, e in enumerate(ordre))


def dirige(mot, ordre):
    lecture = mot & masque(ordre)
    return lecture in (masque(ordre[::2]), masque(ordre[1::2]))


def principal():
    petits = {masque(c): c for n in (6, 8) for _, c in circuits(n)}
    bilan = Counter()
    exemples = {}
    for classe, sites, decagone, chemins in catalogue():
        if classe == "cachee":
            bilan[classe, "toujours"] += 1
            continue
        cible = masque(decagone)
        candidats = [c for m, c in petits.items() if m ^ cible in petits]
        clauses = contraintes()
        for c in candidats:
            signes = literaux(c)
            clauses.append(signes)
            clauses.append(tuple(-l for l in signes))
        solution = modele_sat(clauses, literaux(decagone), len(ARETES))
        if solution is None:
            bilan[classe, "toujours"] += 1
            continue
        etat = sum(1 << (l - 1) for l in solution if l > 0)
        assert etat & 1 and dirige(etat, decagone)
        assert all(sum((etat >> e) & 1 for _, e in voisins) == 2
                   for voisins in VOISINS)
        assert all(not dirige(etat, c) for c in candidats)
        longueurs = tuple(sorted({len(p) for p in chemins}))
        bilan[classe, "temoin", longueurs] += 1
        exemples.setdefault((classe, longueurs), (decagone, f"{etat:064x}"))
    print("Couverture universelle de deux pas", sorted(bilan.items()))
    print("Premiers témoins", sorted(exemples.items()))


if __name__ == "__main__":
    principal()
