"""CYC-0027. Classes par section, noyaux du passage et repères du calendrier."""

from collections import Counter
from fractions import Fraction
from itertools import product

from orientations_tailles_adjacentes import couts_quatre_entrees


def parite(table: int) -> int:
    return table.bit_count() % 2


def controle_classes(couts: dict[int, int]) -> set[int]:
    volume = sum(taille <= 4 for taille in couts.values())
    sphere = {f for f, taille in couts.items() if taille == 4}
    passages = []
    for point in range(8):
        masque = (1 << point) * 0x101
        passage = {f for f in sphere if couts.get(f ^ masque) == 5}
        signes = Counter(parite(f & 255) for f in passage)
        signes_haut = Counter(parite(f >> 8) for f in passage)
        assert signes == signes_haut == {0: 2896, 1: 1584}
        passages.append(passage)
    delta = sum((-1) ** parite(f & 255) for f in passages[7])
    print(f"n=M=4 V={volume} sphère={len(sphere)} mintermes={len(passages)} "
          f"P0,P1 sur chacune des deux sections=(2896,1584) delta={delta}")

    # Pour n=4 la classe R a pour octets (0,r), avec r = haut XOR bas.
    nombres, degres, signes_degres, signes_classes = Counter(), Counter(), Counter(), Counter()
    for r in range(256):
        internes, externes = set(), set()
        for u in range(256):
            f = u | ((u ^ r) << 8)
            if couts.get(f) == 4:
                internes.add(u)
            elif couts.get(f) == 5:
                externes.add(u)
        rho = (1 + (-1) ** parite(r)) // 2
        nombres[rho] += 1
        solde_classe = 0
        for u in internes:
            degre = sum((u ^ (1 << point)) in externes for point in range(8))
            degres[rho] += degre
            solde_classe += (-1) ** parite(u) * degre
        signes_degres[rho] += solde_classe
        signes_classes[rho, (solde_classe > 0) - (solde_classe < 0)] += 1
    total = sum(degres.values())
    assert total == sum(map(len, passages)) <= 8 * len(sphere) <= 8 * volume
    assert 8 * delta == sum(rho * signes_degres[rho] for rho in nombres)
    k = 1
    faible = sum(rho * signes_degres[rho] for rho in nombres if 48**2 * k * rho**2 <= 1)
    residu = sum(rho * signes_degres[rho] for rho in nombres if 48**2 * k * rho**2 > 1)
    assert faible**2 * 48**2 * k <= (8 * volume)**2
    assert faible + residu == 8 * delta
    for rho in sorted(nombres):
        effectifs = tuple(signes_classes[rho, s] for s in (-1, 0, 1))
        print(f"rho={rho} classes={nombres[rho]} somme_d={degres[rho]} "
              f"somme_C={signes_degres[rho]} somme_rho_C={rho*signes_degres[rho]} "
              f"classes_C_négatif_nul_positif={effectifs}")
    print(f"somme_d={total} 8*sphère={8*len(sphere)} 8*V={8*volume} "
          f"tau=1/48 contribution_faible/V={Fraction(faible, 8*volume)} "
          f"résidu/V={Fraction(residu, 8*volume)}")
    return passages[7]


def noyaux() -> tuple[set[int], set[int]]:
    famille_b, famille_c = set(), set()
    for epsilon, delta in product(range(2), repeat=2):
        table_b = 0
        tables_c = [0, 0, 0]
        for point in range(16):
            x, y, z, w = ((point >> j) & 1 for j in range(4))
            w ^= epsilon
            b = (x | y) & ((1 ^ z) | (w & (1 ^ x)))
            table_b |= (b ^ delta) << point
            for i, pivot in enumerate((x, y, z)):
                a = (x, y, z)[(i + 1) % 3] & (x, y, z)[(i + 2) % 3]
                exactement_un = int(a + (1 ^ pivot) + w == 1)
                c = exactement_un ^ (a & pivot)
                tables_c[i] |= (c ^ delta) << point
        famille_b.add(table_b)
        famille_c.update(tables_c)
    return famille_b, famille_c


def monomes(table: int) -> frozenset[int]:
    """Forme normale algébrique d’une table sur quatre entrées."""
    valeurs = [(table >> j) & 1 for j in range(16)]
    for bit in (1, 2, 4, 8):
        for j in range(16):
            if j & bit:
                valeurs[j] ^= valeurs[j ^ bit]
    return frozenset(j for j, present in enumerate(valeurs) if present)


