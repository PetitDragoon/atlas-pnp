"""Vérifications finies pour le coût de réutilisation et les traces de SAT.

Exécution en mémoire, Python 3.10+ sans dépendance. Les indices des variables
partent de zéro. Un bit de permission à 1 autorise le triplet local associé.
"""

from itertools import combinations, product
from math import comb
from random import Random


def canon(table: int, plein: int) -> int:
    return min(table, plein ^ table)


def entrees(n: int) -> list[int]:
    return [sum(((x >> i) & 1) << x for x in range(1 << n)) for i in range(n)]


def couts(n: int, plafond: int) -> dict[int, int]:
    """Énumérer les DAG B2 par ensembles de signaux disponibles.

    Aux compléments près, les opérations réellement binaires sont le XOR
    et les quatre ET de littéraux signés. Les autres ne créent aucun signal.
    """
    plein = (1 << (1 << n)) - 1
    racine = frozenset(canon(u, plein) for u in entrees(n))
    cout = dict.fromkeys(racine | {0}, 0)
    niveau = {racine}
    for k in range(1, plafond + 1):
        suite = set()
        for signaux in niveau:
            for a, b in combinations(signaux, 2):
                for v in (a ^ b, a & b, a & ~b, b & ~a, a | b):
                    w = canon(v, plein)
                    if w and w not in signaux:
                        cout.setdefault(w, k)
                        if k < plafond:
                            suite.add(signaux | {w})
        niveau = suite
    return cout


def verifier_substitution() -> None:
    base, grand = couts(3, 4), couts(4, 4)
    assert len(base) == 128 and max(base.values()) == 4
    nb = hors = 0
    for f in range(256):
        for i in range(3):
            if all(((f >> x) ^ (f >> (x ^ (1 << i)))) & 1 == 0 for x in range(8)):
                continue
            for op in range(16):
                # Les six autres opérations sont constantes ou unaires.
                if op in (0, 3, 5, 10, 12, 15):
                    continue
                table = 0
                for x in range(16):
                    paire = ((x >> i) & 1) | ((x >> 2) & 2)
                    y = (x & (7 ^ (1 << i))) | (((op >> paire) & 1) << i)
                    table |= ((f >> y) & 1) << x
                # Si le candidat est à 5, l'absence à 4 et la construction
                # avec une porte de plus suffisent à certifier le minimum.
                attendu = 1 + base[canon(f, 255)]
                trouve = grand.get(canon(table, 65535))
                assert trouve == (attendu if attendu <= 4 else None)
                nb += 1
                hors += trouve is None
    print(f"B2 : {nb} substitutions contrôlées, dont {hors} exclues jusqu'à 4 portes.")


def couvertures(n: int, k: int) -> None:
    """Optimiser tous les arbres binaires pour chaque famille de supports."""
    aretes = [sum(1 << i for i in a) for a in combinations(range(n), k)]
    m = len(aretes)
    couverts = [0] * (1 << m)
    for z in range(1, 1 << m):
        bas = z & -z
        couverts[z] = couverts[z ^ bas] | aretes[bas.bit_length() - 1]
    pire = [n] * m
    for famille in range(1, 1 << m):
        cout = {}
        z = famille
        # Chaque sous-arbre hérite de l'extérieur famille moins z.
        morceaux = []
        while z:
            morceaux.append(z)
            z = (z - 1) & famille
        for z in reversed(morceaux):
            if z.bit_count() == 1:
                cout[z] = k
                continue
            c = couverts[famille ^ z]
            optimum = n
            i = (z - 1) & z
            while i:
                j = z ^ i
                a, b = couverts[i], couverts[j]
                sac = ((a & b) | (a & c) | (b & c)).bit_count()
                optimum = min(optimum, max(sac, cout[i], cout[j]))
                i = (i - 1) & z
            cout[z] = optimum
        w = cout[famille]
        assert famille.bit_count() <= comb(w, k) + (n - w) * comb(w - 1, k - 1)
        r = m - famille.bit_count()
        pire[r] = min(pire[r], w)
    for r, observe in enumerate(pire):
        cible = min(w for w in range(k, n + 1)
                    if comb(w, k) + (n - w) * comb(w - 1, k - 1) >= m - r)
        assert observe == cible
    print(f"n={n}, arité={k} : {2**m-1} familles, largeur minimale par r = {pire}")


def local(x: int, t: tuple[int, ...]) -> int:
    return sum(((x >> i) & 1) << j for j, i in enumerate(t))


