"""CYC-0011. Contrôles finis des témoins à la même longueur et des tests projetés."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from certificats_gap_mcsp import Circuit, ET, OU, XNOR, XOR, joindre, rang, tables_interieures
from distinction_gap_mcsp import tables_deux_portes
from quotient_tables_masquees import NOR, pivots_et_syndrome


def controles_calibration() -> None:
    dag = Circuit(4)
    deux = dag.ajouter(ET, 0, 1)
    autre = dag.ajouter(ET, 2, dag.ajouter(OU, 0, 1))
    fil_b = dag.ajouter(NOR, deux, autre)
    parite = Circuit(4)
    fil_r = parite.ajouter(XNOR, joindre(parite, XOR, [0, 1, 2]), 3)
    assert (len(dag.portes), len(parite.portes)) == (4, 3)
    sources, e1 = tables_interieures(3)
    translations = [s for s in range(16) if s.bit_count() % 2 == 0]
    for m, base in [(1, e1), (2, tables_deux_portes(sources, e1))]:
        masses = Counter(pivots_et_syndrome(t)[1] for t in base)
        nu = [Fraction(masses[s], len(base)) for s in range(16)]
        eta = [sum(nu[s ^ h] for h in translations)/8 for s in range(16)]
        u = [Fraction(1, 16)]*16
        avantages = []
        for a, b, test, fil in [(nu, eta, dag, fil_b), (eta, u, parite, fil_r)]:
            delta = sum((a[s]-b[s])*test.evaluer(s, fil) for s in range(16))
            assert delta == sum(abs(x-y) for x, y in zip(a, b))/2
            avantages.append(delta)
        print(f"n=3, m={m}, 4 et 3 portes : B={avantages[0]}, R={avantages[1]}.")
    p = comb(44, 2)
    r = 2**44-45
    assert p == 946 and 8*2**p > 9550 and 3*p <= 44*2**44
    assert 22*2**44 + r-p-1 <= 44*2**44
    print("n=44, m=1 : B=1-947/2^946, R=1-2^(946-r), r=2^44-45.")


def coefficient(f, indices: tuple[int, ...]) -> int:
    support = sum(1 << i for i in indices)
    x = support
    bit = 0
    while True:
        bit ^= f(x)
        if x == 0:
            return bit
        x = (x - 1) & support


def rang_par_insertion(lignes: list[int], largeur: int) -> int:
    """État de l'élimination décrite dans le rapport C, un pivot par colonne."""
    base = [0] * largeur
    for v in lignes:
        for i in range(largeur):
            if v >> i & 1:
                if base[i] == 0:
                    base[i] = v
                v ^= base[i]
    return sum(ligne != 0 for ligne in base)


def effectif_rang(cote: int, h: int) -> int:
    numerateur = denominateur = 1
    for j in range(h):
        numerateur *= (2**cote - 2**j)**2
        denominateur *= 2**h - 2**j
    resultat, reste = divmod(numerateur, denominateur)
    assert reste == 0
    return resultat


def controle_rangs() -> None:
    for d in range(1, 5):
        repartition = [0] * (d + 1)
        for lignes in product(range(1 << d), repeat=d):
            h = rang_par_insertion(list(lignes), d)
            assert h == rang(list(lignes))
            repartition[h] += 1
        assert repartition == [effectif_rang(d, h) for h in range(d + 1)]
    assert sum(effectif_rang(32, h) for h in range(33)) == 2**1024
    print("Rangs : toutes les matrices binaires carrées de côté 1 à 4, "
          "formule normalisée au côté 32.")


def famille_mixte(n: int, z: int, y: int) -> tuple[Circuit, int]:
    k = (n - 2) // 2
    dag = Circuit(n)

    def lineaire(bits: int) -> int:
        fils = [i + 2 for i in range(k) if bits >> i & 1]
        return joindre(dag, XOR, fils) if fils else n

    a, b = lineaire(z), lineaire(y)
    croix = dag.ajouter(ET, 1, b)
    return dag, dag.ajouter(ET, 0, dag.ajouter(XOR, a, croix))


