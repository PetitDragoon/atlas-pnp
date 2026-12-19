"""Classer les mouvements selon leurs six variations de poids d’interface."""

from collections import Counter
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI.parents[2] / "experiences"), str(ICI.parent / "CYC-0075")]
from reseau_glace import reseau
from mobilite import cycles_caches, verifier_support


def verifier():
    sites, aretes = reseau(6)
    voisins = [[] for _ in sites]
    for e, (a, b) in enumerate(aretes):
        if e:
            voisins[a].append((b, e))
            voisins[b].append((a, e))
    effectifs = Counter()
    for c in cycles_caches(voisins):
        verifier_support(c, aretes)
        variations = [0] * 6
        for j, e in enumerate(c):
            if e % 4 == 3:
                k = sites[aretes[e][0]][2]
                variations[k] += (-1) ** j
        assert len(set(variations)) == 1
        delta = abs(variations[0])
        if delta:
            assert delta == 1 and len(c) == 12
            assert sum(e % 4 == 3 for e in c) == 6
            assert all((e % 4 == 3) != (c[j - 1] % 4 == 3) for j, e in enumerate(c))
        effectifs[delta] += 1
    assert effectifs == {0: 52540, 1: 3317}
    print("Supports préservant le poids :", effectifs[0])
    print("Supports changeant le poids d’une unité :", effectifs[1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Exécuter sans -O pour conserver les contrôles.")
    verifier()
