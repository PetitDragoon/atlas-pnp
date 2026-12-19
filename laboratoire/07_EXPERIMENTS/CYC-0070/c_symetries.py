"""Vérifie les permutations signées du réseau étiqueté et les orbites des profils."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from experiences.reseau_glace import reseau


def transform(x: int, y: int, swap: bool, invert: bool) -> tuple[int, int]:
    if swap:
        x, y = y, x
    if invert:
        x, y = -x, -y
    return x % 4, y % 4


def column(c: int, swap: bool, invert: bool) -> int:
    x, y = transform(c % 4, c // 4, swap, invert)
    return x + 4 * y


def orbit(junctions: tuple[int, ...], columns: tuple[int, ...]) -> set:
    result = set()
    for swap, invert in product((False, True), repeat=2):
        image_j = tuple(sorted((-k if invert else k) % 4 for k in junctions))
        image_c = tuple(sorted(column(c, swap, invert) for c in columns))
        result.add((image_j, image_c))
    return result


def verify() -> None:
    coords, edges = reseau(4)
    index = {tuple(sorted(pair)): i for i, pair in enumerate(edges)}
    for swap, invert in product((False, True), repeat=2):
        def vertex(site: int) -> int:
            x, y, k = coords[site]
            x, y = transform(x, y, swap, invert)
            return 2 * (16 * ((-k if invert else k) % 4) + 4 * y + x) + ((site % 2) ^ invert)

        image = [index[tuple(sorted((vertex(a), vertex(b))))] for a, b in edges]
        assert len(set(image)) == len(edges) and image[0] == 0
        for i, (a, b) in enumerate(edges):
            u, v = edges[image[i]]
            assert (vertex(a), vertex(b)) == ((v, u) if invert else (u, v))
            if i % 4 == 3:
                k, cell = divmod(i // 4, 16)
                mapped_k = (1 - k if invert else k) % 4
                assert image[i] == 4 * (16 * mapped_k + column(cell, swap, invert)) + 3
    profiles = set(product(combinations(range(4), 2), combinations(range(16), 2)))
    for name, subset in (
        ("total", profiles),
        ("zéro commune", {p for p in profiles if 0 not in p[1]}),
        ("zéro échangée", {p for p in profiles if 0 in p[1]}),
    ):
        representatives = {min(orbit(*p)) for p in subset}
        sizes = Counter(len(orbit(*p)) for p in representatives)
        print(name, len(subset), len(representatives), dict(sorted(sizes.items())))


if __name__ == "__main__":
    verify()
