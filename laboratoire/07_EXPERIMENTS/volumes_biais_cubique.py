"""CYC-0022. Volumes et contributions signées à deux longueurs du calendrier."""

from hashlib import shake_256
from math import comb, prod


def calendrier(n: int) -> int:
    """Budget exact pour c=1, bêta=1/4, sur les multiples de quatre."""
    assert n % 4 == 0
    return (1 << (n // 4)) // n - n - 1


def descriptions_brutes(n: int, rayon: int) -> int:
    fils = n + rayon + 2
    return fils * (16 * fils**2) ** rayon


def descriptions_normalisees(n: int, rayon: int) -> int:
    # Chaque fil porte un bit de polarité virtuel, absorbé par la porte aval.
    # Les tables constantes et unaires se réduisent alors à un fil avec signe.
    # Les cinq tables essentielles restantes valent toutes zéro en (0,0).
    types = sum(
        1 for t in range(16)
        if t & 1 == 0 and (t ^ (t >> 1)) & 5 and (t ^ (t >> 2)) & 3
    )
    assert types == 5
    choix_sortie = 2 * (1 + n + rayon)
    return choix_sortie * prod(types * comb(n + i, 2) for i in range(rayon))


def comparer_a_52() -> None:
    n, m = 52, calendrier(52)
    assert m == 104
    fonds = 104 * sum(comb(1275, r) for r in range(27))
    paires = (1 << 49) * 4 * prod(range(1, 50, 2)) * fonds
    membres = 2 * paires
    assert membres > 1 << 343
    print(f"n={n} m={m} minorant_membres_appariés={membres}")
    for nom, compteur in (("brut", descriptions_brutes),
                          ("normalisé", descriptions_normalisees)):
        petit, grand = compteur(n, 12), compteur(n, m)
        # Exposants dyadiques les plus serrés pour ces deux quotients de bornes.
        exposant_petit = ((membres - 1) // petit).bit_length() - 1
        exposant_couverture = (grand // membres).bit_length()
        assert petit << exposant_petit < membres <= petit << (exposant_petit + 1)
        assert membres << (exposant_couverture - 1) <= grand < membres << exposant_couverture
        assert exposant_petit >= 143 and exposant_couverture <= 1600
        print(f"comptage={nom} majorant_V12={petit} V104<2^{grand.bit_length()} "
              f"V12/V104<2^-{exposant_petit} couverture>2^-{exposant_couverture}")


def selectionner(fils: list[int], commandes: list[int]) -> int:
    for bit in commandes:
        fils = [(gauche & ~bit) | (droite & bit)
                for gauche, droite in zip(fils[::2], fils[1::2])]
    assert len(fils) == 1
    return fils[0]


def verifier_table(a: int, b: int) -> int:
    # Évaluation simultanée sur les affectations des deux blocs actifs.
    nb_bits = 1 << (a + b)
    un = (1 << nb_bits) - 1
    variables = []
    for j in range(a + b):
        bloc = 1 << j
        variables.append(sum(((1 << bloc) - 1) << i
                             for i in range(bloc, nb_bits, 2 * bloc)))
    largeur = 1 << a
    dictionnaire = [
        selectionner([un if (t >> j) & 1 else 0 for j in range(largeur)], variables[:a])
        for t in range(1 << largeur)
    ]
    assert nb_bits % 8 == 0
    temoin = int.from_bytes(shake_256(b"CYC-0022").digest(nb_bits // 8), "little")
    indices = [(temoin >> (i * largeur)) & ((1 << largeur) - 1) for i in range(1 << b)]
    assert len(set(indices)) == len(dictionnaire)
    assert selectionner([dictionnaire[i] for i in indices], variables[a:]) == temoin
    return nb_bits


def comparer_a_80() -> None:
    n, m = 80, calendrier(80)
    petit = m // 512
    a = ((m.bit_length() - 1) // 2).bit_length() - 1
    b = (m // 6).bit_length() - 1
    assert m == 13026 and a + b <= n
    cout_dictionnaire = (1 << (1 << a)) * 3 * ((1 << a) - 1)
    cout_arbre = 3 * ((1 << b) - 1)
    assert 2 * max(cout_dictionnaire, cout_arbre) <= m
    h = verifier_table(a, b)
    brut = descriptions_brutes(n, petit)
    borne = descriptions_normalisees(n, petit)
    # Comparaisons exactes des estimations logarithmiques du rapport A.
    puissance = m**m
    assert (1 << (48 * h)) > puissance >= brut**128
    exposant = h - borne.bit_length()
    assert borne << exposant < 1 << h <= borne << (exposant + 1)
    print(f"n={n} m={m} petit_rayon={petit} a={a} b={b} "
          f"coût_dictionnaire={cout_dictionnaire} coût_arbre={cout_arbre} "
          f"bits_vérifiés={h} V{m}>=2^{h} V{petit}/V{m}<2^-{exposant}")
    print(f"n={n} vérifications_entières 2^(48*{h}) > {m}^{m} >= "
          f"(majorant_brut_V{petit})^128")


def compensation(n: int, s: int) -> None:
    # Q et e_3+Q portent sur les s premières entrées. Le coefficient de
    # x1*x2*x4 dans R distingue les deux familles à partir de s=4.
    assert 4 <= s <= n
    m = calendrier(n)
    budget = 2 * comb(s, 2) + 6 * s + 2
    assert budget + 3 <= m
    dimension = 1 + s + comb(s, 2)
    dimension_noyau = 1 + 3 + comb(3, 2)
    assert dimension_noyau == 7
    classes_par_signe = dimension - dimension_noyau
    population = dimension + 1
    print(f"n={n} m={m} variables_actives={s} budget_suffisant={budget} "
          f"classes_par_signe=2^{classes_par_signe} membres_par_classe=128 "
          f"population=2^{population} somme_signée=0 somme_absolue=2^{population} "
          f"budget_avec_partenaire={budget + 3} membres_des_classes_dans_E=2^{population + 1}")


if __name__ == "__main__":
    comparer_a_52()
    comparer_a_80()
    compensation(52, 7)
    compensation(80, 80)
