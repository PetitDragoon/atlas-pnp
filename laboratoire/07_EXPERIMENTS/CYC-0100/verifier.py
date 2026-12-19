"""Contrôles finis de CYC-0100. Lancer sans -O."""

from itertools import combinations, product


def selection(coupes: list[bool]) -> tuple[int, list[bool]]:
    """Descendre par demi-intervalles. Une négation par étage."""
    nombre = len(coupes) - 1
    assert nombre and not (nombre & (nombre - 1))
    prefixes = [True]
    mot = 0
    while len(prefixes) < nombre:
        pas = nombre // (2 * len(prefixes))
        bit = any(actif and coupes[(2 * i + 1) * pas]
                  for i, actif in enumerate(prefixes))
        inverse = not bit
        prefixes = [actif and choix for actif in prefixes
                    for choix in (inverse, bit)]
        mot = 2 * mot + int(bit)
    return mot, prefixes


def compression(rang: tuple[int, ...], f: tuple[int, ...]) -> int:
    """Comparer le glouton à tous les regroupements contigus des quatre rangs."""
    inversions = {(i, j) for i, a in zip(rang, f) if a
                  for j, b in zip(rang, f) if not b and i < j}
    coupes = []
    for i, j in sorted(inversions, key=lambda paire: paire[1]):
        if not coupes or coupes[-1] <= i:
            coupes.append(j)
    # Oracle indépendant : énumérer les trois frontières possibles.
    minimum = 4
    for masque in range(8):
        if masque.bit_count() >= minimum:
            continue
        groupes = [(masque & ((1 << r) - 1)).bit_count() for r in rang]
        if all(not (a and not b and i < j and u == v)
               for a, i, u in zip(f, rang, groupes)
               for b, j, v in zip(f, rang, groupes)):
            minimum = masque.bit_count()
    assert len(coupes) == minimum
    for case in range(minimum + 1):
        bloc = [x for x, r in enumerate(rang)
                if sum(c <= r for c in coupes) == case]
        pivot = min((rang[x] for x in bloc if f[x]), default=4)
        # Reconstruire la feuille du pivot à partir de ses seuls positifs.
        termes = [x for x in bloc if rang[x] == pivot and f[x]]
        for x in bloc:
            feuille = any(x & y == y for y in termes)
            resultat = rang[x] > pivot or (rang[x] >= pivot and feuille)
            assert f[x] == resultat
    return minimum


def petit_cube() -> tuple[int, list[int]]:
    """Toutes les applications isotones de trois bits vers quatre rangs."""
    points = range(8)
    arcs = [(x, x | (1 << i)) for x in points for i in range(3)]
    total = 0
    etiquettes = [f for f in product(range(2), repeat=8)
                  if all(f[x] <= f[y] for x, y in arcs)]
    assert len(etiquettes) == 20
    histogramme = [0] * 4
    for rang in product(range(4), repeat=8):
        if any(rang[x] > rang[y] for x, y in arcs):
            continue
        total += 1
        for f in etiquettes:
            histogramme[compression(rang, f)] += 1
        for valeur in rang:
            mot, feuilles = selection([valeur >= j for j in range(5)])
            assert mot == valeur
            assert feuilles == [i == valeur for i in range(4)]
    return total, histogramme


def graphes(v: int) -> None:
    aretes = list(combinations(range(v), 2))
    b = len(aretes)
    k = (v + 1) // 2
    cliques = [sum(1 << aretes.index(e) for e in combinations(s, 2))
               for s in combinations(range(v), k)]
    for t in range((b - 1).bit_length() + 1):
        m = 1 << t
        largeur = b // m + 1
        hauteurs = []
        supports = [set() for _ in range(m)]
        paires = 0
        for x in range(1 << b):
            poids = x.bit_count()
            mot, feuilles = selection([poids >= j * largeur for j in range(m + 1)])
            assert mot == poids // largeur and sum(feuilles) == 1
            assert feuilles[mot]
            if m <= b:
                rang = min(m - 1, (x >> 1).bit_count())
                supports[rang].add(x & 1)
            h = any(x & c == c for c in cliques)
            facile = x & cliques[0] == cliques[0]
            assert not facile or h
            # Parcours de tous les sous-graphes, y compris le graphe vide.
            y = x
            while True:
                if y.bit_count() // largeur == mot:
                    hauteurs.append(poids - y.bit_count())
                    paires += 1
                if not y:
                    break
                y = (y - 1) & x
        if m <= b:
            assert all(s == {0, 1} for s in supports)
        assert max(hauteurs) == b // m
        print(v, t, paires, max(hauteurs))


if __name__ == "__main__":
    print("Rangs isotones sur trois bits et histogramme p", petit_cube())
    print("v T intervalles dimension_max")
    for sommets in (4, 5):
        graphes(sommets)
