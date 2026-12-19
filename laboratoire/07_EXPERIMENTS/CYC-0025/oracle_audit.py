"""Audit indépendant des sous-clauses minimales, du noyau et des retraits bruts."""

from itertools import combinations, product
from random import Random

from minimales import analyser_minimales


def valuations(noms, choix):
    for valeurs in product(choix, repeat=len(noms)):
        yield frozenset(x * v for x, v in zip(noms, valeurs) if v)


def sans_tautologie(clause):
    return all(-l not in clause for l in clause)


def oracle(occurrences):
    formule = {frozenset(c) for c in occurrences if sans_tautologie(c)}
    noms = sorted({abs(l) for c in formule for l in c})
    sondes = {frozenset((s * x,)) for x in noms for s in (-1, 1)}
    sondes.update(frozenset(p) for c in formule for p in combinations(c, 2))
    acquises = sondes & formule
    partielles = tuple(valuations(noms, (-1, 0, 1)))
    tours = []
    while True:
        # Un état clos sans conflit réalise la saturation unitaire des hypothèses
        # ou en est une extension. Il satisfait chaque clause ou y laisse deux choix.
        closes = []
        for vrais in partielles:
            faux = {-l for l in vrais}
            if all(c & vrais or len(c - faux) >= 2 for c in formule | acquises):
                closes.append(faux)
        nouvelles = {s for s in sondes - acquises if not any(s <= f for f in closes)}
        tours.append(tuple(sum(len(s) == k for s in nouvelles) for k in (1, 2)))
        if not nouvelles:
            break
        acquises |= nouvelles
    vue = set()
    for c in formule:
        choix = {s for s in acquises if s <= c} | {c}
        vue.update(s for s in choix if not any(t < s for t in choix))
    lignes = [{abs(l) for l in c} for c in vue]
    noyau = []
    for k in range(len(noms) + 1):
        for d in combinations(noms, k):
            if all(len(ligne.intersection(d)) % 2 == 0 for ligne in lignes):
                noyau.append(set(d))
    formes = {x: tuple(x in d for d in noyau) for x in noms}
    classes = {frozenset(x for x in noms if formes[x] == f)
               for f in formes.values() if any(f)}
    candidats = {d for d in classes if d in noyau}
    return acquises, tuple(tours), vue, len(noyau), candidats


def controle(occurrences):
    r = analyser_minimales(occurrences)
    acquis, tours, vue, taille_noyau, candidats = oracle(occurrences)
    assert {frozenset((l,)) for l in r.unites} | set(map(frozenset, r.paires)) == acquis
    assert r.tours == tours and 2**r.dimension == taille_noyau
    actifs = {abs(l) for c in occurrences if sans_tautologie(c) for l in c}
    assert r.rang + r.dimension == len(actifs)
    assert set(map(frozenset, r.candidats)) == candidats

    noms = sorted({abs(l) for c in occurrences for l in c})
    totales = tuple(valuations(noms, (-1, 1)))
    modeles = {v for v in totales if all(v.intersection(c) for c in occurrences)}
    assert modeles == {v for v in totales if all(v.intersection(c) for c in vue)}
    certificats = {frozenset(c.domaine): c for c in r.certificats}
    assert len(certificats) == len(r.certificats) and certificats.keys() <= candidats
    for d in candidats:
        indices = [i for i, c in enumerate(occurrences) if any(abs(l) in d for l in c)]
        brutes = [occurrences[i] for i in indices]
        restrictions = [{l for l in c if abs(l) in d} for c in brutes]
        nettes = [c for c in restrictions if sans_tautologie(c)]
        possibles = {v for v in valuations(sorted(d), (-1, 1))
                     if all(v.intersection(c) for c in brutes)}
        accepte = (bool(possibles) and all(len(c) <= 2 for c in nettes)
                   and {abs(l) for c in nettes for l in c} == d)
        assert (d in certificats) == accepte
        if accepte:
            cert = certificats[d]
            assert cert.indices == tuple(i + 1 for i in indices)
            assert cert.clauses == tuple(brutes)
            signes = set(cert.vrais) | {-x for x in d.difference(cert.vrais)}
            assert frozenset(signes) in possibles
            dehors = {l for x in noms if x not in d for l in (-x, x)}
            residu = [c for i, c in enumerate(occurrences) if i not in indices]
            assert {v & dehors for v in modeles} == {
                v & dehors for v in totales if all(v.intersection(c) for c in residu)}


def main():
    ternaires = tuple(product((-1, 1), (-2, 2), (-3, 3)))
    for k in range(len(ternaires) + 1):
        for f in combinations(ternaires, k):
            controle(f)
    generateur = Random(251128)
    melange = [tuple(s * x for s, x in zip(signes, variables))
               for k in (1, 2, 3) for variables in combinations(range(1, 6), k)
               for signes in product((-1, 1), repeat=k)]
    melange += [(1, -1, 3), (-4, 5, 4), (2, 2, 3), ()]
    for _ in range(256):
        controle(generateur.choices(melange, k=generateur.randrange(25)))
    particuliers = (
        (), ((),), ((1, -1, 5),), ((1,), (-1,), (2, 3, 4)),
        ((1, 2), (2, 1, 2), (9, -9, -1), ()),
        ((1, 2), (3, 4)), ((1, 2, 3), (1,), (2, 3)),
        ((10**18 + 1, 10**21 + 3),),
    )
    for f in particuliers:
        controle(f)
    print("256 sous-familles ternaires, 256 formules mixtes, 8 cas particuliers conformes.")


if __name__ == "__main__":
    main()
