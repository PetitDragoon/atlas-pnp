"""Exhaustion des masques A,B sur des positions. Écrit un compte rendu JSON."""

import json
from itertools import product


def mesurer(maximum: int = 6) -> dict:
    controles = 0
    erreurs_naives = 0
    premier = None
    for longueur in range(maximum + 1):
        for a, b in product(range(1 << longueur), repeat=2):
            gauche = a.bit_count() + b.bit_count()
            union = (a | b).bit_count()
            recouvrement = (a & b).bit_count()
            if gauche != union + recouvrement:
                raise ArithmeticError((longueur, a, b))
            if gauche != union:
                erreurs_naives += 1
                if premier is None:
                    premier = dict(longueur=longueur, masque_a=a, masque_b=b,
                                   somme=gauche, union=union)
            controles += 1
    return dict(longueur_maximale=maximum, cas=controles, erreurs_identite=0,
                contre_exemples_addition_naive=erreurs_naives, premier=premier)


if __name__ == "__main__":
    print(json.dumps(mesurer(), indent=2, ensure_ascii=False))
