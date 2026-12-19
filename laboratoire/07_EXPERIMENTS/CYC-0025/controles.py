"""Oracles élémentaires et contrôles de la découverte par paires signées."""

from itertools import combinations, product
import json
from pathlib import Path
from random import Random
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory

from propagation import Propagation, analyser, normaliser_formule


def conflit_par_balayage(formule, hypotheses):
    """Balayer toute la formule jusqu'à saturation, avec un lot d'unités par tour."""
    vrais = set(hypotheses)
    while True:
        if any(-lit in vrais for lit in vrais):
            return True
        unites = set()
        for clause in formule:
            if vrais.intersection(clause):
                continue
            reste = {lit for lit in clause if -lit not in vrais}
            if not reste:
                return True
            if len(reste) == 1:
                unites.update(reste)
        if unites <= vrais:
            return False
        vrais.update(unites)


def reference(formule, premier_tour):
    paires = {c for c in formule if len(c) == 2}
    cooccurrentes = {p for c in formule for p in combinations(c, 2)}
    tours = []
    essais = 0
    while True:
        avant = paires.copy()
        etat = set(formule) | avant
        for a, b in cooccurrentes - avant:
            essais += 1
            if conflit_par_balayage(etat, (-a, -b)):
                paires.add((a, b))
        tours.append(len(paires - avant))
        if premier_tour or paires == avant:
            return paires, tuple(tours), essais


def parties(noms):
    for k in range(len(noms) + 1):
        yield from map(frozenset, combinations(noms, k))


def oracle_noyau(formule, paires, noms):
    """Énumérer les mots du noyau sans utiliser l'élimination du repéreur."""
    lignes = []
    for clause in formule:
        valides = [p for p in paires if set(p) <= set(clause)]
        for ligne in (valides if len(clause) == 3 and valides else [clause]):
            lignes.append({abs(lit) for lit in ligne})
    noyau = list(d for d in parties(noms) if all(len(d & ligne) % 2 == 0 for ligne in lignes))
    profils = {}
    for n in noms:
        profil = tuple(i for i, d in enumerate(noyau) if n in d)
        if profil:
            profils.setdefault(profil, []).append(n)
    candidats = tuple(sorted(tuple(vs) for vs in profils.values() if set(vs) in noyau))
    dimension = len(noyau).bit_length() - 1
    return len(noms) - dimension, dimension, candidats


def verifier(brutes):
    formule = normaliser_formule(brutes)
    noms = sorted({abs(lit) for c in formule for lit in c})
    modeles = []
    for vrais in parties(noms):
        signes = {n if n in vrais else -n for n in noms}
        if all(signes.intersection(c) for c in formule):
            modeles.append(signes)
    for premier in (False, True):
        attendu, tours, essais = reference(formule, premier)
        r = analyser(brutes, premier_tour=premier)
        assert (r.paires, r.tours, r.essais) == (attendu, tours, essais)
        assert all(s.intersection(p) for s in modeles for p in r.paires)
        assert (r.rang, r.dimension, r.candidats) == oracle_noyau(formule, attendu, noms)
        for cert in r.certificats:
            domaine = set(cert.domaine)
            signes = {n if n in cert.vrais else -n for n in domaine}
            indices = tuple(i for i, c in enumerate(brutes, 1) if any(abs(v) in domaine for v in c))
            assert cert.indices == indices and cert.clauses == tuple(brutes[i - 1] for i in indices)
            assert all(signes.intersection(c) for c in cert.clauses)


def petites_formules():
    catalogue = tuple(product((1, -1), (2, -2), (3, -3)))
    comptes = 0
    for k in range(len(catalogue) + 1):
        for formule in combinations(catalogue, k):
            verifier(formule)
            comptes += 1
    generateur = Random(25)
    catalogue = [tuple(n * s for n, s in zip(noms, signes))
                 for k in (1, 2, 3) for noms in combinations(range(1, 6), k)
                 for signes in product((-1, 1), repeat=k)]
    for _ in range(128):
        verifier(generateur.sample(catalogue, generateur.randrange(18)))
    return dict(sous_formules_ternaires=comptes, formules_mixtes=128)


def cas_particuliers():
    for f in ((), ((),), ((1, -1, 2),), ((1, 1), (1, 2, 3)),
              ((1,), (-1,), (1, 2, 3)), ((), (1, 2, 3)),
              ((1, 2), (7, -7, 1), (7, -7, -1))):
        verifier(f)
    assert Propagation(()).conflit((1, -1))
    assert not Propagation(()).conflit((1, 1))
    assert analyser(((1, 2),)).tours == (0,)
    assert analyser(((1, 2),)).essais == 0
    assert analyser(((), (1, 2, 3))).paires == {(1, 2), (1, 3), (2, 3)}

    # Une paire qui ne coexiste qu'une fois est acquise par une chaîne externe.
    formule = ((1, 2, 3), (1, 4), (-4, 2))
    verifier(formule)
    r = analyser(formule)
    assert sum(1 for c in formule if {1, 2} <= set(c)) == 1
    assert (1, 2) in r.paires

    # Le gain du deuxième passage doit être retardé en mode synchrone.
    formule = ((-2, 4, -6), (2, 4, 5), (-2, 5, 6), (1, 2, -4), (-1, 3, 5), (1, -2, -4))
    verifier(formule)
    assert analyser(formule).tours == (2, 1, 0)
    assert analyser(formule, premier_tour=True).tours == (2,)

    # Une occurrence dupliquée ne change ni les sondes ni la géométrie.
    # Une tautologie brute peut en revanche imposer un signe à un nom actif.
    brutes = ((1, 2), (2, 1, 2), (1, 2), (7, -7, -1), ())
    verifier(brutes)
    r = analyser(brutes)
    cert, = r.certificats
    assert cert.indices == (1, 2, 3, 4) and cert.vrais == (2,)
    simple = analyser(((1, 2), ()))
    assert (r.paires, r.tours, r.essais, r.candidats) == (
        simple.paires, simple.tours, simple.essais, simple.candidats)
    assert len(analyser(((1, 2), (3, 4))).certificats) == 2

    # Le troisième nom disparaît des lignes après raccourcissement, mais sa
    # colonne active doit survivre dans la vue et dans le calcul du profil.
    verifier(((1, 2, 3), (1, 2)))
    assert (3,) in analyser(((1, 2, 3), (1, 2))).candidats


def dimacs_cli():
    a, b = 10**18 + 1, 10**21 + 3
    outil = Path(__file__).with_name("propagation.py")
    with TemporaryDirectory() as tmp:
        chemin = Path(tmp) / "creux.cnf"
        chemin.write_text(f"p cnf {b} 3\n{a} {b} 0\n0\n-{a} {b} 0\n")
        for options in ([], ["--premier-tour"]):
            r = json.loads(check_output([sys.executable, "-B", outil, "--cnf", chemin, *options]))
            cert, = r["certificats"]
            assert cert["domaine"] == [a, b] and b in cert["vrais"]
            assert cert["indices_clauses_base_un"] == [1, 3]
            assert (r["rang"], r["dimension"], r["essais"]) == (1, 1, 0)
    return [a, b]


if __name__ == "__main__":
    cas_particuliers()
    print(json.dumps(dict(**petites_formules(), cas_particuliers="validés",
                          noms_creux=dimacs_cli()), indent=2, ensure_ascii=False))
