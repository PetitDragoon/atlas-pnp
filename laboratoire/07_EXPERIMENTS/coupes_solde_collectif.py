"""CYC-0050. Rejeu depuis la racine avec python3 -B, compilateur C++17 requis."""

import argparse
from fractions import Fraction
from itertools import combinations
from math import comb
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from rarete_compensation_classes import toutes_les_tables


def faces_par_triple(n):
    """Énumération indépendante à partir des coordonnées libres de chaque face."""
    triples = list(combinations(range(n), 3))
    faces = []
    for triple in triples:
        directions = sum(1 << i for i in triple)
        sommets = [x for x in range(1 << n) if x & ~directions == 0]
        bases = [x for x in range(1 << n) if x & directions == 0]
        faces.append([sum(1 << (base | x) for x in sommets) for base in bases])
    return faces


def profil(table, faces):
    """Compte les faces impaires par triple, dans l'ordre lexicographique."""
    return [sum((table & masque).bit_count() % 2 for masque in triple)
            for triple in faces]


def numerateur(impaires, faces):
    demi = len(faces[0]) // 2
    return sum(max(0, nombre - demi) for nombre in impaires)


def plafond_decimal(x, chiffres=12):
    puissance = 10 ** chiffres
    entier = -(-x.numerator * puissance // x.denominator)
    unites, fraction = divmod(entier, puissance)
    return f"{unites},{fraction:0{chiffres}d}"


def verifier_quatre():
    couts = toutes_les_tables()
    faces = faces_par_triple(4)
    maximum = [-1] * 8
    nombre = [0] * 8
    temoins = [0] * 8
    for table, cout in enumerate(couts):
        score = numerateur(profil(table, faces), faces)
        for rayon in range(max(4, cout), 8):
            if score > maximum[rayon]:
                maximum[rayon], temoins[rayon], nombre[rayon] = score, table, 0
            if score == maximum[rayon]:
                nombre[rayon] += 1
    assert maximum[4:] == [3, 4, 4, 4]
    print("Quatre entrées, dénominateur 4. Toutes les tables distinctes de CYC-0039.")
    for rayon in range(4, 8):
        f = temoins[rayon]
        print(f"r={rayon} maximum={maximum[rayon]}/4 témoins_dans_la_boule={nombre[rayon]} "
              f"exemple=0x{f:04x} coût={couts[f]} faces_impaires={profil(f, faces)}")
    return {r: Fraction(maximum[r], 4) for r in range(4, 8)}


def evaluer_portes(portes):
    fils = [sum(1 << x for x in range(32) if (x >> i) & 1) for i in range(5)]
    for instruction in portes:
        op, i, j = instruction.split(",")
        a, b = fils[int(i)], fils[int(j)]
        fils.append({"et": a & b, "ou": a | b, "xor": a ^ b,
                     "diff": a & ~b, "diffinv": ~a & b}[op])
    return fils[-1] if portes else 0


def verifier_cinq(rayon_max):
    source = Path(__file__).with_suffix(".cpp")
    with TemporaryDirectory() as dossier:
        programme = Path(dossier) / "coupes"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        str(source), "-o", str(programme)], check=True)
        lignes = subprocess.check_output([str(programme), str(rayon_max)], text=True)

    faces = faces_par_triple(5)
    assert len(faces) * len(faces[0]) // 2 == 20
    attendus = [0, 2, 4, 8, 12, 16, 16]
    valeurs = {}
    print("Cinq entrées, dénominateur 20. Une ligne par rayon de boule.")
    for ligne in lignes.splitlines():
        r, score, hexadecimal, brutes, taille, *portes = ligne.split()
        rayon, maximum, table = int(r), int(score), int(hexadecimal, 16)
        assert len(portes) == int(taille) <= rayon
        assert evaluer_portes(portes) == table
        impaires = profil(table, faces)
        assert maximum == numerateur(impaires, faces) == attendus[rayon - 1]
        if rayon == 7:
            # Témoin obtenu par le prototype avec une autre réduction des DAG.
            assert numerateur(profil(0x01088010, faces), faces) == maximum
        print(f"r={r} maximum={maximum}/20 table=0x{table:08x} "
              f"faces_impaires={impaires} tables_vues_à_{r}_portes={brutes}")
        if portes:
            print("  circuit", " ".join(portes))
        valeurs[rayon] = Fraction(maximum, 20)
    assert sorted(valeurs) == list(range(1, rayon_max + 1))
    return valeurs


