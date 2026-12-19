"""Compter les mots d'un cercle dont les clauses sont emboîtées dans l'ordre fourni."""

from dataclasses import dataclass
from itertools import product


Matrice = tuple[tuple[int, ...], ...]
ETATS = tuple(product(range(2), repeat=2))
IDENTITE = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def _lettre(bit: int | None) -> Matrice:
    """Ajouter un bit fixé, ou libre si bit vaut None, en testant la fenêtre."""
    return tuple(
        tuple(
            int(b == c and (a != b or b != d) and (bit is None or bit == d))
            for c, d in ETATS
        )
        for a, b in ETATS
    )


LIBRE = _lettre(None)
FIXE = (_lettre(0), _lettre(1))


@dataclass
class _Cadre:
    clause: int
    prefixe: Matrice
    premier_interstice: Matrice | None = None


def compte_emboites(
    n: int, clauses: list[tuple[int, int, int]]
) -> tuple[int | None, dict]:
    """Renvoyer le compte et les mesures, ou None et le motif de l'abstention.

    Les littéraux sont signés et numérotés de 1 à n. Le balayage commence à
    la lampe 1. Les rotations distinguées sont comptées à leur position.
    """
    mesures = {"profondeur_max": 0, "produits_4x4": 0}

    def refus(motif: str) -> tuple[None, dict]:
        return None, {**mesures, "motif": motif}

    def multiplier(gauche: Matrice, droite: Matrice) -> Matrice:
        mesures["produits_4x4"] += 1
        colonnes = tuple(zip(*droite))
        return tuple(
            tuple(sum(a * b for a, b in zip(ligne, col)) for col in colonnes)
            for ligne in gauche
        )

    if n < 5:
        return refus("cercle de moins de cinq lampes")

    occurrences = {}
    valeurs_fausses = []
    for numero, clause in enumerate(clauses):
        if len(clause) != 3:
            return refus("clause de taille différente de trois")
        ordonnee = sorted(clause, key=abs)
        for rang, litteral in enumerate(ordonnee):
            position = abs(litteral)
            if not 1 <= position <= n:
                return refus("position hors du cercle")
            if position in occurrences:
                return refus("position utilisée plusieurs fois")
            occurrences[position] = numero, rang
        valeurs_fausses.append(tuple(int(lit < 0) for lit in ordonnee))

    def triplet(
        bits: tuple[Matrice, Matrice, Matrice], gauche: Matrice, droite: Matrice
    ) -> Matrice:
        premier, milieu, dernier = bits
        total = multiplier(premier, gauche)
        total = multiplier(total, milieu)
        total = multiplier(total, droite)
        return multiplier(total, dernier)

    pile: list[_Cadre] = []
    courant = IDENTITE
    for position in range(1, n + 1):
        occurrence = occurrences.get(position)
        if occurrence is None:
            courant = multiplier(courant, LIBRE)
            continue
        numero, rang = occurrence
        if rang == 0:
            pile.append(_Cadre(numero, courant))
            mesures["profondeur_max"] = max(mesures["profondeur_max"], len(pile))
            courant = IDENTITE
            continue
        if pile[-1].clause != numero:
            return refus("clauses entrecroisées")
        if rang == 1:
            pile[-1].premier_interstice = courant
            courant = IDENTITE
            continue

        cadre = pile.pop()
        gauche = cadre.premier_interstice
        assert gauche is not None
        total = triplet((LIBRE, LIBRE, LIBRE), gauche, courant)
        fi, fj, fk = valeurs_fausses[numero]
        interdit = triplet((FIXE[fi], FIXE[fj], FIXE[fk]), gauche, courant)
        admis = tuple(
            tuple(x - y for x, y in zip(ligne, retraits))
            for ligne, retraits in zip(total, interdit)
        )
        courant = multiplier(cadre.prefixe, admis)

    return sum(courant[i][i] for i in range(4)), mesures
