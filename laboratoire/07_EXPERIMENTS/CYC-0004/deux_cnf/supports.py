"""Supports existentiels d'une 2-CNF sur un arbre fourni, sans énumérer les clés."""

from dataclasses import dataclass
from itertools import groupby
from time import perf_counter_ns


Clause = tuple[int, ...]
Formule = tuple[Clause, ...]
FAUX: Formule = ((),)


def clause_reduite(litteraux: Clause):
    """Retourne None pour une tautologie, () pour la disjonction vide."""
    if len(litteraux) < 2:
        return litteraux
    x, y = litteraux
    if x == -y:
        return None
    return (x,) if x == y else tuple(sorted((x, y)))


def conjonction(clauses) -> Formule:
    triees = sorted(clauses)
    if triees and not triees[0]:
        return FAUX
    return tuple(c for c, _ in groupby(triees))


@dataclass
class Mesures:
    pivots: int = 0
    paires: int = 0
    resolvantes_non_tautologiques: int = 0
    pic_clauses: int = 0  # après dédoublonnage, avant et après chaque pivot


def projeter(formule: Formule, oubliees: set[int], mesures: Mesures) -> Formule:
    mesures.pic_clauses = len(formule)
    for x in sorted(oubliees):
        if formule in ((), FAUX):
            break
        positives, negatives, gardees = [], [], []
        for c in formule:
            if x in c:
                positives.append(tuple(y for y in c if y != x))
            elif -x in c:
                negatives.append(tuple(y for y in c if y != -x))
            else:
                gardees.append(c)
        mesures.pivots += 1
        mesures.paires += len(positives) * len(negatives)
        for a in positives:
            for b in negatives:
                resolvante = clause_reduite(a + b)
                if resolvante is not None:
                    mesures.resolvantes_non_tautologiques += 1
                    gardees.append(resolvante)
        formule = conjonction(gardees)
        mesures.pic_clauses = max(mesures.pic_clauses, len(formule))
    return formule


@dataclass
class Noeud:
    feuille: int | None
    enfants: tuple[int, ...]
    interieur: set[int]
    bord: tuple[int, ...] = ()
    support: Formule = ()
    mesures: Mesures | None = None
    duree_ns: int = 0


def decrire(clauses, arbre):
    """Liste en postordre. None décrit la conjonction vide par un nœud synthétique."""
    if not clauses:
        if arbre is not None:
            raise ValueError("La conjonction vide attend un arbre vide")
        return [Noeud(None, (), set())]
    noeuds, racines, vues = [], [], set()
    parcours = [(arbre, False)]
    while parcours:
        t, visite = parcours.pop()
        if isinstance(t, int):
            if t < 0 or t >= len(clauses) or t in vues:
                raise ValueError("Indice de feuille invalide ou répété")
            vues.add(t)
            noeud = Noeud(t, (), {abs(x) for x in clauses[t]})
        elif not isinstance(t, tuple) or len(t) not in (1, 2):
            raise ValueError("Un nœud interne attend un ou deux enfants")
        elif not visite:
            parcours.append((t, True))
            parcours.extend((enfant, False) for enfant in reversed(t))
            continue
        else:
            enfants = tuple(racines[-len(t):])
            del racines[-len(t):]
            interieur = set().union(*(noeuds[i].interieur for i in enfants))
            noeud = Noeud(None, enfants, interieur)
        racines.append(len(noeuds))
        noeuds.append(noeud)
    if len(vues) != len(clauses):
        raise ValueError("Une clause manque dans l'arbre")

    parcours = [(len(noeuds) - 1, set())]
    while parcours:
        i, dehors = parcours.pop()
        noeud = noeuds[i]
        noeud.bord = tuple(sorted(noeud.interieur & dehors))
        for j in noeud.enfants:
            freres = (noeuds[k].interieur for k in noeud.enfants if k != j)
            parcours.append((j, dehors.union(*freres)))
    return noeuds


def calculer(n: int, clauses: Formule, arbre) -> list[Noeud]:
    if n < 0 or any(len(c) > 2 or any(not 1 <= abs(x) <= n for x in c)
                    for c in clauses):
        raise ValueError("Une 2-CNF requiert au plus deux littéraux valides par clause")
    noeuds = decrire(clauses, arbre)
    for noeud in noeuds:
        debut = perf_counter_ns()
        if noeud.feuille is not None:
            c = clause_reduite(clauses[noeud.feuille])
            formule = () if c is None else (c,)
            disponibles = noeud.interieur
        else:
            formule = conjonction(c for j in noeud.enfants for c in noeuds[j].support)
            disponibles = set().union(*(noeuds[j].bord for j in noeud.enfants))
        noeud.mesures = Mesures()
        noeud.support = projeter(formule, disponibles.difference(noeud.bord), noeud.mesures)
        noeud.duree_ns = perf_counter_ns() - debut
    return noeuds
