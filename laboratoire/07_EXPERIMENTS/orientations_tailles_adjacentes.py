"""CYC-0027. Coûts exacts de deux tables voisines et transfert à 49 entrées."""

from collections import Counter
from itertools import combinations
from math import comb, factorial

from certificats_gap_mcsp import tables_interieures
from classes_additives_profils import etages


def portes(x: int, y: int) -> tuple[int, ...]:
    """Cinq tables essentielles normalisées sur des fils nuls en zéro."""
    return x & y, x & ~y, y & ~x, x | y, x ^ y


def couts_quatre_entrees() -> dict[int, int]:
    sources, _ = tables_interieures(4)
    plein = 0xFFFF
    entrees = sources - {0, plein}
    couts = dict.fromkeys(sources, 0)
    for f in entrees:
        couts[plein ^ f] = 1
    etats = {()}
    dernieres_paires = set()
    for profondeur in range(1, 5):
        suivants = set()
        for etat in etats:
            fils = entrees.union(etat)
            nouveaux = set()
            for x, y in combinations(sorted(fils), 2):
                nouveaux.update(portes(x, y))
            for u in nouveaux - fils - {0}:
                couts.setdefault(u, profondeur)
                couts.setdefault(plein ^ u, profondeur)
                if profondeur < 4:
                    suivants.add(tuple(sorted((*etat, u))))
                else:
                    # Un résultat de coût minimal cinq doit lire le quatrième fil.
                    for v in fils:
                        dernieres_paires.add((min(u, v), max(u, v)))
        etats = suivants
    for u, v in dernieres_paires:
        for f in portes(u, v):
            couts.setdefault(f, 5)
            couts.setdefault(plein ^ f, 5)
    return couts


def partitions(n: int) -> int:
    """Nombre de partitions d’un ensemble étiqueté, y compris la partition vide."""
    bell = [1]
    for h in range(n):
        bell.append(sum(comb(h, j) * bell[j] for j in range(h + 1)))
    return bell[-1]


def controle_restriction(couts: dict[int, int]) -> None:
    sources, _ = tables_interieures(3)
    trois = dict.fromkeys(sources, 0)
    for m, boule in etages(3, 4):
        for table in boule:
            trois.setdefault(table, m)
    assert len(trois) == 256
    # Vérification de s(f ⊕ x₄)=s(f)+1 sur des noyaux non littéraux.
    for f, taille in trois.items():
        if taille >= 2:
            prolonge = f | ((f ^ 255) << 8)
            assert couts[prolonge] == taille + 1
    print(f"extensions_par_XOR_vérifiées={sum(s >= 2 for s in trois.values())}")


def main() -> None:
    couts = couts_quatre_entrees()
    controle_restriction(couts)
    volumes = [sum(c <= r for c in couts.values()) for r in (3, 4, 5)]
    assert volumes[:2] == [3000, 13624]
    print(f"n=4 volumes_r3_r4_r5={volumes}")
    par_signe = Counter()
    par_orbite = Counter()
    temoins = {}
    for f, taille in sorted(couts.items()):
        partenaire = f ^ 0x8080
        if taille == 4 and couts.get(partenaire) == 5:
            bit = (f & 255).bit_count() % 2
            par_signe[bit] += 1
            # Le coefficient quartique est le changement du bit cubique sous x₄ ↦ x₄ ⊕ 1.
            quartique = f.bit_count() % 2
            par_orbite[quartique, bit] += 1
            temoins.setdefault(bit, (f, partenaire))
    for bit in (0, 1):
        f, partenaire = temoins[bit]
        print(f"bit={bit} paires_4_5={par_signe[bit]} "
              f"témoin=0x{f:04x} partenaire=0x{partenaire:04x}")
    assert par_orbite[1, 0] == par_orbite[1, 1]
    for quartique in (0, 1):
        print(f"coefficient_quartique={quartique} "
              f"plus={par_orbite[quartique, 0]} moins={par_orbite[quartique, 1]}")

    # À c=1, β=1/4, encadrement entier de 2^(49/4)/49 entre 99 et 100.
    assert (99 * 49) ** 4 <= 2**49 < (100 * 49) ** 4
    multiplicite = partitions(45)
    solde = (par_signe[0] - par_signe[1]) * multiplicite
    volume_minore = factorial(49) // 2
    assert 0 < (solde << 60) < volume_minore
    assert (solde << 61) >= volume_minore
    print(f"n=49 M=49 partitions={multiplicite} plus={par_signe[0] * multiplicite} "
          f"moins={par_signe[1] * multiplicite} solde={solde}")
    print(f"minorant_V49={volume_minore} contribution_du_secteur_sur_V49<2^-60")


if __name__ == "__main__":
    main()
