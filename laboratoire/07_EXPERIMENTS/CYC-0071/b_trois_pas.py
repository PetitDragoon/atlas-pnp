"""Déterminer quels supports admettent une simulation uniforme en trois pas."""
from collections import Counter, defaultdict
from itertools import combinations

from b_deux_pas import contraintes, dirige, literaux, modele_sat
from b_supports import ARETES, catalogue, circuits, masque, VOISINS


def index_paires(petits):
    somme = defaultdict(list)
    for gauche, droite in combinations(petits, 2):
        somme[gauche ^ droite].append((gauche, droite))
    return somme


def mauvais_etats(cible, petits, paires, decagone):
    """Chaque clause bloque le premier pas et le dernier vus aux deux extrémités."""
    depart = set(literaux(decagone))
    clauses = set()

    def orientations(c, retourne):
        bits = literaux(petits[c])
        if retourne:
            bits = tuple(-l if (cible >> (abs(l) - 1)) & 1 else l for l in bits)
        for signe in (1, -1):
            condition = {signe * l for l in bits}
            if all(-l not in depart for l in condition):
                yield condition - depart

    def bloquer(condition):
        if all(-l not in condition for l in condition):
            clauses.add(tuple(sorted(-l for l in condition)))

    sequences = []
    for premier in petits:
        if premier ^ cible in petits:
            for cond in orientations(premier, False):
                bloquer(cond)
        for milieu, dernier in paires.get(premier ^ cible, ()):
            for fin in (milieu, dernier):
                sequences.append((premier, fin))
                for a in orientations(premier, False):
                    for b in orientations(fin, True):
                        bloquer(a | b)
    return sorted(clauses), sequences


def principal():
    petits = {masque(c): c for n in (6, 8) for _, c in circuits(n)}
    paires = index_paires(petits)
    base = contraintes()
    bilan = Counter()
    premiers = {}
    for classe, sites, decagone, chemins in catalogue():
        if classe == "cachee":
            continue
        cible = masque(decagone)
        clauses, sequences = mauvais_etats(cible, petits, paires, decagone)
        solution = modele_sat(base + clauses, literaux(decagone), len(ARETES))
        cle = classe, tuple(sorted({len(c) for c in chemins})), solution is None
        bilan[cle] += 1
        if solution:
            mot = sum(1 << (l - 1) for l in solution if l > 0)
            assert mot & 1 and dirige(mot, decagone)
            assert all(sum((mot >> e) & 1 for _, e in voisins) == 2 for voisins in VOISINS)
            assert not any(dirige(mot, petits[m]) for m in petits if cible ^ m in petits)
            assert not any(dirige(mot, petits[m]) and dirige(mot ^ cible, petits[n])
                           for m, n in sequences)
            premiers.setdefault(cle, (decagone, f"{mot:064x}"))
        else:
            premiers.setdefault(cle, (decagone, len(clauses)))
    print("Classes, longueur(s) de chemins disponibles, couverture de trois pas",
          sorted(bilan.items()), flush=True)
    print("Exemples", sorted(premiers.items()), flush=True)


if __name__ == "__main__":
    principal()
