"""Contrôles des rangs et des questions de parité. Exécuter avec python3 -B."""

from itertools import combinations, product

from separation_copies_parite import exemples


def rang(lignes):
    pivots = {}
    for ligne in lignes:
        while ligne:
            p = ligne.bit_length() - 1
            if p not in pivots:
                pivots[p] = ligne
                break
            ligne ^= pivots[p]
    return len(pivots)


def lire_formes():
    """Représenter chaque polynôme local par la parité de quatre points."""
    d = {}
    for pts in product(range(8), repeat=4):
        code = 0
        for p in pts:
            code ^= 1 << p
        d[code] = pts
    return d


def test_cubique(aretes):
    n = 2*len(aretes)//3
    inc = [[e for e, uv in enumerate(aretes) if v in uv] for v in range(n)]
    # Donner chaque arête à une extrémité. Toutes les charges d'effectifs
    # sont paires sauf au plus une. Le plus petit exemple a six arêtes.
    for choix in product((0, 1), repeat=len(aretes)):
        blocs = [[] for _ in inc]
        for e, b in enumerate(choix):
            blocs[aretes[e][b]].append(e)
        if sum(len(s) % 2 for s in blocs) == len(aretes) % 2:
            break
    else:
        raise AssertionError("Aucune répartition")

    formes = lire_formes()
    couples, points = [], []
    seul = None
    for v, bloc in enumerate(blocs):
        if len(bloc) >= 2:
            couples.append(bloc[:2])
        if len(bloc) % 2:
            seul = bloc[-1]
        code = 0
        for a in range(8):
            bits = [(a >> inc[v].index(e)) & 1 for e in bloc]
            f = bits[0] & bits[1] if len(bits) >= 2 else 0
            if len(bits) % 2:
                f ^= bits[-1]
            code |= f << a
        points.append(formes[code])

    # Courbe de vérité obtenue par évaluation directe de toutes les translations.
    valeurs = []
    for x in range(1 << len(aretes)):
        local = [sum(((x >> e) & 1) << j for j, e in enumerate(es)) for es in inc]
        s = sum(a == p for a, couche in zip(local, points) for p in couche) % 2
        q = sum((x >> i) & (x >> j) & 1 for i, j in couples) % 2
        if seul is not None:
            q ^= (x >> seul) & 1
        assert s == q
        valeurs.append(s)
    m = len(aretes)
    polaire = [sum((valeurs[(1 << i) ^ (1 << j)] ^ valeurs[1 << i]
                     ^ valeurs[1 << j] ^ valeurs[0]) << j for j in range(m))
               for i in range(m)]
    assert rang(polaire) == 2*(m//2)
    if seul is not None:
        assert polaire[seul] == 0 and valeurs[1 << seul] == 1
    else:
        assert sum(valeurs) == 2**(m-1) - 2**(m//2-1)
    return rang(polaire)


def configurations(aretes):
    """Toutes les colorations de lignes à trois couleurs, avec 0 pour la ligne nulle."""
    etats = 0
    maximum = 0
    couleurs = []

    def parcours(i, palette, centres):
        nonlocal etats, maximum
        if i == len(aretes):
            etats += 1
            maximum = max(maximum, len(centres))
            assert len(centres) <= 4
            return
        for c in range(min(3, palette+1) + 1):
            suite = set(centres)
            for k, avant in enumerate(couleurs):
                if not c or not avant or c == avant:
                    continue
                commun = set(aretes[k]) & set(aretes[i])
                if not commun:
                    break
                suite.update(commun)
            else:
                couleurs.append(c)
                parcours(i+1, max(palette, c), suite)
                couleurs.pop()

    parcours(0, 0, set())
    return etats, maximum


def paires_disjointes():
    """Chercher un polynôme invariant dans l'espace des termes autorisés.

    Une interaction de degré trois peut n'utiliser qu'un seul bit de plus
    que sa paire. On teste trois paires disjointes sur trois axes, avec
    toutes les attributions d'axes distincts aux membres d'une même paire.
    """
    controles = 0
    for axes in product(tuple(combinations(range(3), 2)), repeat=3):
        directions = sum(axes, ()) + (0, 1, 2)
        termes = [m for m in range(1 << len(directions))
                  if m.bit_count() <= 3 and any((m >> (2*i)) & 3 == 3 for i in range(3))]
        images = []
        for m in termes:
            image = 0
            for axe in range(3):
                change = sum(1 << i for i, v in enumerate(directions) if v == axe) & m
                sous = change
                while sous:
                    image ^= 1 << (512*axe + (m ^ sous))
                    sous = (sous-1) & change
            images.append(image)
        assert rang(images) == len(termes)
        controles += 1
    return controles


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les contrôles exigent les assertions Python.")
    print("Systèmes de paires :", paires_disjointes())
    for nom, aretes in exemples():
        print(nom, len(aretes), test_cubique(aretes), configurations(aretes))
