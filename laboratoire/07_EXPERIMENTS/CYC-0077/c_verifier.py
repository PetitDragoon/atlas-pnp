"""Rejoue le certificat des transferts entre fibres verticalement saturées."""

from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory


DOSSIER = Path(__file__).resolve().parent
RACINE = DOSSIER.parents[2]
sys.path.insert(0, str(RACINE / "experiences"))
from reseau_glace import reseau  # noqa: E402


def couche_reference() -> list[list[int]]:
    coords, edges = reseau(6)
    voisins = [[-1] * 3 for _ in range(36)]
    for index, (a, b) in enumerate(edges):
        x, y, k = coords[a]
        X, Y, K = coords[b]
        col_a = 6 * y + x
        col_b = 6 * Y + X
        direction = index % 4
        if direction == 3:
            assert K == (k - 1) % 6 and col_a == col_b
            continue
        assert K == k
        if k % 2:
            col_a, col_b = col_b, col_a
        if k == 0:
            voisins[col_a][direction] = col_b
        else:
            assert voisins[col_a][direction] == col_b
    assert edges[0] == (0, 1) and voisins[0][0] == 0
    return voisins


def main() -> None:
    table = "\n".join(" ".join(map(str, row)) for row in couche_reference())
    temoins = (DOSSIER / "c_permutations.txt").read_text()
    with TemporaryDirectory() as tmp:
        binary = Path(tmp) / "transferts"
        run(["c++", "-std=c++17", "-O2", str(DOSSIER / "c_transferts.cpp"),
             "-o", str(binary)], check=True)
        run([str(binary)], input=f"{table}\n{temoins}", text=True, check=True)


if __name__ == "__main__":
    main()
