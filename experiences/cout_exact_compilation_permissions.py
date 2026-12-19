"""Coût et correction des compilations de permissions. Python 3.10+, en mémoire.

Les supports, les sous-familles et les affectations sont des masques entiers.
Les étiquettes des feuilles sont les indices des supports dans la famille.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache, reduce
from itertools import combinations
from math import prod
from operator import or_
from typing import Iterator, TypeAlias

Arbre: TypeAlias = "int | tuple[Arbre, Arbre]"
Famille: TypeAlias = tuple[int, ...]


def parties(masque: int) -> Iterator[int]:
    """Sous-masques, zéro compris."""
    partie = masque
    while True:
        yield partie
        if not partie:
            break
        partie = (partie - 1) & masque


def volume(noms: int) -> int:
    return 1 << noms.bit_count()


@dataclass(frozen=True, order=True)
class Cout:
    et: int
    ou: int

    @property
    def total(self) -> int:
        return self.et + self.ou


def optimum(famille: Famille) -> tuple[Cout, Arbre]:
    """Tester les bipartitions de chaque partie, dans le contexte global."""
    plein = (1 << len(famille)) - 1
    noms = [0] * (plein + 1)
    for a in range(1, plein + 1):
        i = a.bit_length() - 1
        noms[a] = noms[a ^ (1 << i)] | famille[i]
    bords = [noms[a] & noms[plein ^ a] for a in range(plein + 1)]

    @lru_cache(None)
    def calcul(a: int) -> tuple[Cout, Arbre]:
        sorties = volume(bords[a])
        if a.bit_count() == 1:
            return Cout(0, volume(noms[a]) - sorties), a.bit_length() - 1
        choix: list[tuple[Cout, Arbre]] = []
        # La plus grande étiquette est toujours dans le fils droit.
        for b in parties(a ^ (1 << (a.bit_length() - 1))):
            if not b:
                continue
            c = a ^ b
            gauche, u = calcul(b)
            droite, v = calcul(c)
            lignes = volume(bords[b] | bords[c])
            cout = Cout(
                gauche.et + droite.et + lignes,
                gauche.ou + droite.ou + lignes - sorties,
            )
            choix.append((cout, (u, v)))
        return min(choix, key=lambda p: (p[0].total, p[0].et))

    return calcul(plein)


def insertions(arbre: Arbre, i: int) -> Iterator[Arbre]:
    """Insérer une feuille au-dessus de chacun des sommets, racine comprise."""
    yield arbre, i
    if isinstance(arbre, tuple):
        gauche, droite = arbre
        for u in insertions(gauche, i):
            yield u, droite
        for v in insertions(droite, i):
            yield gauche, v


def arbres(m: int) -> Iterator[Arbre]:
    if m == 1:
        yield 0
    else:
        for arbre in arbres(m - 1):
            yield from insertions(arbre, m - 1)


def cout_direct(famille: Famille, arbre: Arbre) -> Cout:
    """Calcul indépendant par les trois bras, sans table de bipartitions."""
    def union(a: Arbre) -> int:
        if isinstance(a, int):
            return famille[a]
        return union(a[0]) | union(a[1])

    def visiter(a: Arbre, dehors: int) -> Cout:
        if isinstance(a, int):
            t = famille[a]
            return Cout(0, volume(t) - volume(t & dehors))
        u, v = a
        b, c = union(u), union(v)
        gauche, droite = visiter(u, dehors | c), visiter(v, dehors | b)
        bord = (b | c) & dehors
        lignes = volume((b & c) | bord)
        return Cout(
            gauche.et + droite.et + lignes,
            gauche.ou + droite.ou + lignes - volume(bord),
        )

    return visiter(arbre, 0)


def verifier_arbres(famille: Famille, cout: Cout) -> int:
    noms = reduce(or_, famille, 0)
    bits = [1 << p for p in range(noms.bit_length()) if noms >> p & 1]
    couvre = all(
        any(t & i and t & j for t in famille) for i, j in combinations(bits, 2)
    )
    meilleur = None
    nombre = 0
    for arbre in arbres(len(famille)):
        candidat = cout_direct(famille, arbre)
        if couvre:
            assert candidat.ou == volume(noms) - 1
            if noms not in famille:
                assert candidat.et >= volume(noms) + min(map(volume, famille))
        cle = (candidat.total, candidat.et)
        if meilleur is None or cle < (meilleur.total, meilleur.et):
            meilleur = candidat
        nombre += 1
    assert nombre == prod(range(1, 2 * len(famille) - 2, 2))
    assert cout == meilleur, (famille, cout, meilleur)
    return nombre


def compiler(famille: Famille, arbre: Arbre, cout: Cout) -> int:
    """Construire le DAG puis comparer sa table complète à la définition de F."""
    cles = ((i, a) for i, t in enumerate(famille) for a in parties(t))
    entrees = {cle: indice for indice, cle in enumerate(cles)}
    portees = [1 << i for i, _ in entrees]
    portes: list[tuple[bool, int, int]] = []

    def porte(est_et: bool, u: int, v: int) -> int:
        if est_et:
            assert not portees[u] & portees[v]
        else:
            assert portees[u] == portees[v]
        portes.append((est_et, u, v))
        portees.append(portees[u] | portees[v])
        return len(portees) - 1

    def noms(a: Arbre) -> int:
        if isinstance(a, int):
            return famille[a]
        return noms(a[0]) | noms(a[1])

    def message(a: Arbre, dehors: int) -> tuple[int, dict[int, int]]:
        bord = noms(a) & dehors
        if isinstance(a, int):
            lignes = {x: entrees[a, x] for x in parties(famille[a])}
        else:
            u, v = a
            b, gauche = message(u, dehors | noms(v))
            c, droite = message(v, dehors | noms(u))
            lignes = {
                x: porte(True, gauche[x & b], droite[x & c]) for x in parties(b | c)
            }
        table: dict[int, int] = {}
        for x, signal in lignes.items():
            y = x & bord
            table[y] = porte(False, table[y], signal) if y in table else signal
        assert len(table) == volume(bord)
        return bord, table

    sortie = message(arbre, 0)[1][0]
    assert sortie == len(portees) - 1
    assert sum(est_et for est_et, _, _ in portes) == cout.et
    assert len(portes) == cout.total
    # Un bit par entrée complète de la table de vérité. Les grandes tables
    # sont évaluées par tranches pour borner la mémoire, sans tirage aléatoire.
    n = len(entrees)
    termes = [
        tuple(entrees[i, x & t] for i, t in enumerate(famille))
        for x in parties(noms(arbre))
    ]
    bas = min(n, 16)
    taille = 1 << bas
    plein = (1 << taille) - 1
    # Pour l'entrée i, alterner des blocs de 2^i zéros et de 2^i uns.
    periodiques = [
        (plein // ((1 << (1 << i)) + 1)) << (1 << i) for i in range(bas)
    ]
    for haut in range(1 << (n - bas)):
        valeurs = periodiques + [
            plein if haut >> i & 1 else 0 for i in range(n - bas)
        ]
        for est_et, u, v in portes:
            a, b = valeurs[u], valeurs[v]
            valeurs.append(a & b if est_et else a | b)
        oracle = 0
        for terme in termes:
            vrai = plein
            for i in terme:
                vrai &= valeurs[i]
            oracle |= vrai
        assert valeurs[sortie] == oracle, (famille, arbre, haut)
    return 1 << n


def main() -> None:
    # Les huit supports de trois noms comprennent le support vide.
    nb_arbres = nb_mots = 0
    for masque in range(1, 256):
        famille = tuple(t for t in range(8) if masque >> t & 1)
        cout, arbre = optimum(famille)
        nb_arbres += verifier_arbres(famille, cout)
        nb_mots += compiler(famille, arbre, cout)
    assert nb_mots == prod(1 + (1 << volume(t)) for t in range(8)) - 1
    print(
        f"Trois noms, 255 familles non vides, {nb_arbres} arbres, "
        f"255 circuits, {nb_mots} mots de permission."
    )
    for n, k in ((4, 2), (4, 3), (5, 2), (5, 3)):
        famille = tuple(t for t in range(1 << n) if t.bit_count() == k)
        cout, arbre = optimum(famille)
        assert cout == cout_direct(famille, arbre)
        assert cout.ou == (1 << n) - 1 and cout.et >= (1 << n) + (1 << k)
        print(
            f"Tous les supports de taille {k} sur {n} noms, "
            f"{cout.et} ET, {cout.ou} OU, {cout.total} portes."
        )


if __name__ == "__main__":
    main()
