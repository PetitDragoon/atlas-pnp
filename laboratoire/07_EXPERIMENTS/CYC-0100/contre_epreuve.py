"""Rejeu après la critique. Le programme initial reste figé."""

from itertools import combinations
from math import isqrt


def temoin(k: int) -> None:
    sommets = range(2 * k)
    positifs = [set(combinations(bloc, 2))
                for bloc in (sommets[:k], sommets[k:])]
    negatifs = [{(0, k)}, {(1, k + 1)}]
    supports = [p | n for p, n in zip(positifs, negatifs)]
    assert supports[0].isdisjoint(supports[1])
    selection = negatifs[0] | negatifs[1]
    for graphe in positifs + negatifs:
        h = any(set(combinations(s, 2)) <= graphe
                for s in combinations(sommets, k))
        rang = bool(graphe & selection)
        assert h == (graphe in positifs) and rang != h
    assert not negatifs[0] <= positifs[1]
    print(2 * k, "sommets, deux supports disjoints, une coupure")


def arrondis(v: int) -> None:
    b = v * (v - 1) // 2
    l_b = (b - 1).bit_length()
    u = isqrt(l_b**5 - 1) + 1
    d = ((b + u**2) // u**2).bit_length() - 2
    assert (u - 1)**2 < l_b**5 <= u**2
    assert (2**(d + 1) - 1) * u**2 <= b < (2**(d + 2) - 1) * u**2
    l_v = (v - 1).bit_length()
    budget = (v**2 // l_v**16).bit_length() - 7
    assert 0 <= budget <= d
    print(l_b, u, d, budget, l_b - budget)


if __name__ == "__main__":
    for taille in range(3, 8):
        temoin(taille)
    print("plafond u d T* déficit")
    for decalage in (-1, 0, 1):
        arrondis(2**256 + decalage)
