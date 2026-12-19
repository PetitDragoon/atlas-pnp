"""CYC-0015. Masses exactes à six variables et témoin de la symétrie à 52."""

from collections import Counter
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from math import comb

from certificats_gap_mcsp import Circuit, ET, XOR, joindre, tables_interieures
from partage_des_avantages import coefficient


def deux_portes(sources: set[int], premieres: set[int], masque: int) -> set[int]:
    tables = premieres.copy()
    for g in premieres:
        # Une seconde porte utile lit g. Les seize opérations couvrent les deux ordres.
        for x in sources | {g}:
            for a, b, c, d in product(range(2), repeat=4):
                tables.add((a * masque) ^ (b * g) ^ (c * x) ^ (d * (g & x)))
    return tables


def profil(f: Callable[[int], int], k: int) -> tuple[int, int]:
    z = sum(coefficient(f, (0, j+2)) << j for j in range(k))
    y = sum(coefficient(f, (0, 1, j+2)) << j for j in range(k))
    return z, y


def classe(z: int, y: int) -> tuple[int, int, int]:
    return y.bit_count(), (z & y).bit_count(), (z & ~y).bit_count()


def calibration(n: int, m: int, tables: set[int]) -> None:
    k = (n - 2) // 2
    K, A = 1 << k, len(tables)
    effectifs, h, H, marginale = Counter(), Counter(), Counter(), Counter()
    for t in tables:
        z, y = profil(lambda x: (t >> x) & 1, k)
        translatee = sum(((t >> (x ^ 2)) & 1) << x for x in range(1 << n))
        assert translatee in tables
        assert profil(lambda x: (translatee >> x) & 1, k) == (z ^ y, y)
        effectifs[z, y] += 1
        h[classe(z, y)] += 1
        H[y.bit_count()] += 1
        marginale[y] += 1
    d1 = 0
    print(f"n={n}, m={m}, k={k}, fonctions distinctes={A}")
    for s in range(k + 1):
        for u, v in product(range(s + 1), range(k - s + 1)):
            w = comb(s, u) * comb(k - s, v)
            d1 += abs(K * h[s, u, v] - w * H[s])
            print(f"  h({s},{u},{v})={h[s, u, v]}")
    d2 = sum(abs(K * H[s] - comb(k, s) * A) for s in range(k + 1))
    paires = list(product(range(K), repeat=2))
    for z, y in paires:
        s, u, v = classe(z, y)
        orbite = comb(k, s) * comb(s, u) * comb(k - s, v)
        assert orbite * effectifs[z, y] == h[s, u, v]
        assert effectifs[z, y] == effectifs[z ^ y, y]
    assert d1 == sum(abs(K * effectifs[z, y] - marginale[y]) for z, y in paires)
    assert d2 == sum(abs(K * marginale[y] - A) for y in range(K))
    tv1, tv2 = (Fraction(d, 2 * K * A) for d in (d1, d2))
    print(f"  D1={d1}, D2={d2}, TV1={tv1}, TV2={tv2}, somme={tv1+tv2}")
    print(f"  2(D1+D2)={2*(d1+d2)}, KA={K*A}, seuil respecté={2*(d1+d2)<=K*A}")


def point_admissible() -> None:
    n = 52
    m = (1 << (n // 4)) // n - n - 1
    k = (n - 2) // 2
    dag = Circuit(n)
    somme = joindre(dag, XOR, list(range(2, 2 + k)))
    sortie = dag.ajouter(ET, dag.ajouter(ET, 0, 1), somme)
    y = (1 << k) - 1
    assert m == 104 and len(dag.portes) == 26 <= m
    assert profil(lambda x: dag.evaluer(x, sortie), k) == (0, y)
    assert profil(lambda x: dag.evaluer(x ^ 2, sortie), k) == (y, y)
    print(f"c=1, β=1/4, n={n}, m={m}, k={k}. Témoin de {len(dag.portes)} portes.")
    print("Profils relus avant et après x₂ ↦ x₂+1 : (0²⁵,1²⁵) et (1²⁵,1²⁵).")


def loi_temoin() -> None:
    # Les lignes sont indexées par Y et les colonnes par Z.
    poids = [[2, 2, 2, 2] for _ in range(3)] + [[3, 1, 1, 3]]
    def permuter(x: int) -> int:
        return (x >> 1) | ((x & 1) << 1)
    for z, y in product(range(4), repeat=2):
        assert poids[y][z] == poids[y][z ^ y] == poids[permuter(y)][permuter(z)]
    assert all(sum(ligne) == 8 and min(ligne) > 0 for ligne in poids)
    ligne = poids[3]
    assert ligne[1] + ligne[3] == ligne[2] + ligne[3] == 4
    assert Fraction(ligne[3], sum(ligne)) == Fraction(3, 8)
    print("Loi abstraite à deux indices, Y uniforme : conditionnellement à Y=11,")
    print("les deux bits de Z sont équitables, et P(Z=11 | Y=11)=3/8.")


if __name__ == "__main__":
    n = 6
    sources, e1 = tables_interieures(n)
    e2 = deux_portes(sources, e1, (1 << (1 << n)) - 1)
    assert (len(e1), len(e2)) == (164, 2444)
    calibration(n, 1, e1)
    calibration(n, 2, e2)
    point_admissible()
    loi_temoin()
