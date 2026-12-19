"""Rejouer sur les valeurs répétées le contrôle du contradicteur de CYC-0001."""

import json
from itertools import combinations, product
from pathlib import Path


def comptes(liste, a, b):
    return [sum(x in ensemble for x in liste) for ensemble in (a, b, a | b, a & b)]


def verifier():
    chemin = Path(__file__).with_name("DATA") / "positions.json"
    for cas in json.loads(chemin.read_text()):
        if comptes(cas["liste"], set(cas["a"]), set(cas["b"])) != cas["comptes"]:
            raise ArithmeticError(cas)
    alphabet = "abc"
    ensembles = [set(s) for n in range(4) for s in combinations(alphabet, n)]
    total = repetitions = erreurs_naives = 0
    for n in range(6):
        for liste in product(alphabet, repeat=n):
            for a, b in product(ensembles, repeat=2):
                ca, cb, union, intersection = comptes(liste, a, b)
                if ca + cb != union + intersection:
                    raise ArithmeticError((liste, a, b))
                total += 1
                repetitions += len(set(liste)) < n
                erreurs_naives += ca + cb != union
    return dict(triplets=total, avec_repetitions=repetitions, erreurs_naives=erreurs_naives)


if __name__ == "__main__":
    print(json.dumps(verifier(), indent=2))
