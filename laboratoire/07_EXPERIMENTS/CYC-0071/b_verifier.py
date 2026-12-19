"""Contrôler la table des 2 777 témoins et une distance exacte de sept."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from b_supports import catalogue, circuits, masque, VOISINS


ICI = Path(__file__).resolve().parent
PETITS = {masque(c): (masque(c[::2]), masque(c[1::2]))
          for n in (6, 8) for _, c in circuits(n)}


def controle_etat(mot, decagone):
    assert mot.bit_length() <= 256 and mot & 1
    assert mot & masque(decagone) in (masque(decagone[::2]), masque(decagone[1::2]))
    assert all(sum(mot >> e & 1 for _, e in voisins) == 2 for voisins in VOISINS)


def lister_temoins():
    paires = defaultdict(list)
    for m, n in combinations(PETITS, 2):
        paires[m ^ n].append((m, n))
    attendus = {c for classe, _, c, _ in catalogue() if classe != "cachee"}
    controles = 0
    for ligne in (ICI / "b_temoins.tsv").read_text().splitlines():
        etiquettes, hexa = ligne.split("\t")
        decagone = tuple(map(int, etiquettes.split(",")))
        attendus.remove(decagone)
        x = int(hexa, 16)
        cible = masque(decagone)
        y = x ^ cible
        for sommet in (x, y):
            controle_etat(sommet, decagone)
        assert cible not in PETITS
        premiers = [m for m, sens in PETITS.items() if x & m in sens]
        derniers = [n for n, sens in PETITS.items() if y & n in sens]
        assert all(cible ^ m not in PETITS for m in premiers)
        for m in premiers:
            suivant = x ^ m
            for n in derniers:
                reste = cible ^ m ^ n
                assert reste not in PETITS       # Trois pas.
                for j, k in paires.get(reste, ()):
                    assert suivant & j not in PETITS[j]
                    assert suivant & k not in PETITS[k]
        controles += 1
    assert not attendus and controles == 2777
    print(f"{controles} orientations vérifiées, distance supérieure à quatre.")


def boule(x, rayon):
    atteints, front = {x}, {x}
    tailles = []
    for _ in range(rayon):
        front = {z ^ m for z in front for m, sens in PETITS.items()
                 if z & m in sens} - atteints
        atteints.update(front)
        tailles.append(len(atteints))
    return atteints, tailles


def historique():
    decagone = (80, 147, 145, 156, 157, 152, 153, 148, 151, 81)
    x = int("3333333393333333363536535539663333339333333633333633533533593533", 16)
    controle_etat(x, decagone)
    chemin = (
        (5, 7, 193, 194, 19, 18),
        (16, 83, 81, 151, 149, 211, 208, 19),
        (144, 149, 148, 153, 152, 157, 156, 145),
        (16, 83, 80, 147, 144, 211, 208, 19),
        (5, 7, 193, 194, 19, 18),
    )
    courant = x
    for cycle in chemin:
        m = masque(cycle)
        assert m in PETITS and courant & m in PETITS[m]
        courant ^= m
    assert courant == x ^ masque(decagone)
    g, tg = boule(x, 2)
    d, td = boule(courant, 2)
    assert tg == [86, 3970] and td == [84, 3794] and g.isdisjoint(d)
    print("Décagone historique, extérieur de distance cinq.", tg, td)


def distance_sept():
    decagone = (1, 12, 13, 8, 9, 4, 7, 193, 192, 3)
    x = int("3333333333333339333333333333333a333333333333333a36653666555366c3", 16)
    y = x ^ masque(decagone)
    controle_etat(x, decagone)
    controle_etat(y, decagone)
    chemin = (
        (1, 12, 14, 49, 48, 2),
        (61, 63, 249, 251, 184, 187, 120, 123),
        (8, 13, 14, 60, 61, 10),
        (48, 53, 52, 57, 56, 61, 60, 49),
        (61, 63, 249, 251, 184, 187, 120, 123),
        (4, 9, 10, 56, 57, 6),
        (2, 53, 52, 6, 7, 193, 192, 3),
    )
    courant = x
    for cycle in chemin:
        m = masque(cycle)
        assert m in PETITS and courant & m in PETITS[m]
        courant ^= m
    assert courant == y
    g, tg = boule(x, 3)
    d, td = boule(y, 3)
    assert tg == [90, 4228, 137379] and td == [93, 4472, 147621]
    assert g.isdisjoint(d)
    print("Distance sept vérifiée par sept pas légaux et deux boules disjointes.", tg, td)


if __name__ == "__main__":
    lister_temoins()
    historique()
    distance_sept()
