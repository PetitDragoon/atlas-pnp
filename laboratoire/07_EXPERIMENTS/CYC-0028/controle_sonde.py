"""Comparer la sonde au calcul direct sur de petites formules."""

from itertools import product
import json
from random import Random

from sonde import Sonde


def oracle(clauses, hypotheses):
    """Réécrire littéralement les clauses, puis essayer tous les mots du noyau binaire."""
    formule = [frozenset(c) for c in clauses]
    formule = [c for c in formule if not any(-lit in c for lit in c)]
    formule.extend(frozenset((lit,)) for lit in hypotheses)
    while True:
        if frozenset() in formule:
            return True
        unite = next((next(iter(c)) for c in formule if len(c) == 1), None)
        if unite is None:
            break
        formule = [c - {-unite} for c in formule if unite not in c]
    courtes = [c for c in formule if len(c) <= 2]
    noms = sorted({abs(lit) for c in courtes for lit in c})
    for mot in product((False, True), repeat=len(noms)):
        signes = {nom if bit else -nom for nom, bit in zip(noms, mot)}
        if all(c & signes for c in courtes):
            return False
    return True


def comparer(clauses, hypotheses):
    sonde = Sonde(clauses)
    conflits = 0
    for essai in hypotheses:
        reference = oracle(clauses, essai)
        valeur = sonde.conflit(essai)
        assert valeur == reference, (clauses, essai, reference, valeur)
        conflits += valeur
    return len(hypotheses), conflits


def verifier():
    catalogue = [(1,), (-1,), (2,), (-2,), (1, 2), (1, -2), (-1, 2), (-1, -2)]
    hypotheses = [tuple(v for v in (a, b) if v)
                  for a, b in product((0, 1, -1), (0, 2, -2))]
    mesures = []
    for selection in product((False, True), repeat=len(catalogue)):
        clauses = [c for c, garder in zip(catalogue, selection) if garder]
        mesures.append(comparer(clauses, hypotheses))
    bilan = {"binaires_exhaustives": dict(formules=len(mesures),
                                           sondes=sum(n for n, _ in mesures),
                                           conflits=sum(k for _, k in mesures))}

    # Une incompatibilité purement ternaire n'est pas un conflit de la relaxation.
    huit = tuple(product((1, -1), (2, -2), (3, -3)))
    quatre = tuple(product((2, -2), (3, -3)))
    fixes = [
        ((), (), False), (((),), (), True), ((), (5, -5), True),
        (((1, -1), (1, 1), (1, 1)), (-1,), True),
        (huit, (), False), (huit, (1,), True),
        (((1,), (-1, -4), *((4, *p) for p in quatre)), (), True),
        (((10**12, 2), (-2,)), (-10**12,), True),
    ]
    for clauses, essai, attendu in fixes:
        assert oracle(clauses, essai) == Sonde(clauses).conflit(essai) == attendu
    bilan["cas_cibles"] = dict(sondes=len(fixes), conflits=sum(c for _, _, c in fixes))

    graine = 28001
    alea = Random(graine)
    mesures = []
    for _ in range(400):
        noms = tuple(range(1, alea.randint(3, 6) + 1))
        signes = (*noms, *(-v for v in noms))
        clauses = [tuple(alea.choices(signes, k=alea.choice((1, 2, 3, 3, 3))))
                   for _ in range(alea.randrange(18))]
        essais = [tuple(alea.choices(signes, k=alea.randrange(4))) for _ in range(12)]
        mesures.append(comparer(clauses, essais))
    bilan["mixtes_aleatoires"] = dict(graine=graine, formules=len(mesures),
                                       sondes=sum(n for n, _ in mesures),
                                       conflits=sum(k for _, k in mesures))
    return bilan


if __name__ == "__main__":
    print(json.dumps(verifier(), ensure_ascii=False, indent=2))
