"""Oracles indépendants pour le choix de chaque domaine et le solveur 2-SAT."""

from itertools import combinations, product
from random import Random

from reduction import reduire, verifier_domaine


def mots(noms):
    for bits in product((False, True), repeat=len(noms)):
        yield {x if bit else -x for x, bit in zip(noms, bits)}


def incidentes(formule, domaine):
    signes = set(domaine) | {-x for x in domaine}
    return {c for c in formule if signes.intersection(c)}


def temoin_brut(clauses, domaine):
    return next((mot for mot in mots(domaine)
                 if all(mot.intersection(c) for c in clauses)), None)


def composantes_oracle(formule, prives):
    # Comparer directement les deux clauses et fusionner les blocs par leurs noms.
    partition = [{v} for v in prives]
    ternaires = [set(c) for c in formule if len(c) == 3]
    for gauche, droite in combinations(ternaires, 2):
        communs = gauche & droite
        if len(communs) != 2:
            continue
        x, = gauche - communs
        y, = droite - communs
        noms = set(map(abs, communs))
        if abs(x) == abs(y) or not noms <= prives:
            continue
        joints = [bloc for bloc in partition if noms & bloc]
        partition = [bloc for bloc in partition if bloc not in joints]
        partition.append(set.union(*joints))
    return [tuple(sorted(bloc)) for bloc in partition if len(bloc) >= 2]


def prochain_oracle(formule, bord, elargi):
    prives = {abs(v) for c in formule for v in c} - bord
    petits = [(x,) for x in sorted(prives)] + list(combinations(sorted(prives), 2))
    groupes = [("petit", petits)]
    if elargi:
        groupes.append(("composante", composantes_oracle(formule, prives)))
    for methode, domaines in groupes:
        eligibles = []
        for domaine in domaines:
            touchees = incidentes(formule, domaine)
            if methode == "composante" and any(set(map(abs, c)) <= set(domaine)
                                               for c in touchees if len(c) == 3):
                continue
            if temoin_brut(touchees, domaine) is not None:
                eligibles.append((-len(touchees), domaine))
        if eligibles:
            return methode, min(eligibles)[1]
    return None


def verifier_tour_par_tour(clauses, bord):
    depart = {tuple(sorted(set(c))) for c in clauses if all(-v not in c for v in c)}
    noms = {abs(v) for c in depart for v in c} | bord
    for elargi in (False, True):
        residu, certificats = reduire(clauses, bord, elargi=elargi)
        courant = set(depart)
        for cert in certificats:
            assert (cert.methode, cert.domaine) == prochain_oracle(courant, bord, elargi)
            assert set(cert.vrais) <= set(cert.domaine)
            affectation = {v if v in cert.vrais else -v for v in cert.domaine}
            touchees = incidentes(courant, cert.domaine)
            assert set(cert.clauses) == touchees
            assert all(affectation.intersection(c) for c in touchees)
            courant -= touchees
        assert prochain_oracle(courant, bord, elargi) is None
        assert residu == tuple(sorted(courant))
        for mot in mots(sorted(bord)):
            def extensible(formule):
                return any(all((mot | extension).intersection(c) for c in formule)
                           for extension in mots(sorted(noms - bord)))
            assert extensible(depart) == extensible(residu)


def verifier_deux_sat():
    domaine = (1, 2)
    clauses = [(-1,), (1,), (-2,), (2,), (-1, -2), (-1, 2), (1, -2), (1, 2)]
    for masque in range(1 << len(clauses)):
        essai = [c for i, c in enumerate(clauses) if masque & (1 << i)]
        cert = verifier_domaine(essai, domaine)
        actif = {abs(v) for c in essai for v in c} == set(domaine)
        assert (cert is not None) == (actif and temoin_brut(essai, domaine) is not None)
        if cert is not None:
            mot = {v if v in cert.vrais else -v for v in domaine}
            assert all(mot.intersection(c) for c in essai)
    # Forcer un parcours plus profond que la limite de récursion de Python.
    domaine = tuple(range(1, 2001))
    chaine = [(1,)] + [(-x, x + 1) for x in domaine[:-1]]
    assert verifier_domaine(chaine, domaine).vrais == domaine
    assert verifier_domaine([*chaine, (-2000,)], domaine) is None


def campagne():
    verifier_deux_sat()
    anneau = [(-i, j) for i, j in [(1, 2), (2, 3), (3, 1)]]
    for tiers, composante_attendue in [((4, 5), True), ((4, -4), False)]:
        clauses = [(*paire, z) for paire in anneau for z in tiers]
        verifier_tour_par_tour(clauses, {4, 5})
        assert not reduire(clauses, {4, 5}, elargi=False)[1]
        certs = reduire(clauses, {4, 5})[1]
        assert bool(certs) == composante_attendue
        if certs:
            assert len(certs) == 1 and certs[0].domaine == (1, 2, 3)
            assert certs[0].methode == "composante"
            trop_large = [*clauses, (1, 2, 3)]
            assert verifier_domaine(trop_large, (1, 2, 3)) is None
            assert not reduire(trop_large, {4, 5})[1]

    ex_aequo = [(1, -2), (-1, -2), (-2, 3)]
    assert reduire(ex_aequo, {3})[1][0].domaine == (1, 2)
    verifier_tour_par_tour(ex_aequo, {3})
    verifier_tour_par_tour([(), (1, -1), (-2, -2), (-2,), (3, 4)], {3, 10})
    verifier_tour_par_tour([], {1, 2})

    alea = Random(19)
    for _ in range(300):
        n = alea.randint(1, 6)
        clauses = [tuple(alea.choice((-1, 1)) * alea.randint(1, n)
                         for _ in range(alea.choice((1, 2, 3, 3))))
                   for _ in range(alea.randrange(20))]
        bord = {v for v in range(1, n + 1) if alea.randrange(3) == 0}
        verifier_tour_par_tour(clauses, bord)
    print("OK · 256 formules 2-SAT, chaîne de 2 000 noms, deux modes sur "
          "300 formules aléatoires et cas ciblés.")


if __name__ == "__main__":
    campagne()
