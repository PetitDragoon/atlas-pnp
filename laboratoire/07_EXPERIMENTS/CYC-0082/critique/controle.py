"""Contrôle contradictoire du cycle 82. Bibliothèque standard, sans écriture sur disque."""

from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, prod
from time import monotonic

COLONNES = tuple(tuple(map(int, mot)) for mot in (
    "00111", "01011", "01100", "01101", "10001", "10010",
))


@cache
def profils(taille):
    """Chaque multiensemble de colonnes, avec les cinq poids qu'il produit."""
    resultats = []
    for indices in combinations_with_replacement(range(6), taille):
        poids = tuple(sum(COLONNES[i][j] for i in indices) for j in range(5))
        resultats.append((indices, poids))
    assert len(resultats) == comb(taille + 5, 5)
    return resultats


def controle_blocs(a, b, fonction):
    """Renvoie une matrice violante sous forme de deux blocs, ou None."""
    for x, poids_x in profils(a):
        for y, poids_y in profils(b):
            if all(not fonction(u, v) for u, v in zip(poids_x, poids_y)):
                return x, y
    return None


def verifier_incidence():
    matrice = tuple(zip(*COLONNES)) + ((1,) * 6,)
    termes = []
    for p in permutations(range(6)):
        inversions = sum(p[i] > p[j] for i in range(6) for j in range(i + 1, 6))
        termes.append((-1) ** inversions * prod(ligne[t] for ligne, t in zip(matrice, p)))
    assert (termes.count(1), termes.count(-1)) == (15, 16)
    for coefficients, cible in (
        ((1, 1, 3, -4, 2, -2), (0, 0, 0, 0, 0, 1)),
        ((-2, -2, -6, 9, -4, 5), (1, 1, 1, 1, 1, 0)),
    ):
        assert tuple(sum(a*b for a, b in zip(ligne, coefficients)) for ligne in matrice) == cible
    dual = (3, 2, 2, 1, 1)
    assert [sum(a*b for a, b in zip(dual, col)) for col in COLONNES] == [4, 4, 4, 5, 4, 4]
    exceptions = {t for t, poids in profils(3) if 2 not in poids}
    assert exceptions == {(i, i, i) for i in range(6)} | {(2, 2, 3)}
    print("Déterminant -1. Sept multisets de trois colonnes sans ligne de poids 2.")


def verifier_petites_tables(n):
    """Un bit par fonction candidate. Une matrice conserve l'union des cinq masques."""
    taille = 1 << n
    demi = taille // 2
    nombre = 1 << (demi - 1)
    toutes = (1 << nombre) - 1
    masques = [0] * taille
    for r in range(1, demi):
        longueur = 1 << (r - 1)
        motif = ((1 << longueur) - 1) << longueur
        repetitions = toutes // ((1 << (2 * longueur)) - 1)
        masques[r] = motif * repetitions
    for r in range(demi):
        masques[taille - 1 - r] = toutes ^ masques[r]
    admises = toutes
    for colonnes in product(COLONNES, repeat=n):
        valides = 0
        for ligne in zip(*colonnes):
            indice = sum(bit << i for i, bit in enumerate(ligne))
            valides |= masques[indice]
        admises &= valides
    nombre_admis = admises.bit_count()
    unates = 0
    while admises:
        bit = admises & -admises
        table = [bool(masque & bit) for masque in masques]
        signes = [{table[x | (1 << i)] - table[x] for x in range(taille) if not x & (1 << i)}
                  for i in range(n)]
        unates += all(not {-1, 1} <= valeurs for valeurs in signes)
        admises ^= bit
    print(f"Arité {n} : {nombre_admis} symétries, {unates} unates.")
    assert (nombre_admis, unates) == {3: (7, 7), 4: (56, 52), 5: (1046, 851)}[n]


def verifier_majorites():
    def signee(u, v):
        if (u, v) == (0, 0):
            return False
        return (u, v) == (a, b) or 2 * (u + b - v) > a + b

    rejets = []
    retenus = []
    for a in range(8):
        for b in range(a + 2):
            if (a + b) % 2 == 0 or a + b < 3:
                continue
            echec = controle_blocs(a, b, signee)
            if echec is None:
                retenus.append((a, b))
            else:
                rejets.append((a, b))
    assert rejets == [(7, 2), (7, 4), (7, 6), (7, 8)] and len(retenus) == 18
    print(f"Majorités signées : 22 couples résiduels, 18 admis ; rejets {rejets}.")


def valeur(k, t, u, v):
    """u = poids des trois premières entrées, v = poids des k dernières."""
    if u == 0:
        return v > t
    if u == 3:
        return k - v <= t
    return u == 2


def verifier_famille():
    for k in range(1, 9):
        def rayon_un(u, v):
            return valeur(k, 1, u, v)

        assert controle_blocs(3, k, rayon_un) is None
        taille = 1 << (k + 3)
        table = [rayon_un((x & 7).bit_count(), (x >> 3).bit_count()) for x in range(taille)]
        assert not table[0] and all(v != table[taille - 1 - x] for x, v in enumerate(table))
        influences = [Fraction(sum(v != table[x ^ (1 << i)] for x, v in enumerate(table)), taille)
                      for i in range(k + 3)]
        denom = 1 << (k + 1)
        assert influences == [1 - Fraction(k + 1, denom)] * 3 + [Fraction(k - 1, denom)] * k
        print(f"Rayon 1, k={k} : {len(profils(3)) * len(profils(k))} paires, "
              f"pivots {influences[0]} et {influences[-1]}, total {sum(influences)}.")
    for k in range(4, 65):
        for t in range(2, k - 1):
            # Numéros d'indices à partir de zéro : a3, a3, a4 puis a1, a2, a5... et a3...
            blocs = ((2, 2, 3), (0, 1) + (4,) * t + (2,) * (k - t - 2))
            poids = [tuple(sum(COLONNES[i][j] for i in bloc) for j in range(5)) for bloc in blocs]
            assert not any(valeur(k, t, u, v) for u, v in zip(*poids))
    print("Matrice de rejet des rayons intermédiaires vérifiée pour 4 ≤ k ≤ 64.")


if __name__ == "__main__":
    debut = monotonic()
    verifier_incidence()
    for arite in (3, 4, 5):
        verifier_petites_tables(arite)
    verifier_majorites()
    verifier_famille()
    print(f"Durée : {monotonic() - debut:.2f} s.")
