"""Vérifications entières des paramètres et de la projection de CLIQUE."""

from itertools import combinations
from math import comb, isqrt


def clique_maximale(voisins: list[int]) -> int:
    def explorer(candidats: int) -> int:
        if not candidats:
            return 0
        sommet = candidats & -candidats
        autres = candidats ^ sommet
        compatibles = autres & voisins[sommet.bit_length() - 1]
        return max(explorer(autres), 1 + explorer(compatibles))

    return explorer((1 << len(voisins)) - 1)


def verifier_projections() -> int:
    verifications = 0
    for v in range(2, 6):
        aretes = list(combinations(range(v), 2))
        for masque in range(1 << len(aretes)):
            graphe = [0] * v
            for bit, (i, j) in enumerate(aretes):
                if masque & (1 << bit):
                    graphe[i] |= 1 << j
                    graphe[j] |= 1 << i
            maximum = clique_maximale(graphe)
            for w in range(v, v + 4):
                for ajout in range(w - v + 1):
                    rempli = graphe.copy()
                    for nouveau in range(v, v + ajout):
                        for ancien in range(nouveau):
                            rempli[ancien] |= 1 << nouveau
                        rempli.append((1 << nouveau) - 1)
                    rempli.extend([0] * (w - len(rempli)))
                    obtenu = clique_maximale(rempli)
                    for k in range(2, v + 1):
                        assert (obtenu >= k + ajout) == (maximum >= k)
                        verifications += 1
    return verifications


def verifier_mersenne(p: int) -> int:
    assert p >= 3 and all(p % i for i in range(2, isqrt(p) + 1))
    premier = (1 << p) - 1
    reste = 4
    for _ in range(p - 2):
        reste = (reste * reste - 2) % premier
    assert reste == 0
    return premier


def verifier_parametres() -> None:
    d, g, e = 3, 2, 260
    q, premier = 1 << e, verifier_mersenne(521)
    v = q * premier
    log_q = q.bit_length() - 1
    assert log_q == e and premier.bit_length() - 1 == (d - 1) * e
    assert q <= premier and g**6 * d**7 * (e + 1)**9 <= 2**e
    longueur = d * e + 2
    assert g * longueur >= 36
    ell = max(2, (g * (2 * longueur - 1) + 9) // 9)
    c = ell * (ell - 1)
    k = 2 * c * longueur + 2
    budget = 2 * (d - 1) * e - 2
    assert 2 * c * (k * v.bit_length() + 3) <= k * (k - 1)
    assert 2**(budget + 2) <= premier**2
    base = q // (4 * k * ell**4 * (log_q + 1)**2)
    assert base**ell > comb(v, 2)**g + 2 * budget + 3
    w = 2 * v
    assert k <= v and (w.bit_length() - 1) < budget
    print(f"d={d}, g={g}, e={e}, ell={ell}, k={k}, T={budget}")
    print(f"w=2v, k_cible=w/2, floor(log2 w)={w.bit_length()-1}")
    print(f"floor(log2 du minorant brut avant soustraction)={(base**ell).bit_length()-1}")


def verifier_echelle_variable() -> None:
    # w=2^L. Avec q=L^8, un premier entre w/(4q) et w/(2q)
    # suffit. Les logarithmes entiers ci-dessous sont exacts pour tout ce choix.
    longueur = 2**24
    q = longueur**8
    ell = longueur
    k = 4 * longueur**3
    c = ell * (ell - 1)
    log_premier = longueur - 2 - (q.bit_length() - 1)
    log_v = longueur - 2
    budget = 2 * log_premier - 2
    assert 2 * c * (k * (log_v + 1) + 3) <= k * (k - 1)
    base = q // (4 * k * ell**4 * q.bit_length()**2)
    assert base >= 16
    print(f"L={longueur}, base={base}, T={budget}, déficit à 2L={2*longueur-budget}")


if __name__ == "__main__":
    print(f"Verdicts avant/après projection : {verifier_projections()}")
    verifier_parametres()
    verifier_echelle_variable()
