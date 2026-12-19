"""Vérifier aux deux extrémités une famille de 2^75 ensembles d'ajouts."""

from itertools import chain
import json
from pathlib import Path

from minimales import analyser_minimales, normaliser_formule, sous_clauses
from propagation import lire_dimacs


def reduites(clause, analyse):
    return set(sous_clauses(clause, analyse.unites, analyse.paires))


def campagne():
    source = Path(__file__).resolve().parents[1] / "CYC-0021" / "tore-ternaire.cnf"
    initiale = lire_dimacs(source)
    domaine = tuple(range(11, 36))
    catalogue = [(a, b, h) for a, b in ((-1, 7), (1, -8), (7, -8)) for h in domaine]
    assert len({frozenset(map(abs, c)) for c in catalogue}) == 75
    bas = analyser_minimales(initiale)
    haut = analyser_minimales(initiale + catalogue)
    assert bas.unites == haut.unites == {4, 7} and bas.paires <= haut.paires
    addition = haut.paires - bas.paires
    assert addition == {(-8, 7)}
    # Chaque sous-clause minimale au sommet est déjà disponible à la base.
    # La monotonie des conflits unitaires couvre tous les états intermédiaires.
    for c in normaliser_formule(initiale + catalogue):
        assert reduites(c, bas) == reduites(c, haut)
    vue_base = set(chain.from_iterable(reduites(c, bas) for c in normaliser_formule(initiale)))
    ajouts_reduits = set(chain.from_iterable(reduites(c, bas) for c in normaliser_formule(catalogue)))
    assert ajouts_reduits == {(7,), (-8, 1)} and ajouts_reduits <= vue_base
    assert (bas.rang, bas.dimension, bas.candidats) == (haut.rang, haut.dimension, haut.candidats)
    assert {c.domaine for c in bas.certificats} == {domaine} == {c.domaine for c in haut.certificats}
    for formule in (initiale, initiale + catalogue):
        touchees = [c for c in formule if any(abs(lit) in domaine for lit in c)]
        assert all(any(lit in domaine for lit in c) for c in touchees)
        assert len(touchees) == 250 + len(formule) - len(initiale)
    # Une unité ne rend pas superflue une paire qui ne contient pas son littéral.
    assert set(sous_clauses((1, 2, 3), {1}, {(1, 2), (2, 3)})) == {(1,), (2, 3)}
    return dict(supports_distincts=len(catalogue), nombre_de_sous_familles=str(2**len(catalogue)),
                unites=sorted(bas.unites), paires_base=len(bas.paires), paires_sommet=len(haut.paires),
                paires_supplementaires=sorted(addition), lignes_ajoutees_deja_presentes=sorted(ajouts_reduits),
                rang=bas.rang, dimension=bas.dimension, tailles_candidates=list(map(len, bas.candidats)),
                tailles_certifiees=[len(c.domaine) for c in haut.certificats],
                retrait_min=len(bas.certificats[0].indices), retrait_max=len(haut.certificats[0].indices))


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