def controle_projection() -> None:
    for n in (4, 6, 8, 52):
        k = (n - 2) // 2
        maxi = (1 << k) - 1
        alternant = sum(1 << i for i in range(0, k, 2))
        profils = (product(range(1 << k), repeat=2) if n < 52
                   else product((0, maxi, alternant, maxi ^ alternant), repeat=2))
        nombre = 0
        for z, y in profils:
            dag, fil = famille_mixte(n, z, y)
            assert len(dag.portes) <= 2*k + 1 <= n
            def evaluer(x):
                return dag.evaluer(x, fil)
            for j in range(k):
                assert coefficient(evaluer, (0, j + 2)) == (z >> j & 1)
                assert coefficient(evaluer, (0, 1, j + 2)) == (y >> j & 1)
            nombre += 1
        assert 3*k + 2*k*2**(2*k) <= n*2**n
        print(f"Projection : n={n}, profils construits et relus={nombre}, "
              f"bits du profil={2*k}, coût intérieur ≤{2*k+1}.")


def controle_lignes() -> None:
    # Deux feuilles exclusives suivies d'une fonction arbitraire de leur sortie
    # et de deux autres variables. Toutes les tables des deux portes abstraites.
    for g, h in product(range(16), range(256)):
        def f(x):
            b = (g >> (x & 3)) & 1
            return (h >> (b | ((x >> 2) << 1))) & 1
        for s in ((2,), (3,), (2, 3)):
            w = coefficient(lambda x: ((h >> ((x >> 2) << 1)) ^
                                       (h >> (1 | ((x >> 2) << 1)))) & 1, s)
            assert coefficient(f, (0, *s)) == ((g ^ (g >> 1)) & 1) * w
            assert coefficient(f, (1, *s)) == ((g ^ (g >> 2)) & 1) * w
    print("Feuilles exclusives : 4 096 compositions et coefficients de degrés 2 et 3.")


def controle_49() -> None:
    n = 49
    # Comparaisons entières équivalentes aux deux planchers, beta=1/4.
    assert (99*n)**4 <= 2**n < (100*n)**4
    assert 4870**4 <= 2**n < 4871**4
    assert 99-n-1 == n
    budget = n*2**n
    p = comb(n, 2)
    s = n * comb(n-1, 2)
    taille_b = 138*s - 1
    u_b = Fraction(n*(1+48+comb(48, 2)), 2**48) + Fraction(p*48, 2**47)
    assert taille_b == 7_627_535 < budget and u_b < Fraction(1, 10**9)

    blocs = sum(comb(n, j) for j in range(5, 9))
    adresses = 49*64*8 + blocs*32**2
    assert blocs == 552_769_350 and adresses < 2**40
    assert min(2**(n-s) - (n-s+1) - adresses for s in range(5, 9)) >= 32
    assert sum(effectif_rang(32, j) for j in range(15)) <= 2**(1024-128)
    # 32² étapes, puis seuil unaire. Agrégation et test des cubes inclus.
    assert 32**2*(1+4*32)+3000 < 2**18
    assert blocs*(2**18+1) + n*(8*64+1) < 2**49 < budget
    u_r = Fraction(n,2**64) + Fraction(2**30,2**128)
    assert u_r < Fraction(1, 10**17)

    triples = n*(n-1)*(n-2)
    contraintes = comb(n-3, 2)
    taille_cubique = 3*comb(n, 3) + 3*triples*contraintes-1
    u_cubique = Fraction(2*triples, 2**contraintes)
    assert taille_cubique < budget and u_cubique < Fraction(1, 2**1017)
    print(f"n=49 : b=4870, a=99, m=49, budget={budget}.")
    print(f"Test B : {taille_b} portes ; probabilité sous eta ≤{u_b}.")
    print(f"Test R par rang : {blocs} blocs, {adresses} adresses réservées ; "
          f"probabilité sous U ≤49/2^64+2^-98.")
    print(f"Test R cubique : {taille_cubique} portes, "
          f"probabilité sous U ≤{2*triples}/2^{contraintes}.")


if __name__ == "__main__":
    controles_calibration()
    controle_lignes()
    controle_rangs()
    controle_projection()
    controle_49()