def prolonger(table: int, j: int, n: int) -> frozenset[int]:
    """Remplace x₄ par l’entrée d’indice j (origine zéro) et ajoute la parité."""
    termes = {(m & 7) | ((1 << j) if m & 8 else 0) for m in monomes(table)}
    termes.update(1 << i for i in range(3, n) if i != j)
    return frozenset(termes)


def appartient_ouverture(termes: frozenset[int], n: int, passage: set[int]) -> bool:
    """Reconnaît un noyau à quatre entrées plus les blocs d’une partition."""
    libres = ((1 << n) - 1) ^ 15
    couverts = 0
    for m in termes:
        if m & libres:
            if m & 15 or m & couverts:
                return False
            couverts |= m
    noyau = {m for m in termes if m <= 15}
    table = sum((sum((point & m) == m for m in noyau) % 2) << point
                for point in range(16))
    return couverts == libres and table in passage


def controle_noyaux(passage: set[int]) -> None:
    famille_b, famille_c = noyaux()
    assert len(famille_b) == 4 and len(famille_c) == 12
    assert famille_b.isdisjoint(famille_c)
    assert famille_b | famille_c <= passage
    for nom, noyau in (("B", famille_b), ("C", famille_c)):
        assert all(parite(f) == 1 for f in noyau)
        print(f"n=4 famille={nom} noyaux_4_5=" + ",".join(f"{f:04x}" for f in sorted(noyau)))
    for n in (4, 49):
        vus = set()
        for nom, noyau in (("B", famille_b), ("C", famille_c)):
            signes, communs = Counter(), Counter()
            for j, table in product(range(3, n), noyau):
                termes = prolonger(table, j, n)
                assert termes not in vus
                vus.add(termes)
                bit = int(7 in termes)
                signes[bit] += 1
                commun = appartient_ouverture(termes, n, passage)
                assert commun == (j == 3)
                if commun:
                    communs[bit] += 1
            assert signes[0] == signes[1] and communs[0] == communs[1]
            print(f"n={n} famille={nom} plus={signes[0]} moins={signes[1]} "
                  f"dans_ouverture_par_signe={communs[0]} "
                  f"hors_ouverture_par_signe={signes[0]-communs[0]}")


def sections_a(couts: dict[int, int]) -> None:
    # Fixer à zéro les entrées après x₄ laisse une fonction unaire h(x₄).
    tables = set()
    for paire, h in product((3, 5, 6), range(4)):
        p = sum(((t & paire) == paire) << t for t in range(16))
        section = sum(((h >> (t >> 3)) & 1) << t for t in range(16))
        tables.update((section ^ p, p & section, 65535 ^ (p & section)))
    maximum = max(couts[f] for f in tables)
    assert maximum == 2
    print(f"sections_à_4_entrées_de_A={len(tables)} coût_maximum={maximum} "
          "intersection_A_ouverture=0")


def controle_reperes() -> None:
    for n, budget in ((49, 49), (52, 104)):
        q = budget + n + 1
        assert (q * n)**4 <= 2**n < ((q + 1) * n)**4
        r, m, k = budget - 2, (n - 3) // 2, (n - 2) // 2
        fils = m + r + 2
        majorant = (r + 1) * fils * (16 * fils**2)**r
        exposant = majorant.bit_length()
        assert exposant < 2**m
        # Au premier dépassement de r, l’étape précédente a un coût u ≥ r-m+1.
        assert r - m + 1 >= 2 and n - 3 - m >= m - 1
        gauche, droite = 216**2 * k, (n * (n - 1))**2
        assert gauche <= droite
        print(f"n={n} M={budget} q={q} r=M-2={r} m={m} "
              f"majorant_descriptions<2^{exposant} log2_nombre_tables={2**m} "
              f"u_min={r-m+1} remplissage_max={m-1} variables_libres={n-3-m} "
              f"9/[n(n-1)]={Fraction(9,n*(n-1))} test_carré={gauche}<={droite}")


def main() -> None:
    couts = couts_quatre_entrees()
    passage = controle_classes(couts)
    controle_noyaux(passage)
    sections_a(couts)
    controle_reperes()


if __name__ == "__main__":
    main()
