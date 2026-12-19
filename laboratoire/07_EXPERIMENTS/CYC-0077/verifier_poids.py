"""Rejouer un chemin depuis un état intermédiaire dont tous les premiers pas conservent m."""

from collections import Counter
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI.parents[2] / "experiences"), str(ICI.parent / "CYC-0075")]
from reseau_glace import reseau
from mobilite import cycles_caches, verifier_support


def verifier():
    donnees = json.loads((ICI / "poids18.json").read_text())
    etat = int(donnees["orientation_hex"], 16)
    sites, aretes = reseau(6)
    assert len(donnees["orientation_hex"]) == 216
    voisins = [[] for _ in sites]
    incidences = [[] for _ in sites]
    for e, (a, b) in enumerate(aretes):
        incidences[a].append(e)
        incidences[b].append(e)
        if e:
            voisins[a].append((b, e))
            voisins[b].append((a, e))

    def controle(mot):
        assert mot & 1 and all(sum((mot >> e) & 1 for e in es) == 2 for es in incidences)
        poids = {sum((mot >> (144 * k + 4 * i + 3)) & 1 for i in range(36)) for k in range(6)}
        assert len(poids) == 1
        return poids.pop()

    def oriente(cycle, mot):
        bits = [(mot >> e) & 1 for e in cycle]
        return all(bit != bits[i-1] for i, bit in enumerate(bits))

    assert controle(etat) == 18
    compte = Counter()
    nombre = 0
    for cycle in cycles_caches(voisins):
        nombre += 1
        if oriente(cycle, etat):
            apres = etat ^ sum(1 << e for e in cycle)
            compte[len(cycle), controle(apres)] += 1
    assert nombre == 55857 and compte == {(6, 18): 132, (8, 18): 86, (10, 18): 321, (12, 18): 573}
    poids = [18]
    for cycle in donnees["cycles"]:
        verifier_support(cycle, aretes)
        assert oriente(cycle, etat)
        etat ^= sum(1 << e for e in cycle)
        poids.append(controle(etat))
    assert len(poids) == 139 and poids[-1] == 0
    assert all(b <= a for a, b in zip(poids, poids[1:]))
    print("Premiers mouvements, tous au poids 18 :", sum(compte.values()))
    print("Trajet contrôlé jusqu’au poids 0 :", len(poids)-1, "mouvements")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Exécuter sans -O pour conserver les contrôles.")
    verifier()
