"""Compteur par recollement pour des entrées explicites sur F₂.

Un littéral ±k désigne la variable k (à partir de 1) ou sa négation.
Une ligne de parité est un couple (masque des variables, second membre).
L'arbre ordonné contient un indice de clause par feuille (à partir de 0).
"""

from collections.abc import Iterable
from dataclasses import dataclass, field
from typing import Optional, Union


Base = tuple[int, ...]
Clause = tuple[int, ...]
Equations = tuple[tuple[int, int], ...]
Arbre = Union[int, tuple["Arbre", ...]]


def parite(masque: int) -> int:
    return masque.bit_count() % 2


def base(vecteurs: Iterable[int]) -> Base:
    pivots = {}
    for valeur in vecteurs:
        while valeur:
            colonne = valeur.bit_length()
            if colonne not in pivots:
                pivots[colonne] = valeur
                break
            valeur ^= pivots[colonne]
    return tuple(pivots[i] for i in sorted(pivots, reverse=True))


def intersection(gauche: Base, droite: Base) -> Base:
    # La trace mémorise la partie provenant de gauche dans l'élimination.
    pivots = {v.bit_length(): (v, 0) for v in droite}
    commun = []
    for original in gauche:
        valeur = trace = original
        while valeur:
            colonne = valeur.bit_length()
            if colonne not in pivots:
                pivots[colonne] = (valeur, trace)
                break
            ligne, provenance = pivots[colonne]
            valeur ^= ligne
            trace ^= provenance
        if not valeur:
            commun.append(trace)
    return base(commun)


def coordonnees(vecteur: int, espace: Base) -> int:
    masque = 0
    for i, ligne in enumerate(espace):
        if vecteur & (1 << (ligne.bit_length() - 1)):
            vecteur ^= ligne
            masque |= 1 << i
    if vecteur:
        raise ValueError("Vecteur en dehors de l’espace annoncé")
    return masque


def restriction(indice: int, coord: tuple[int, ...]) -> int:
    return sum(parite(indice & v) << j for j, v in enumerate(coord))


@dataclass
class Parametres:
    libres: tuple[int, ...]
    # x_i = constante + <forme,z>, une entrée par variable originale.
    variables: list[tuple[int, int]]


def gauss(n: int, equations: Equations) -> Optional[Parametres]:
    pivots = {}
    for ligne, bit in equations:
        while ligne:
            pivot = ligne.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (ligne, bit)
                break
            autre, rhs = pivots[pivot]
            ligne ^= autre
            bit ^= rhs
        if not ligne and bit:
            return None

    libres = tuple(i for i in range(n) if i not in pivots)
    variables = [(0, 0)] * n
    for j, i in enumerate(libres):
        variables[i] = (0, 1 << j)
    for i in sorted(pivots):
        ligne, constante = pivots[i]
        ligne ^= 1 << i
        forme = 0
        while ligne:
            bit = ligne & -ligne
            c, v = variables[bit.bit_length() - 1]
            constante ^= c
            forme ^= v
            ligne ^= bit
        variables[i] = (constante, forme)
    return Parametres(libres, variables)


@dataclass
class Noeud:
    espace: Base
    enfants: tuple["Noeud", ...] = ()
    litteraux: tuple[tuple[int, int], ...] = ()
    bord: Base = ()
    table: list[int] = field(default_factory=list)
    dimension_fusion: Optional[int] = None


def preparer(arbre: Arbre, clauses: tuple[Clause, ...], p: Parametres) -> Noeud:
    if isinstance(arbre, int):
        litteraux = []
        for lit in clauses[arbre]:
            constante, forme = p.variables[abs(lit) - 1]
            litteraux.append((constante ^ (lit < 0), forme))
        return Noeud(base(v for _, v in litteraux), litteraux=tuple(litteraux))
    enfants = tuple(preparer(fils, clauses, p) for fils in arbre)
    return Noeud(base(v for fils in enfants for v in fils.espace), enfants)


def remplir(noeud: Noeud, dehors: Base) -> None:
    noeud.bord = intersection(noeud.espace, dehors)
    noeud.table = [0] * (1 << len(noeud.bord))
    if not noeud.enfants:
        litteraux = [(c, coordonnees(v, noeud.espace)) for c, v in noeud.litteraux]
        bord = tuple(coordonnees(v, noeud.espace) for v in noeud.bord)
        for indice in range(1 << len(noeud.espace)):
            if any(c ^ parite(indice & a) for c, a in litteraux):
                noeud.table[restriction(indice, bord)] += 1
        return
    if len(noeud.enfants) == 1:
        fils, = noeud.enfants
        remplir(fils, dehors)
        bord = tuple(coordonnees(v, fils.bord) for v in noeud.bord)
        for indice, valeur in enumerate(fils.table):
            noeud.table[restriction(indice, bord)] = valeur
        return
    gauche, droite = noeud.enfants
    remplir(gauche, base(dehors + droite.espace))
    remplir(droite, base(dehors + gauche.espace))
    commun = base(gauche.bord + droite.bord)
    noeud.dimension_fusion = len(commun)
    ports = [
        tuple(coordonnees(v, commun) for v in espace)
        for espace in (gauche.bord, droite.bord, noeud.bord)
    ]
    for theta in range(1 << len(commun)):
        i, j, k = (restriction(theta, port) for port in ports)
        noeud.table[k] += gauche.table[i] * droite.table[j]


def compter(n: int, equations: Equations, clauses: tuple[Clause, ...],
            arbre: Optional[Arbre]) -> tuple[int, Optional[Parametres], Optional[Noeud]]:
    """Sur entrée valide. Renvoie aussi les tables inspectées par l'expérience."""
    p = gauss(n, equations)
    if p is None:
        return 0, None, None
    d = len(p.libres)
    if arbre is None:
        return 1 << d, p, None
    racine = preparer(arbre, clauses, p)
    remplir(racine, ())
    resultat = racine.table[0] << (d - len(racine.espace))
    return resultat, p, racine
