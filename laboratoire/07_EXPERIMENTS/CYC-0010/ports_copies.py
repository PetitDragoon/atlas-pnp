"""Un port copié empêche la condensation par quatre occurrences identiques."""

from itertools import combinations, product
from random import Random

from masquage import condenser, construire, feuilles, geometrie, localiser, sat, selectionner
from moteur import compiler_noeud


def instance(n, renommer):
    chaine = construire(n)
    x, a = chaine.x, chaine.a
    model = set((*x, a, *chaine.privees[1::2]))
    bloc = []
    frais = 2 * n + 1
    for j in sorted(chaine.bloc):
        clause = chaine.clauses[j]
        if len(clause) < 3:
            bloc.append(clause)
            continue
        u, v, w = clause
        t, s, copie = range(frais, frais + 3)
        frais += 3
        bloc.extend(((u, t, s), (v, t, -s), (w, -t, copie), (w, -t, -copie),
                     (-s, copie), (s, -copie)))
        choix = next(i for i, lit in enumerate(clause) if (abs(lit) in model) == (lit > 0))
        if choix == 1:
            model.update((s, copie))
        if choix == 2:
            model.add(t)
    noms_bloc = frais - 1
    clique = (*x, a, *range(frais, frais + noms_bloc - n))
    model.update(clique)
    form = [(c, True) for c in bloc] + [(c, False) for c in combinations(clique, 2)]
    noms = list(range(1, max(clique) + 1))
    if renommer:
        rng = Random(202610 + n)
        rng.shuffle(noms)
        rng.shuffle(form)

    def image(lit):
        return noms[abs(lit) - 1] * (1 if lit > 0 else -1)

    clauses = tuple(tuple(map(image, c)) for c, _ in form)
    return (clauses, frozenset(i for i, (_, dedans) in enumerate(form) if dedans),
            tuple(map(image, (*x, a))), set(map(image, model)))


def verifier(n, renomme):
    clauses, bloc, frontiere, model = instance(n, renomme)
    assert all(any((abs(lit) in model) == (lit > 0) for lit in c) for c in clauses)
    plan = selectionner(clauses)
    i = localiser(plan, bloc)
    assert feuilles(plan, i) == bloc
    geo = geometrie(clauses, plan)
    assert set(geo.variables(geo.bords[i])) == set(frontiere)
    locales = [clauses[j] for j in sorted(bloc)]
    contraction, nombre, _ = condenser(locales, set(frontiere))
    assert nombre == 0 and contraction == locales
    res = compiler_noeud(clauses, plan, geo, i)
    assert res.statut == "refus" and res.stats["paquets"] == 4 * (n - 1)
    assert res.stats["clauses_mixtes"] == 16 * (n - 1) + 1
    mots = 0
    if n <= 4:
        for bits in product((False, True), repeat=n + 1):
            assert sat(locales, dict(zip(frontiere, bits))) == (bits[-1] or sum(bits[:-1]) % 2 == 0)
            mots += 1
    return (n, "R" if renomme else "I", len(clauses), i, len(locales),
            res.stats["paquets"], nombre, res.statut, mots)


if __name__ == "__main__":
    print("n présentation clauses nœud feuilles égalités paires statut clés_oracle")
    for n in (3, 4, 8, 16):
        for renomme in (False, True):
            print(*verifier(n, renomme))
