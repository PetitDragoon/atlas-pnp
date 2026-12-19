"""Vérifier le bord d'un bucket de parités, sans matérialiser sa grande table."""

from itertools import combinations, product
from random import Random

from regle import selectionner


def parites(n: int) -> tuple[tuple[int, ...], ...]:
    clauses = []
    for z, (x, y) in enumerate(combinations(range(1, n + 1), 2), n + 1):
        clauses.extend(((x, y, -z), (x, -y, z), (-x, y, z), (-x, -y, -z)))
    return tuple(clauses)


def verifier(n: int, graine: int | None = None) -> tuple:
    if n < 4:
        raise ValueError("Le test du premier pivot public suppose n ≥ 4.")
    clauses = parites(n)
    publics = set(range(1, n + 1))
    if graine is not None:
        rng = Random(graine)
        noms = sorted({abs(v) for c in clauses for v in c})
        permutation = dict(zip(noms, rng.sample(noms, len(noms))))
        publics = {permutation[v] for v in publics}
        clauses = [tuple(permutation[abs(v)] if v > 0 else -permutation[abs(v)]
                         for v in rng.sample(c, len(c))) for c in clauses]
        rng.shuffle(clauses)

    plan = selectionner(clauses)
    i = next(i for i, v in enumerate(plan.ordre) if v in publics)
    assert i == n * (n - 1) // 2
    pivot = plan.ordre[i]
    dedans = [frozenset(map(abs, c)) for c in clauses if pivot in map(abs, c)]
    dehors = [frozenset(map(abs, c)) for c in clauses if pivot not in map(abs, c)]
    bord = set.union(set(), *dedans) & set.union(set(), *dehors)
    assert bord == publics - {pivot}

    # Le nœud réellement renvoyé doit contenir toutes et seulement les feuilles
    # du pivot. Deux compteurs suffisent pour le retrouver dans l'arbre entier.
    compteurs = []
    for g, d in plan.noeuds:
        if g < 0:
            compteurs.append((1, int(pivot in map(abs, clauses[d]))))
        else:
            a, b = compteurs[g]
            c, e = compteurs[d]
            compteurs.append((a + c, b + e))
    assert compteurs.count((len(dedans), len(dedans))) == 1
    # Contrôle local indépendant du générateur. Pour chaque couple public,
    # on essaie les deux valeurs privées dans les quatre clauses d'origine.
    groupes = {}
    for c in clauses:
        z, = set(map(abs, c)) - publics
        groupes.setdefault(z, []).append(c)
    for z, quartet in groupes.items():
        x, y = sorted(set(map(abs, quartet[0])) - {z})
        for a, b in product((False, True), repeat=2):
            admises = []
            for h in (False, True):
                mot = {x: a, y: b, z: h}
                if all(any(mot[abs(v)] == (v > 0) for v in c) for c in quartet):
                    admises.append(h)
            assert admises == [a ^ b]
    return n, graine, len(clauses), plan.methode, plan.seuil, plan.taille_coeur, len(bord), 1 << len(bord)


if __name__ == "__main__":
    print("publics graine clauses choix k cœur bord cellules_toutes_vraies")
    for n in (4, 8, 16, 24, 40, 64, 128):
        for graine in (None, 406):
            print(*verifier(n, graine))
