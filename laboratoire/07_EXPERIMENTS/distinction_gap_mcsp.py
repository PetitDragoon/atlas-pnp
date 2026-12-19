"""Contrôles de la loi masquée de CYC-0009 à n=3, par comptage exact."""

from collections import Counter
from fractions import Fraction
from itertools import product

from certificats_gap_mcsp import (
    Circuit, OU, XOR, joindre, table_affine, tables_interieures, valeur,
)


def tables_deux_portes(sources: set[int], une_porte: set[int]) -> set[int]:
    tables = set(une_porte)
    for premiere in une_porte:
        fils = sources | {premiere}
        for f, u, v in product(range(16), fils, fils):
            t = sum(valeur(f, (u >> j) & 1, (v >> j) & 1) << j for j in range(8))
            tables.add(t)
    return tables


def tests() -> list[tuple[str, Circuit, int]]:
    parite = Circuit(8)
    sortie = joindre(parite, XOR, list(range(8)))
    partage = Circuit(8)
    p = joindre(partage, XOR, list(range(4)))
    q = joindre(partage, XOR, list(range(4, 8)))
    different = partage.ajouter(XOR, p, q)
    # Deux consommateurs du même fil p, une seule construction de p.
    disjonction = partage.ajouter(OU, p, different)
    return [("parité entière", parite, sortie), ("DAG partagé", partage, disjonction)]


def experience() -> None:
    sources, faciles = tables_interieures(3)
    masques = {table_affine(d, l) for d, l in product(range(2), range(8))}
    assert len(masques) == 16
    for m, base in [(1, faciles), (2, tables_deux_portes(sources, faciles))]:
        poids = Counter(f ^ h for f in base for h in masques)
        tirages = 16 * len(base)
        assert sum(poids.values()) == tirages
        print(f"n=3, m={m}, tables distinctes={len(base)}, tirages={tirages}, "
              f"support masqué={len(poids)}")
        exces = {t for t in range(256) if 256 * poids[t] > tirages}
        variation = Fraction(sum(poids[t] for t in exces), tirages) - Fraction(len(exces), 256)
        print(f"  Avantage maximal sans limite de taille : {variation}")
        for nom, dag, sortie in tests():
            accepte = {t for t in range(256) if dag.evaluer(t, sortie)}
            favorables = sum(poids[t] for t in accepte)
            p = Fraction(favorables, tirages)
            uniforme = Fraction(len(accepte), 256)
            print(f"  {nom}, {len(dag.portes)} portes : {favorables}/{tirages} "
                  f"contre {len(accepte)}/256, avantage={abs(p - uniforme)}")

        maximum = Fraction(0)
        for indices in range(1, 256):
            adresse_xor = 0
            for j in range(8):
                if indices >> j & 1:
                    adresse_xor ^= j
            def signe(t: int) -> int:
                return 1 - 2 * ((indices & t).bit_count() % 2)
            biais = Fraction(sum(w * signe(t) for t, w in poids.items()), tirages)
            avant_masque = Fraction(sum(signe(t) for t in base), len(base))
            survit = indices.bit_count() % 2 == 0 and adresse_xor == 0
            assert biais == (avant_masque if survit else 0)
            maximum = max(maximum, abs(biais) / 2)
        print(f"  Avantage maximal parmi les 255 parités non vides : {maximum}")


if __name__ == "__main__":
    experience()
