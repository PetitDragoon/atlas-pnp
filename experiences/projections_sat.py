"""Deux contrôles finis pour la fiche 43, avec la seule bibliothèque standard."""

from itertools import product
from pathlib import Path


TEMOIN = (
    Path(__file__).resolve().parents[1]
    / "laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf"
)


def variables(clauses):
    return {abs(litteral) for clause in clauses for litteral in clause}


def projeter(clauses, bord):
    noms = sorted(variables(clauses))
    support = set()
    for valeurs in product((0, 1), repeat=len(noms)):
        bits = dict(zip(noms, valeurs))
        if all(any(bits[abs(lit)] == (lit > 0) for lit in clause) for clause in clauses):
            support.add(tuple(bits[nom] for nom in bord))
    return support


def tranches(support, indice):
    return [
        {mot[:indice] + mot[indice + 1:] for mot in support if mot[indice] == valeur}
        for valeur in (0, 1)
    ]


def est_affine(points):
    # Un ensemble non vide est affine sur F₂ s'il est fermé par le XOR de trois points.
    return all(
        tuple(x ^ y ^ z for x, y, z in zip(a, b, c)) in points
        for a, b, c in product(points, repeat=3)
    )


def tester_tomographie():
    clauses = [
        tuple(map(int, ligne.split()[:-1]))
        for ligne in TEMOIN.read_text().splitlines()
        if ligne and ligne[0] not in "cp"
    ]
    bloc, exterieur = clauses[:19], clauses[19:]
    bord = sorted(variables(bloc) & variables(exterieur))
    assert len(clauses) == 74 and bord == [1, 2, 3, 4]
    original = projeter(bloc, bord)
    assert len(original) == 12
    # Après projection du bit frais, les deux clauses interdisent le seul bord 0000.
    frais = max(variables(clauses)) + 1
    modifie = projeter(bloc + [(1, 2, frais), (-frais, 3, 4)], bord)
    assert modifie == original - {(0, 0, 0, 0)}
    for titre, support, attendu in [
        ("Bloc d’origine", original, [4]),
        ("Bloc privé de 0000", modifie, []),
    ]:
        gardes = []
        for indice, nom in enumerate(bord):
            branches = tranches(support, indice)
            if all(est_affine(branche) for branche in branches):
                gardes.append(nom)
        assert gardes == attendu
        print(f"{titre} : {len(support)} mots, gardes à deux branches affines {gardes}")
    pair, libre = tranches(original, bord.index(4))
    assert pair == {mot for mot in product((0, 1), repeat=3) if sum(mot) % 2 == 0}
    assert len(libre) == 8


def tester_cristallographie(taille, motifs, ordre, attendus, certificat):
    second_membre = sum(1 << i for i in motifs[1])
    recouvrements = []
    comptes = []
    for motif in motifs:
        lignes = [
            sum(1 << ((t - s) % taille) for s in motif) for t in range(taille)
        ]
        # Les lignes sont des décalages cycliques. On peut ancrer la première en 0.
        if ordre == 2:
            profil = [(lignes[0] & a).bit_count() for a in lignes]
        else:
            profil = [(lignes[0] & a & b).bit_count() for a, b in product(lignes, repeat=2)]
        recouvrements.append(profil)
        if motif == motifs[0]:
            somme = 0
            for t in certificat:
                somme ^= lignes[t]
            assert somme == 0 and sum(t in motifs[1] for t in certificat) % 2 == 1
        compte = 0
        for mot in range(1 << taille):
            image = sum(
                ((mot & ligne).bit_count() % 2) << t for t, ligne in enumerate(lignes)
            )
            compte += image == second_membre
        comptes.append(compte)
    assert recouvrements[0] == recouvrements[1] and comptes == attendus
    print(f"Ordre {ordre}, {taille} équations : recouvrements identiques, solutions {comptes}")


if __name__ == "__main__":
    tester_tomographie()
    tester_cristallographie(
        12, [(0, 1, 3, 5, 6), (0, 1, 2, 4, 7)], 2, [0, 16], [0, 3, 4, 7]
    )
    tester_cristallographie(
        14, [(0, 1, 3, 4, 5, 6, 9), (0, 3, 4, 5, 6, 8, 9)],
        3, [0, 512], [0, 1, 3, 6],
    )
