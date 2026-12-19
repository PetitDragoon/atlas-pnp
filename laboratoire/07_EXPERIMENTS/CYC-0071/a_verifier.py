"""Rejouer les résultats élémentaires de l'exploration A, sans solveur SAT."""

from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from experiences.reseau_glace import reseau


SITES, EDGES = reseau(4)
ADJ = [[] for _ in SITES]
for e, (a, b) in enumerate(EDGES):
    if e:
        ADJ[a].append((b, e))
        ADJ[b].append((a, e))

HIST = (80, 147, 145, 156, 157, 152, 153, 148, 151, 81)
STATE6 = int("cccccccccc65ca63aaaa9959aaa3aa33cccc5cc69cc5acc6cccc9caccaaa6665", 16)
PATH6 = (
    (5, 7, 193, 194, 19, 18),
    (18, 19, 208, 211, 144, 147, 66, 67),
    (144, 149, 148, 153, 152, 157, 156, 145),
    (65, 135, 132, 150, 151, 81, 80, 66),
    (133, 132, 150, 149, 211, 208, 194, 195),
    (5, 7, 193, 195, 133, 135, 65, 67),
)
STATE3 = int("c666a6c6cc35655c955599c966a33655693a599c3335a333933a5993a333a333", 16)
PATH3 = (
    (16, 83, 80, 147, 144, 211, 208, 19),
    (144, 149, 148, 153, 152, 157, 156, 145),
    (16, 83, 81, 151, 149, 211, 208, 19),
)
HIST_AUX = (146, 144, 211, 208, 194, 195)
PATH2 = ((80, 147, 144, 149, 151, 81), (144, 149, 148, 153, 152, 157, 156, 145))
STATE4 = int("ccccccccccccccc5acaa9aacaac699c9ccccccccccc5ccccccccccccccc9ccc5", 16)
STATE5 = int("cccccccccccc55ccc9aaaaaca6c699cacca9cacaaca5ccc3caacaacc99c955a9", 16)
PATH5 = (
    (34, 32, 99, 96, 82, 83),
    (21, 23, 209, 211, 149, 151, 81, 83),
    (144, 149, 148, 153, 152, 157, 156, 145),
    (21, 23, 209, 211, 144, 147, 80, 83),
    (34, 32, 99, 96, 82, 83),
)
STATE7 = int("63ccc9665965635c3aa66a5366a3a63a3a65a359c3c955663a93a33a65933a35", 16)
PATH7 = (
    (5, 6, 57, 58, 45, 46, 17, 18),
    (18, 19, 208, 211, 144, 147, 66, 67),
    (5, 4, 71, 70, 81, 80, 66, 67),
    (144, 149, 148, 153, 152, 157, 156, 145),
    (22, 23, 209, 211, 149, 151, 70, 71),
    (5, 4, 22, 23, 209, 208, 19, 18),
    (5, 6, 57, 58, 45, 46, 17, 18),
)


def support(labels):
    return sum(1 << e for e in labels)


def catalogue():
    def walk(start, vertices, labels):
        for n, e in ADJ[vertices[-1]]:
            if n == start and len(vertices) >= 4 and vertices[1] < vertices[-1]:
                yield labels + (e,)
            if n > start and n not in vertices and len(vertices) < 10:
                yield from walk(start, vertices + (n,), labels + (e,))

    for vertex in range(len(SITES)):
        yield from walk(vertex, (vertex,), ())


def connectors(c):
    """Énumérer chaque chemin extérieur simple dont les deux demi-cycles ont longueur ≤ 8."""
    verts = [next(iter(set(EDGES[e]) & set(EDGES[f]))) for e, f in zip(c[-1:] + c[:-1], c)]
    pos = {u: i for i, u in enumerate(verts)}

    def walk(index, u, seen, labels):
        for v, e in ADJ[u]:
            if e in c or v in seen:
                continue
            d = pos.get(v)
            new_labels = labels + (e,)
            if d is not None:
                arc = d - index
                if arc > 0 and max(arc, 10 - arc) + len(new_labels) <= 8:
                    yield new_labels
            elif len(new_labels) < 3:
                yield from walk(index, v, seen | {v}, new_labels)

    for i, v in enumerate(verts):
        yield from walk(i, v, {v}, ())


def ball(x, moves, radius):
    seen = {x}
    front = {x}
    for _ in range(radius):
        front = {
            u ^ m for u in front for m, p in moves if ((u ^ p) & m) in (0, m)
        } - seen
        seen.update(front)
    return seen


def replay(x, moves, path):
    for c in path:
        m, p = support(c), support(c[::2])
        assert (m, p) in moves or (m, m ^ p) in moves
        assert ((x ^ p) & m) in (0, m)
        x ^= m
    return x


def check_ice(x):
    assert x & 1 and x >> len(EDGES) == 0
    for s in range(len(SITES)):
        assert sum((x >> e) & 1 for e, endpoints in enumerate(EDGES) if s in endpoints) == 2


def main():
    cycles = list(catalogue())
    assert Counter(map(len, cycles)) == {6: 250, 8: 653, 10: 5166}
    stats = Counter(min((len(p) for p in connectors(c)), default=0)
                    for c in cycles if len(c) == 10)
    assert stats == {1: 2389, 2: 2026, 3: 376, 0: 375}
    assert set(connectors(HIST)) == {(144, 149)}
    print("Longueur minimale du raccord (0 = aucun)", sorted(stats.items()))

    moves = [(support(c), support(c[::2])) for c in cycles if len(c) <= 8]
    m = support(HIST)
    samples = [
        (STATE4 ^ support(HIST_AUX), PATH2), (STATE3, PATH3),
        (STATE4, (HIST_AUX, *PATH2, HIST_AUX)), (STATE5, PATH5),
        (STATE6, PATH6), (STATE7, PATH7),
    ]
    for d, (x, path) in enumerate(samples, start=2):
        check_ice(x)
        check_ice(x ^ m)
        assert (x & m) == support(HIST[::2])
        assert len(path) == d
        assert replay(x, moves, path) == x ^ m
        radius = (d - 1) // 2
        left = ball(x, moves, radius)
        right = ball(x ^ m, moves, d - 1 - radius)
        assert left.isdisjoint(right)
        print("Distance exacte", d, "et tailles des deux boules", len(left), len(right))

    outside = [(s, p) for s, p in moves if not s & m]
    reachable = ball(STATE3, outside, 3)
    hinge = support((144, 149))
    assert all((u & hinge) in (0, hinge) for u in reachable)
    print("Préparation extérieure du raccord impossible en trois pas ; états examinés", len(reachable))


if __name__ == "__main__":
    main()
