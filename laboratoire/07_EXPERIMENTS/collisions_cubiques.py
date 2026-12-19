"""CYC-0017. Collisions cubiques, biais par ordre et témoins sur le calendrier."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from certificats_gap_mcsp import Circuit, ET, XOR, joindre, tables_interieures
from classes_additives_profils import correction, etages
from masses_profils_mixtes import deux_portes, profil


def binom(n: int, j: int) -> int:
    return comb(n, j) if 0 <= j <= n else 0


def compter_par_poids(ell: int, k: int, poids: Counter) -> tuple[Fraction, list[Fraction]]:
    """La probabilité par profil de poids s est calculée avant de prendre son carré."""
    total = sum(poids.values())
    par_profil = [
        sum(Fraction(v * binom(ell - k, j - s), total * comb(ell, j))
            for j, v in poids.items())
        for s in range(k + 1)
    ]
    assert sum(comb(k, s) * p for s, p in enumerate(par_profil)) == 1
    collision = sum(comb(k, s) * p * p for s, p in enumerate(par_profil))
    biais = []
    for r in range(k + 1):
        numerateur = sum(v * sum((-1)**j * binom(t, j) * binom(ell - t, r - j)
                                 for j in range(r + 1))
                         for t, v in poids.items())
        biais.append(Fraction(numerateur, total * comb(ell, r)))
    exces = (1 << k) * collision - 1
    assert exces == sum(comb(k, r) * biais[r]**2 for r in range(1, k + 1))
    return exces, biais


def verifier_boule(n: int, m: int, tables: set[int]) -> None:
    ell = n - 2
    k = ell // 2
    masque = (1 << k) - 1
    etiquettes, poids = Counter(), Counter()
    for t in tables:
        _, complet = profil(lambda x: (t >> x) & 1, ell)
        poids[complet.bit_count()] += 1
        etiquettes[complet & masque] += 1
    a = len(tables)
    paires = sum(effectif**2 for effectif in etiquettes.values())
    excess_direct = Fraction((1 << k) * paires, a*a) - 1
    exces, biais = compter_par_poids(ell, k, poids)
    assert exces == excess_direct
    for r in range(k + 1):
        for indices in combinations(range(k), r):
            caractere = sum(1 << i for i in indices)
            signe = sum(v * (-1)**((y & caractere).bit_count()) for y, v in etiquettes.items())
            assert Fraction(signe, a) == biais[r]
    if (n, m) == (4, 4):
        assert a == 13624 and [etiquettes[i] for i in (0, 1)] == [8360, 5264]
        assert exces == Fraction(149769, 2900209) < Fraction(1, 16)
    print(f"E entier, n={n}, m={m}, A={a}, poids J={dict(sorted(poids.items()))}, "
          f"paires ordonnées en collision={paires}, X={exces}, seuil={16*exces<=1}.")


def verification_equilibree(n: int) -> None:
    ell, k = n-2, (n-2)//2
    couches = {ell//2, (ell+1)//2}
    poids = Counter({j: comb(ell, j) for j in couches})
    exces, biais = compter_par_poids(ell, k, poids)
    niveau_deux = comb(k, 2) * biais[2]**2
    assert biais[1] == 0 and biais[2] == -Fraction(1, ell if ell % 2 else ell-1)
    assert exces >= niveau_deux > Fraction(1, 16)
    if n == 52:
        assert niveau_deux == Fraction(300, 2401)
    print(f"Sous-famille à poids central, n={n}, poids={sorted(couches)}, "
          f"b₁={biais[1]}, b₂={biais[2]}, terme de rang deux={niveau_deux}, X={exces}.")


def verification_pic(n: int, verifier_circuit: bool = False) -> None:
    k = (n-2)//2
    K = 1 << k
    r = k//4
    base = K*K
    ajoutes = base >> r
    assert 0 < ajoutes < base
    alpha = Fraction(ajoutes, base + ajoutes)
    p0 = (1 - alpha)/K + alpha
    autre = (1 - alpha)/K
    exces = K * (p0**2 + (K-1)*autre**2) - 1
    tv = (p0 - Fraction(1, K) + (K-1)*(Fraction(1, K)-autre))/2
    assert exces == (K-1)*alpha**2 and tv == (1-Fraction(1, K))*alpha
    assert 2*tv < Fraction(1, 4) and exces > Fraction(1, 16)
    print(f"Sous-famille avec surplus en zéro, n={n}, k={k}, ajoutées={ajoutes}, "
          f"α={alpha}, TV cubique={tv}, X={exces}.")
    if not verifier_circuit:
        return
    m = (1 << (n//4))//n - n - 1
    assert (n, m) == (52, 104)
    dag = Circuit(n)
    z, y = K//3, K//7
    sortie = correction(dag, k, z, y)
    assert len(dag.portes) <= k + 2 <= n <= m
    assert profil(lambda x: dag.evaluer(x, sortie), k) == (z, y)
    # Indices Python à partir de zéro. Les k derniers fils sont hors de I et des deux pivots.
    w = list(range(n-k, n))
    assert w[0] >= 2+k
    dag = Circuit(n)
    def lineaire(bits: int) -> int:
        fils = [x for i, x in enumerate(w) if (bits >> i) & 1]
        return joindre(dag, XOR, fils) if fils else n
    a, b = (K - 1), (K >> r) - 1
    assert 0 < a+K*b <= ajoutes
    u, v = lineaire(a), lineaire(b)
    sortie = dag.ajouter(XOR, u, dag.ajouter(ET, 0, v))
    assert len(dag.portes) <= 2*k <= m
    assert profil(lambda x: dag.evaluer(x, sortie), k) == (0, 0)
    print(f"Témoin de surplus à n=52 : {len(dag.portes)} portes, profil mixte relu (0,0).")


if __name__ == '__main__':
    for budget, tables in etages(4, 4):
        verifier_boule(4, budget, tables)
    sources, premieres = tables_interieures(6)
    verifier_boule(6, 1, premieres)
    verifier_boule(6, 2, deux_portes(sources, premieres, (1 << 64) - 1))
    verification_equilibree(52)
    verification_equilibree(53)
    verification_pic(52, verifier_circuit=True)
    verification_pic(64)
