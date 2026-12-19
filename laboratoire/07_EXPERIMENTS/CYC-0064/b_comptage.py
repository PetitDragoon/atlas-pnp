"""Comptage par transfert sur les quatre lignes d'une couche de reseau(4)."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import prod


@lru_cache(maxsize=None)
def lignes(a, b, sens, lecture):
    """Pour chaque masque entrant, multiplicité de chaque masque sortant."""
    lignes_par_entree = [Counter() for _ in range(16)]
    choix = []
    for x in range(4):
        quota = 2 - ((a >> x) & 1)
        choix.append([mot for mot in range(8) if mot.bit_count() == quota
                      and (not lecture or x != 0 or mot & 1)])
    for mots in product(*choix):
        entree = sortie = 0
        for x, mot in enumerate(mots):
            type_zero = mot & 1
            type_un_recu = (mots[(x - sens) % 4] >> 1) & 1
            demande = 2 - ((b >> x) & 1) - type_zero - type_un_recu
            if demande not in (0, 1):
                break
            entree |= demande << x
            sortie |= ((mot >> 2) & 1) << x
        else:
            lignes_par_entree[entree][sortie] += 1
    return tuple(tuple(c.items()) for c in lignes_par_entree)


@lru_cache(maxsize=8192)
def deux_lignes(ligne_1, ligne_2):
    res = []
    for departs in ligne_1:
        arrivees = Counter()
        for milieu, n1 in departs:
            for fin, n2 in ligne_2[milieu]:
                arrivees[fin] += n1 * n2
        res.append(dict(arrivees))
    return tuple(res)


def couche(k, a, b):
    sens = (-1, 1)[k % 2]
    matrices = []
    for j in range(4):
        y = (sens * j) % 4
        matrices.append(lignes((a >> (4 * y)) & 15, (b >> (4 * y)) & 15,
                               sens, k == 0 and y == 0))
    gauche = deux_lignes(*matrices[:2])
    droite = deux_lignes(*matrices[2:])
    return sum(n * droite[fin].get(debut, 0)
               for debut, departs in enumerate(gauche)
               for fin, n in departs.items())


def inventaire():
    for s in range(1 << 16):
        t = s ^ 0x401
        if s.bit_count() != 8 or t.bit_count() != 8:
            continue
        facteurs = (couche(0, s, s), couche(1, s, t),
                    couche(2, t, t), couche(3, t, s))
        poids = prod(facteurs)
        yield s, facteurs, poids


if __name__ == '__main__':
    import sys
    assert [couche(k, 0, 0) for k in range(4)] == [278, 417, 417, 417]
    assert [couche(k, 65535, 65535) for k in range(4)] == [139, 417, 417, 417]
    assert couche(0, 0x3333, 0xcccc) == 0
    sommes = Counter()
    for s, facteurs, poids in inventaire():
        sommes['candidats'] += 1
        sommes['réalisables'] += bool(poids)
        sommes['orientations'] += poids
        sommes[f'bit 0 = {s & 1}'] += poids
        if '--detail' in sys.argv:
            print(s, *facteurs, poids)
    for nom, nombre in sommes.items():
        print(nom, nombre)
