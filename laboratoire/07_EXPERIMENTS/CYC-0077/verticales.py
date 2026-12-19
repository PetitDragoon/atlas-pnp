"""Vérifier tous les raccords aux poids verticaux 0 et 36, en période six."""

from pathlib import Path
import subprocess
import sys
import tempfile

ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI.parents[2] / "experiences"), str(ICI.parent / "CYC-0075")]
from reseau_glace import reseau
from mobilite import cycles_caches, verifier_support


def construire():
    sites, aretes = reseau(6)
    voisinage = [[] for _ in range(72)]
    couche = []
    numeros = {}
    for e, (a, b) in enumerate(aretes):
        t = e % 4
        if t == 3:
            continue
        x, y, k = sites[a]
        xx, yy, kk = sites[b]
        assert kk == k
        i, j = x + 6 * y, xx + 6 * yy
        if k % 2:
            i, j = j, i
        local = 3 * i + t
        if k == 0:
            assert local == len(couche)
            couche.append((a, b))
            voisinage[a].append((b, local))
            voisinage[b].append((a, local))
        assert couche[local] == (2 * i, 2 * j + 1)
        numeros[k, local] = e

    # Chaque arête du modèle donne un tour réel, même dans les couches impaires.
    tours = {}
    for local in range(108):
        tour = []
        for k in range(6):
            horizontal = numeros[k, local]
            _, b = aretes[horizontal]
            vertical = 4 * (((k + 1) % 6) * 36 + (b // 2) % 36) + 3
            prochain = aretes[numeros[(k + 1) % 6, local]][0]
            assert aretes[vertical] == (prochain, b)
            tour.extend((horizontal, vertical))
        if local != 0:
            verifier_support(tour, aretes)
            tours[local] = set(tour)

    lignes = []
    for a in range(0, 72, 2):
        lignes.append(" ".join(f"{b // 2} {e}" for b, e in voisinage[a]))
    cycles = list(cycles_caches(voisinage))
    assert len(cycles) == 234
    lignes.append(str(len(cycles)))
    for cycle in cycles:
        lignes.append(" ".join(map(str, (len(cycle), *cycle))))
    paires = []
    for e in range(1, 35):
        f = e + 3
        assert e % 3 == f % 3 and tours[e].isdisjoint(tours[f])
        sommets_e = {v for a in tours[e] for v in aretes[a]}
        assert all(v not in sommets_e for a in tours[f] for v in aretes[a])
        paires.append((e, f))
    lignes.append(str(len(paires)))
    lignes.extend(f"{e} {f}" for e, f in paires)
    return "\n".join(lignes) + "\n"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Exécuter sans -O pour conserver les contrôles.")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "verticales"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ICI / "verticales.cpp"), "-o", exe], check=True)
        subprocess.run([exe], input=construire(), text=True, check=True)