def verifier_reserve(n: int, k: int) -> None:
    """Les clauses réservées fixent x. Les autres séparent chaque paire ordonnée."""
    aretes = list(combinations(range(n), k))
    reserve = {tuple(range(i, i + k)) for i in range(0, n - k + 1, k)}
    if n % k:
        reserve.add(tuple(range(n - k, n)))
    assert len(reserve) == (n + k - 1) // k
    traces = {tuple(local(x, t) for t in reserve) for x in range(1 << n)}
    assert len(traces) == 1 << n
    cylindres = []
    for t in aretes:
        if t not in reserve:
            for a in range(1 << k):
                valeurs = sum(1 << x for x in range(1 << n) if local(x, t) == a)
                cylindres.append(valeurs)
    for u, v in combinations(cylindres, 2):
        assert u & ~v and v & ~u
    d = len(cylindres)
    print(f"n={n}, arité={k} : {len(reserve)} supports réservés,"
          f" {d * (d - 1)} séparations ordonnées.")


def filtre(n: int, tables: dict[tuple[int, ...], int]) -> set[int]:
    solutions = set()
    for a in range(4):
        x = a
        for v in range(2, n):
            p = tables[0, 1, v]
            choix = [c for c in (0, 1) if p & (1 << (a + 4 * c))]
            if len(choix) != 1:
                break
            x |= choix[0] << v
        else:
            if all(t[0:2] == (0, 1) or p & (1 << local(x, t))
                   for t, p in tables.items()):
                solutions.add(x)
    return solutions


def verifier_mots(n: int) -> None:
    aretes = list(combinations(range(n), 3))
    profils = {x: tuple(local(x, t) for t in aretes) for x in range(1 << n)}
    for x, u in profils.items():
        singleton = {t: 1 << a for t, a in zip(aretes, u)}
        assert filtre(n, singleton) == {x}
    for x, y in combinations(profils, 2):
        compatibles = {z for z, w in profils.items()
                       if all(c == a or c == b
                              for c, a, b in zip(w, profils[x], profils[y]))}
        assert compatibles == {x, y}
    # Tous les motifs autorisés partout. OUI échappant au filtre.
    assert not filtre(n, dict.fromkeys(aretes, 255))
    if n == 4:
        for motifs in product(range(8), repeat=4):
            tables = {t: 1 << v for t, v in zip(aretes, motifs)}
            assert filtre(n, tables) == {x for x, p in profils.items() if p == motifs}
    rng = Random(n)
    oui = pris = plantes = 0
    for _ in range(1000):
        tables = {t: rng.randrange(256) for t in aretes}
        vrais = {x for x, w in profils.items()
                 if all(p & (1 << a) for p, a in zip(tables.values(), w))}
        retenus = filtre(n, tables)
        assert retenus <= vrais
        oui += bool(vrais)
        pris += bool(retenus)
        i = rng.randrange(1 << n)
        avec_temoin = {t: p | (1 << local(i, t)) for t, p in tables.items()}
        reponses = filtre(n, avec_temoin)
        assert all(all(p & (1 << a) for p, a in zip(avec_temoin.values(), profils[x]))
                   for x in reponses)
        plantes += bool(reponses)
    print(f"n={n} : {len(profils)} minimaux, {comb(len(profils), 2)} paires,"
          f" filtre sur 1000 tirages fixes : {pris} retenus pour {oui} OUI,"
          f" avec témoin ajouté : {plantes}/1000.")


def verifier_blocs(blocs: int) -> None:
    """Un centre commun, trois noms privés par bloc, quatre équations locales."""
    n = 1 + 3 * blocs
    supports = [t for i in range(blocs)
                for t in combinations((0, 3 * i + 1, 3 * i + 2, 3 * i + 3), 3)]
    masques = [sum(1 << v for v in t) for t in supports]

    def fermeture(z: int) -> int:
        while True:
            avant = z
            for m in masques:
                if (m & ~z).bit_count() == 1:
                    z |= m
            if avant == z:
                return z

    plein = (1 << n) - 1
    minimum = min(z.bit_count() for z in range(1 << n) if fermeture(z) == plein)
    assert minimum == blocs + 1
    # Chaque second membre calculé vient d'un x différent.
    images = {tuple((x & m).bit_count() % 2 for m in masques) for x in range(1 << n)}
    assert len(images) == 1 << n
    for x in range(16):
        y = x ^ (15 if x.bit_count() % 2 else 0)
        assert y ^ (15 if y.bit_count() % 2 else 0) == x
    print(f"Blocs={blocs}, n={n} : {len(images)} seconds membres distincts,"
          f" minimum propagé depuis {minimum} bits.")


if __name__ == "__main__":
    verifier_substitution()
    for n, k in [(4, 2), (5, 2), (4, 3), (5, 3)]:
        couvertures(n, k)
    for n in range(4, 10):
        for k in (2, 3):
            verifier_reserve(n, k)
    for n in range(4, 8):
        verifier_mots(n)
    for blocs in range(1, 6):
        verifier_blocs(blocs)
