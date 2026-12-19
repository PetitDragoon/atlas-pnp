"""Oracles exhaustifs sur petites matrices et domaines du repéreur CYC-0021."""

from itertools import combinations, permutations, product
import json
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory

from incidence import certifier, chercher, lire_dimacs, profils_structurels


def sous_ensembles(noms):
    for taille in range(len(noms) + 1):
        yield from map(frozenset, combinations(noms, taille))


def oracle_profils(clauses):
    """Énumérer le noyau sans élimination. Un profil donne tous ses mots témoins."""
    lignes = [{abs(lit) for lit in c} for c in clauses if all(-lit not in c for lit in c)]
    noms = sorted(set().union(*lignes))
    noyau = [d for d in sous_ensembles(noms) if all(len(d & l) % 2 == 0 for l in lignes)]
    classes = {}
    for nom in noms:
        profil = tuple(i for i, d in enumerate(noyau) if nom in d)
        if profil:
            classes.setdefault(profil, []).append(nom)
    groupes = tuple(sorted(map(tuple, classes.values())))
    centres = tuple(d for d in groupes if frozenset(d) in noyau)
    dimension = len(noyau).bit_length() - 1
    assert len(noyau) == 2 ** dimension
    return len(noms) - dimension, dimension, groupes, centres


def oracle_signe(clauses, domaine):
    noms = set(domaine)
    indices = tuple(i for i, c in enumerate(clauses, 1) if any(abs(v) in noms for v in c))
    solutions = set()
    for vrais in sous_ensembles(domaine):
        signes = {v if v in vrais else -v for v in noms}
        if all(signes.intersection(clauses[i - 1]) for i in indices):
            solutions.add(vrais)
    return indices, solutions


def verifier_exemple(clauses):
    rang, dimension, _, centres = oracle_profils(clauses)
    r, d, domaines, certificats = chercher(clauses)
    assert (r, d, domaines) == (rang, dimension, centres)
    recus = {c.domaine: c for c in certificats}
    assert len(recus) == len(certificats) and recus.keys() <= set(domaines)
    for domaine in domaines:
        indices, solutions = oracle_signe(clauses, domaine)
        assert bool(solutions) == (domaine in recus)
        if solutions:
            c = recus[domaine]
            assert frozenset(c.vrais) in solutions
            assert c.indices == indices and c.clauses == tuple(clauses[i - 1] for i in indices)
    return tuple(recus)


def matrices():
    compteur = 0
    for n in range(1, 5):
        lignes = [c for k in (1, 2, 3) for c in combinations(range(1, n + 1), k)]
        maximum = len(lignes) if n <= 3 else 4
        for taille in range(maximum + 1):
            for formule in combinations(lignes, taille):
                assert profils_structurels(formule) == oracle_profils(formule)
                compteur += 1
    assert profils_structurels(((1, 2, 3),)) == (1, 2, ((1,), (2,), (3,)), ())
    assert profils_structurels(((1,), (2, 3))) == (2, 1, ((2, 3),), ((2, 3),))
    return compteur


def signes():
    clauses = tuple(product((1, -1), (2, -2)))
    nombre = 0
    for taille in range(5):
        for formule in combinations(clauses, taille):
            verifier_exemple(formule)
            nombre += 1
    assert verifier_exemple(clauses[:3]) == ((1, 2),)
    # Ajouter la quatrième combinaison exclut le dernier modèle sans
    # modifier le noyau : la classe centrée reste présente dans les deux cas.
    assert chercher(clauses[:3])[:3] == chercher(clauses)[:3] == (1, 1, ((1, 2),))
    assert verifier_exemple(clauses) == ()
    return nombre


