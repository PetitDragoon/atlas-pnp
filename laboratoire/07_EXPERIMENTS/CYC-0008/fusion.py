"""Projection exacte en CNF sur le bord, avec test de largeur et témoins."""

from dataclasses import dataclass
from itertools import chain
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0006"))
from executer import geometrie
from regle import selectionner
from supports import FAUX, conjonction

Clause = tuple[int, ...]
Formule = tuple[Clause, ...]


def normaliser(clause) -> Clause | None:
    lits = set(clause)
    if any(-v in lits for v in lits):
        return None
    return tuple(sorted(lits))


def satisfait(formule: Formule, vrais: frozenset[int]) -> bool:
    return all(any((abs(v) in vrais) == (v > 0) for v in c) for c in formule)


@dataclass(frozen=True)
class Etat:
    bord: tuple[int, ...]
    cnf: Formule
    statut: str
    vrai: frozenset[int] | None = None
    faux: frozenset[int] | None = None


def certifier(bord, formule: Formule) -> Etat:
    """Un mot est l'ensemble de ses coordonnées vraies, sur le bord nommé."""
    if not formule or formule == FAUX:
        return Etat(bord, formule, "vrai" if not formule else "faux")
    signes = {v for c in formule for v in c}
    candidats = (frozenset(bord), frozenset(),
                 frozenset(v for v in signes if v > 0 and -v not in signes))
    for mot in candidats:
        if satisfait(formule, mot):
            autre = frozenset(-v for v in formule[0] if v < 0)
            return Etat(bord, formule, "non_constant", mot, autre)
    return Etat(bord, formule, "indetermine")


@dataclass(frozen=True)
class Refus:
    noeud: int
    pivot: int
    positive: Clause
    negative: Clause
    resolvante: Clause


@dataclass
class Travail:
    noeuds: int = 0
    pivots: int = 0
    paires: int = 0
    clauses_lues_aux_pivots: int = 0
    pic_clauses: int = 0


def projeter(formule, oubliees, indice, travail):
    for pivot in sorted(oubliees):
        if not formule or formule == FAUX:
            break
        gardees, positives, negatives = [], [], []
        travail.pivots += 1
        travail.clauses_lues_aux_pivots += len(formule)
        for c in formule:
            if pivot in c:
                positives.append(c)
            elif -pivot in c:
                negatives.append(c)
            else:
                gardees.append(c)
        for a in positives:
            for b in negatives:
                travail.paires += 1
                r = normaliser(chain((v for v in a if v != pivot),
                                     (v for v in b if v != -pivot)))
                if r is None:
                    continue
                if not r:
                    return FAUX
                if len(r) > 3:
                    return Refus(indice, pivot, a, b, r)
                gardees.append(r)
        formule = conjonction(gardees)
    return formule


def calculer(clauses, plan=None):
    """Le plan facultatif permet la comparaison des mêmes nœuds entre moteurs."""
    clauses = tuple(tuple(c) for c in clauses)
    if any(len(c) > 3 or 0 in c for c in clauses):
        raise ValueError("Chaque clause doit avoir au plus trois littéraux entiers non nuls.")
    if plan is None:
        plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    etats = []
    travail = Travail()
    for i, (g, d) in enumerate(plan.noeuds):
        if g < 0:
            clause = normaliser(clauses[d])
            f = () if clause is None else (clause,)
        else:
            f = conjonction(chain(etats[g].cnf, etats[d].cnf))
        travail.noeuds += 1
        bord = geo.variables(geo.bords[i])
        oubliees = geo.variables(geo.domaines[i] & ~geo.bords[i])
        sortie = projeter(f, oubliees, i, travail)
        if isinstance(sortie, Refus):
            return plan, etats, travail, sortie
        etats.append(certifier(bord, sortie))
        travail.pic_clauses = max(travail.pic_clauses, len(sortie))
    return plan, etats, travail, None
