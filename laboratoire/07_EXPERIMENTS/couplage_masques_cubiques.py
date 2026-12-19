"""CYC-0022. Produire et vérifier les couplages et couvertures à n=m=4."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from classes_additives_profils import etages


def certificat_classe(bas: set[int], masques: list[int]):
    # Une classe fixe la différence entre les tranches x₄=0 et x₄=1.
    voisins = {
        x: [x ^ g for g in masques if x ^ g in bas]
        for x in sorted(bas) if x.bit_count() % 2
    }
    partenaire = {}

    def augmenter(x, vus):
        for y in voisins[x]:
            if y in vus:
                continue
            vus.add(y)
            if y not in partenaire or augmenter(partenaire[y], vus):
                partenaire[y] = x
                return True
        return False

    for x in voisins:
        augmenter(x, set())

    impairs_atteints = set(voisins) - set(partenaire.values())
    pile = list(impairs_atteints)
    pairs_atteints = set()
    while pile:
        for y in voisins[pile.pop()]:
            if y in pairs_atteints:
                continue
            pairs_atteints.add(y)
            x = partenaire[y]
            if x not in impairs_atteints:
                impairs_atteints.add(x)
                pile.append(x)
    couverture = (set(voisins) - impairs_atteints) | pairs_atteints
    return sorted((x, y) for y, x in partenaire.items()), sorted(couverture)


def verifier(classe, masques, paires, couverture):
    """La couverture majore tout couplage. Les arêtes disjointes atteignent ce majorant."""
    sommets = set(couverture)
    assert sommets <= classe and len(sommets) == len(paires)
    assert len({v for paire in paires for v in paire}) == 2 * len(paires)
    for x, y in paires:
        assert x in classe and y in classe and x.bit_count() % 2 and (x ^ y) in masques
    for x in classe:
        for g in masques:
            if (x ^ g) in classe:
                assert x in sommets or (x ^ g) in sommets


def experience(destination):
    fonctions = dict(etages(4, 4))[4]
    classes = defaultdict(set)
    for f in fonctions:
        classes[(f & 255) ^ (f >> 8)].add(f & 255)
    deux_portes = dict(etages(3, 2))[2]
    corrections = {
        "monôme": [128],
        "mintermes": [1 << j for j in range(8)],
        "deux_portes": sorted(g for g in deux_portes if g.bit_count() % 2),
    }
    assert len(corrections["deux_portes"]) == 64
    certificats = {}
    for nom, masques in corrections.items():
        temoins = {}
        total = 0
        for signature, bas in sorted(classes.items()):
            paires, couverture = certificat_classe(bas, masques)
            verifier(bas, masques, paires, couverture)
            total += len(paires)
            temoins[signature] = {"paires": paires, "couverture": couverture}
        certificats[nom] = {"masques": masques, "classes": temoins}
        reste = len(fonctions) - 2 * total
        print(f"{nom} : masques={len(masques)}, paires={total}, reste={reste}, "
              f"seuil={4 * reste <= len(fonctions)}")
    desequilibre_classes = sum(abs(sum((-1)**x.bit_count() for x in bas))
                               for bas in classes.values())
    print(f"classes={len(classes)}, fonctions={len(fonctions)}, "
          f"somme_des_écarts_absolus={desequilibre_classes}")
    if destination:
        destination.write_text(json.dumps(certificats, ensure_ascii=False) + "\n",
                               encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificat", type=Path)
    experience(parser.parse_args().certificat)
