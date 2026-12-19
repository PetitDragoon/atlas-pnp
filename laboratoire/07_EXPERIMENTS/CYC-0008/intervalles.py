"""Fusionner les supports de triplets positifs stockés en intervalles lexicographiques."""

from dataclasses import dataclass
from itertools import chain, combinations
from random import Random

from fusion import calculer, geometrie, selectionner
from choix import Plan

Triplet = tuple[int, int, int]


def suivant(t: Triplet, b: int) -> Triplet | None:
    i, j, k = t
    if k + 1 < b:
        return i, j, k + 1
    if j + 2 < b:
        return i, j + 1, j + 2
    if i + 3 < b:
        return i + 1, i + 2, i + 3
    return None


@dataclass(frozen=True)
class Intervalles:
    bord: tuple[int, ...]
    plages: tuple[tuple[Triplet, Triplet], ...]

    def clauses(self):
        for debut, fin in self.plages:
            t = debut
            while True:
                yield tuple(self.bord[i] for i in t)
                if t == fin:
                    break
                t = suivant(t, len(self.bord))


def comprimer(bord, clauses):
    rang = {v: i for i, v in enumerate(bord)}
    # Une clause rencontrant une variable privée est satisfaite en la mettant à 1.
    gardees = sorted({tuple(rang[v] for v in c) for c in clauses if all(v in rang for v in c)})
    plages = []
    for t in gardees:
        if plages and suivant(plages[-1][1], len(bord)) == t:
            plages[-1] = plages[-1][0], t
        else:
            plages.append((t, t))
    return Intervalles(bord, tuple(plages))


def fusionner(clauses, plan):
    if any(len(c) != 3 or len(set(c)) != 3 or min(c) <= 0 for c in clauses):
        raise ValueError("Ce codage spécialisé attend trois variables positives distinctes par clause.")
    geo = geometrie(clauses, plan)
    etats = []
    for i, (g, d) in enumerate(plan.noeuds):
        if g < 0:
            source = (tuple(sorted(clauses[d])),)
        else:
            source = chain(etats[g].clauses(), etats[d].clauses())
        etats.append(comprimer(geo.variables(geo.bords[i]), source))
    return etats


def verifier(n, graine):
    clauses = list(combinations(range(1, n + 1), 3))
    if graine is not None:
        rng = Random(graine)
        noms = rng.sample(range(1, 3 * n + 1), n)
        clauses = [tuple(noms[v-1] for v in rng.sample(c, 3)) for c in clauses]
        rng.shuffle(clauses)
    plan = selectionner(clauses)
    etats = fusionner(clauses, plan)
    _, reference, _, refus = calculer(clauses, plan)
    assert refus is None
    decodees = 0
    for i, (g, d) in enumerate(plan.noeuds):
        e = etats[i]
        assert e.bord == reference[i].bord and tuple(e.clauses()) == reference[i].cnf
        assert len(e.plages) <= 1
        if g >= 0:
            decodees += len(reference[g].cnf) + len(reference[d].cnf)
    return n, graine, len(plan.noeuds), sum(bool(e.plages) for e in etats), decodees


def verifier_plan_disperse():
    clauses = list(combinations(range(1, 5), 3))
    noeuds = ((-1, 0), (-1, 2), (0, 1), (-1, 1), (-1, 3), (3, 4), (2, 5))
    plan = Plan("dense", noeuds, (), None, 0.0)
    gauche = fusionner(clauses, plan)[2]
    assert gauche.bord == (1, 2, 3, 4) and len(gauche.plages) == 2
    assert tuple(gauche.clauses()) == ((1, 2, 3), (1, 3, 4))


if __name__ == "__main__":
    verifier_plan_disperse()
    print("n graine nœuds supports_avec_un_intervalle clauses_décodées_en_fusion")
    for taille in (5, 8, 16, 24, 32, 48):
        for graine in (None, 408):
            print(*verifier(taille, graine), flush=True)