def enveloppes(quatre, cinq):
    n = 49
    triples = comb(n, 3)
    prix_negatifs = []
    print("Prix par support au repère 49, parties négative puis positive.")
    for k in range(n + 1):
        facteur = min(Fraction(1), quatre.get(n - k + 4, 1), cinq.get(n - k + 5, 1))
        negatif = Fraction(comb(k, 3), triples) * facteur
        positif = 1 - Fraction(comb(n - k, 2) * k + comb(n - k, 3), triples)
        prix_negatifs.append(negatif)
        if 45 <= k:
            print(f"k={k} négatif={negatif} positif={positif}")
    pire = max(prix_negatifs)
    support = prix_negatifs.index(pire)
    attendu = Fraction(3795, 4606) if 7 in cinq else Fraction(345, 392)
    assert pire == attendu
    print(f"Maximum négatif sur les 50 supports = {pire} (k={support}, ≈ {float(pire):.12f}).")
    tous_codes = 5 * n * comb(n, 2)
    assert tous_codes == 288120
    print(f"Codage sur toute la couche, fraction intérieure ≥ 1/{tous_codes + 1}.")
    codes_non_alignes = 5 * (2 * comb(48, 2) + 47)
    codes_alignes = 5 * (49 * 48 - 47 * 46)
    codes_hauts = codes_alignes + codes_non_alignes
    positif = max(Fraction(391, 392), Fraction(codes_hauts, codes_hauts + 1))
    assert (codes_non_alignes, codes_alignes, codes_hauts) == (11515, 950, 12465)
    assert positif == Fraction(12465, 12466)
    print(f"Supports ≥48, codes au plus {codes_hauts}, extrémité positive {positif}.")
    if 7 in cinq:
        codes_46 = Fraction(5 * 47 * comb(46, 2), 3)
        autres = max(p for k, p in enumerate(prix_negatifs) if k != 46)
        corrige = max(autres, pire * codes_46 / (codes_46 + 1))
        assert codes_46 == 81075 and corrige == Fraction(6546375, 7945448)
        print(f"Support 46, codes au plus {codes_46}, prix des autres ≤ {autres}, "
              f"extrémité négative −{corrige}.")
        print(f"Intervalle arrondi vers l'extérieur [−{plafond_decimal(corrige)} ; "
              f"{plafond_decimal(positif)}].")


def exemple_calendrier():
    # c=1, bêta=1/4, n divisible par 4. N'utiliser cet exemple que comme
    # contrôle arithmétique de la borne théorique, sans échantillonner S_M.
    n, blocs = 256, 5
    m = (1 << (n // 4)) // n - n - 1
    largeur = (n + blocs - 1) // blocs
    dictionnaire = n + 2 * blocs * (1 << largeur)
    cubique = n + 2 * (comb(n, 2) + comb(n, 3))
    distance = max(0, (m - dictionnaire - cubique + blocs - 1) // blocs)
    deficit = Fraction(16 * distance, (1 << n) * comb(n, 3))
    assert 0 < deficit < 1
    print(f"Calendrier, c=1 β=1/4 n={n} M={m} blocs={blocs}. "
          f"Budget dictionnaire ≤ {dictionnaire}, cubique ≤ {cubique}.")
    print(f"Distance absolue aux cubiques ≥ {distance}. "
          f"Déficit moyen de module ≥ {deficit} (≈ {float(deficit):.12e}).")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--rayon", type=int, choices=(6, 7), default=7)
    options = cli.parse_args()
    quatre = verifier_quatre()
    cinq = verifier_cinq(options.rayon)
    enveloppes(quatre, cinq)
    exemple_calendrier()


if __name__ == "__main__":
    main()