def degeneres():
    # Le nom 7 est absent après normalisation. Les tautologies qui le
    # contiennent imposent pourtant des valeurs aux noms actifs touchés.
    formules = (
        (),
        ((),),
        ((1, 1), (2, -2)),
        ((1, 1, 2), (-1, 2), (-2, 2, 1), (1, 1, 2), (), (1, 2)),
        ((1, 2), (7, -7, -1)),
        ((1, 2), (7, -7, 1), (7, -7, -1)),
        ((1, 2), (-3, 4), (), (-5, 5)),
    )
    for formule in formules:
        verifier_exemple(formule)
    c, = chercher(formules[3])[-1]
    assert c.indices == (1, 2, 3, 4, 6)
    assert tuple(clause for i, clause in enumerate(formules[3], 1) if i not in c.indices) == ((),)
    c, = chercher(formules[4])[-1]
    assert c.vrais == (2,) and c.indices == (1, 2)
    assert chercher(formules[5])[-1] == ()
    assert len(chercher(formules[6])[-1]) == 2
    assert certifier(((1, 2, 3),), (1, 2, 3)) is None
    return len(formules)


def permutations_signees():
    exemples = (((1, 2), (1, 3, -3)), ((1, 2), (1, -3, 3), (-1, 3, -3)))
    compteur = 0
    for formule in exemples:
        domaines = verifier_exemple(formule)
        for noms in permutations((1, 2, 3)):
            for signes in product((-1, 1), repeat=3):
                image = dict(enumerate((n * s for n, s in zip(noms, signes)), 1))
                formule_image = tuple(tuple(image[abs(v)] * (1 if v > 0 else -1)
                                            for v in reversed(c)) for c in reversed(formule))
                attendus = {tuple(sorted(abs(image[n]) for n in d)) for d in domaines}
                assert set(verifier_exemple(formule_image)) == attendus
                compteur += 1
    return compteur


def dimacs_creux():
    grands = (10**18 + 1, 10**21 + 3)
    bas, haut = grands
    with TemporaryDirectory() as tmp:
        chemin = Path(tmp) / "creux.cnf"
        chemin.write_text(f"p cnf {haut} 3\n{bas} {haut} 0\n0\n-{bas} {haut} 0\n")
        outil = Path(__file__).with_name("incidence.py")
        sortie = json.loads(check_output([sys.executable, "-B", outil, "--cnf", chemin]))
    assert (sortie["rang"], sortie["dimension"]) == (1, 1)
    c, = sortie["certificats"]
    assert c["domaine"] == list(grands) and c["indices_clauses_base_un"] == [1, 3]
    assert haut in c["vrais"]
    return list(grands)


def tores():
    source = tuple(lire_dimacs(Path(__file__).with_name("tore-ternaire.cnf")))
    decalage = max(abs(v) for c in source for v in c)
    rang, dimension, domaines, certificats = chercher(source)
    initial, = certificats
    assert dimension == 1 and domaines == (initial.domaine,) and len(initial.domaine) == 25

    ternaires = tuple(tuple(decalage + 3 * i + j for j in (1, 2, 3)) for i in range(80))
    r, d, centres, resultats = chercher(source + ternaires)
    assert (r, d, centres, resultats) == (rang + 80, 161, domaines, certificats)

    def translater(lit):
        return lit + decalage if lit > 0 else lit - decalage

    copie = tuple(tuple(translater(v) for v in c) for c in source)
    r2, d2, centres2, resultats2 = chercher(source + copie)
    domaine2 = tuple(map(translater, initial.domaine))
    assert (r2, d2, centres2) == (rang * 2, 2, (initial.domaine, domaine2))
    premiere, seconde = resultats2
    assert premiere == initial and seconde.domaine == domaine2
    assert seconde.indices == tuple(i + len(source) for i in initial.indices)
    assert seconde.clauses == tuple(tuple(map(translater, c)) for c in initial.clauses)
    signes = {n if n in seconde.vrais else -n for n in seconde.domaine}
    assert all(signes.intersection(c) for c in seconde.clauses)
    return dict(dimension_avec_80_ternaires=d, certificats_avec_80_ternaires=len(resultats),
                dimension_deux_copies=d2, certificats_deux_copies=len(resultats2))


if __name__ == "__main__":
    print(json.dumps(dict(matrices=matrices(), formules_signees=signes(),
                          exemples_degeneres=degeneres(), presentations=permutations_signees(),
                          noms_creux=dimacs_creux(), tores=tores()), indent=2, ensure_ascii=False))
