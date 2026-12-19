"""CYC-0022. Paires de la boule à quatre entrées et minorant au premier témoin à 52."""

from collections import Counter
from fractions import Fraction
from math import comb, prod

from classes_additives_profils import etages


def mesurer(n: int, budget_maximum: int) -> None:
    k = (n - 2) // 2
    monome = sum(1 << x for x in range(1 << n) if (x & 7) == 7)
    for m, fonctions in etages(n, budget_maximum):
        effectifs = Counter()
        for table in fonctions:
            bit = (table & 255).bit_count() % 2
            partenaire = table ^ monome
            assert (partenaire & 255).bit_count() % 2 == 1 - bit
            effectifs[bit, partenaire in fonctions] += 1
        paires = effectifs[0, True]
        assert paires == effectifs[1, True]
        dehors_zero, dehors_un = effectifs[0, False], effectifs[1, False]
        total = len(fonctions)
        ecart = dehors_zero - dehors_un
        assert total == 2 * paires + dehors_zero + dehors_un
        frequence = Fraction(paires + dehors_un, total)
        assert abs(frequence - Fraction(1, 2)) == Fraction(abs(ecart), 2 * total)
        if (n, m) == (4, 4):
            assert (paires + dehors_zero, paires + dehors_un) == (8360, 5264)
        print(
            f"n={n}, m={m}, total={total}, paires={paires}, "
            f"hors_paire_0={dehors_zero}, hors_paire_1={dehors_un}, "
            f"écart_signé={ecart}, fréquence_1={frequence}, "
            f"seuil_signé={16 * k * ecart**2 <= total**2}, "
            f"critère_par_taille={16 * k * (dehors_zero + dehors_un)**2 <= total**2}"
        )


if __name__ == "__main__":
    mesurer(4, 4)
    # Un représentant par paire a son premier bit cubique fixé à zéro.
    fonds = 104 * sum(comb(1275, r) for r in range(27))
    par_mot = 4 * prod(range(1, 50, 2)) * fonds
    paires = 2**49 * par_mot
    assert 2**342 < paires < 2**343
    print(f"n=52, m=104, minorant_paires_couplages={paires}, "
          f"plancher_log2={paires.bit_length() - 1}")
