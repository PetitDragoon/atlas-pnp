"""Contrôles de l’ouverture de CYC-0011, en arithmétique exacte."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from certificats_gap_mcsp import Circuit, ET, OU, XOR, joindre, tables_interieures
from distinction_gap_mcsp import tables_deux_portes
from quotient_tables_masquees import NOR, pivots_et_syndrome


def temoins() -> tuple[Circuit, int, Circuit, int]:
    # Les quatre entrées sont les résidus aux adresses 3, 5, 6 et 7.
    premier = Circuit(4)
    cubique = joindre(premier, XOR, [0, 1, 2, 3])
    deux = premier.ajouter(ET, 0, 1)
    un = premier.ajouter(OU, 0, 1)
    autre_paire = premier.ajouter(ET, un, 2)
    majorite = premier.ajouter(OU, deux, autre_paire)
    sortie = premier.ajouter(NOR, cubique, majorite)
    second = Circuit(4)
    impair = joindre(second, XOR, [0, 1, 2, 3])
    return premier, sortie, second, impair


def ecart(p: list[Fraction], q: list[Fraction], circuit: Circuit, fil: int) -> Fraction:
    variation = sum(abs(a - b) for a, b in zip(p, q)) / 2
    signe = sum((a - b) * circuit.evaluer(s, fil) for s, (a, b) in enumerate(zip(p, q)))
    assert abs(signe) == variation
    return abs(signe)


def controles_trois_variables() -> None:
    sources, e1 = tables_interieures(3)
    e2 = tables_deux_portes(sources, e1)
    premier, sortie, second, impair = temoins()
    assert (len(premier.portes), len(second.portes)) == (8, 3)
    # Chaque coefficient quadratique vaut un bit aux adresses de poids deux.
    # À l’adresse 7, le masque est le XOR des trois coefficients.
    masques = [q | ((q.bit_count() % 2) << 3) for q in range(8)]
    uniforme = [Fraction(1, 16)] * 16
    for m, base in [(1, e1), (2, e2)]:
        effectifs = Counter(pivots_et_syndrome(f)[1] for f in base)
        nu = [Fraction(effectifs[s], len(base)) for s in range(16)]
        eta = [sum(nu[s ^ h] for h in masques) / 8 for s in range(16)]
        assert sum(nu) == sum(eta) == 1
        b = ecart(nu, eta, premier, sortie)
        r = ecart(eta, uniforme, second, impair)
        direct = ecart(nu, uniforme, premier, sortie)
        for nom, p, q, dag, fil in [('B', nu, eta, premier, sortie),
                                     ('R', eta, uniforme, second, impair)]:
            acceptes = [s for s in range(16) if dag.evaluer(s, fil)]
            print(f"  {nom}: {len(dag.portes)} portes, "
                  f"{sum(p[s] for s in acceptes)} contre {sum(q[s] for s in acceptes)}")
        print(f"n=3 m={m}: |E_m|={len(base)}, B={b}, R={r}, somme={b+r}, direct={direct}")


def table_de_points(n: int, adresses: list[int]) -> tuple[Circuit, int]:
    """Calcule la disjonction des indicatrices des adresses listées."""
    circuit = Circuit(n)
    indicatrices = []
    for x in adresses:
        # Étiquette B₂ acceptant la seule paire des deux premiers bits de x.
        paire = 2 * (x & 1) + ((x >> 1) & 1)
        fil = circuit.ajouter(1 << paire, 0, 1)
        for i in range(2, n):
            bit = (x >> i) & 1
            fil = circuit.ajouter(1 << (2 + bit), fil, i)
        indicatrices.append(fil)
    sortie = joindre(circuit, OU, indicatrices) if indicatrices else n
    return circuit, sortie


def controles_parametres(n: int) -> None:
    # c=1, beta=1/4, exposant entier aux longueurs choisies.
    assert n % 4 == 0
    b = 1 << (n // 4)
    a = b // n
    m = a - n - 1
    print(f"n={n}: a={a}, b={b}, m={m}, m>=n: {m >= n}")
    if m < n:
        return
    # Sur une adresse de poids deux, le seul monôme quadratique non nul
    # a exactement ce support. La sous-matrice d'évaluation est l'identité.
    paires = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    assert len(set(paires)) == comb(n, 2)
    assert all(x.bit_count() == 2 for x in paires)
    print(f"n={n}: {len(paires)} coordonnées de poids deux uniformes conjointement sous eta")
    k = min(m // n, len(paires))
    observees = paires[:k]
    pivots = [0] + [1 << i for i in range(n)]
    for selection in ([], observees[::2], observees):
        dag, fil = table_de_points(n, selection)
        assert len(dag.portes) == max(0, len(selection) * n - 1) <= m
        assert all(dag.evaluer(x, fil) == (x in selection) for x in pivots + observees)
    print(f"n={n}: {k} adresses, profils nul, alterné et plein vérifiés, "
          f"au plus {n * k - 1} portes")


if __name__ == "__main__":
    controles_trois_variables()
    for longueur in (44, 64):
        controles_parametres(longueur)
