"""Couverture des secteurs à une verticale minoritaire par interface en période 4."""

from collections import defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "experiences"))
from reseau_glace import reseau

SITES, EDGES = reseau(4)
ADJ = [[] for _ in SITES]
for index, (a, b) in enumerate(EDGES, 1):
    if index != 1:
        ADJ[a].append((b, index))
        ADJ[b].append((a, -index))


def cycles():
    def walk(vertices, path):
        for w, e in ADJ[vertices[-1]]:
            if w == vertices[0] and len(vertices) >= 3 and vertices[1] < vertices[-1]:
                yield path + [e]
            elif len(vertices) < 8 and w > vertices[0] and w not in vertices:
                yield from walk(vertices + [w], path + [e])

    for v in range(len(ADJ)):
        yield from walk([v], [])


HORIZONTAL = [[] for _ in range(4)]
TRANSFERS = defaultdict(list)
for cycle in cycles():
    vertical = [e for e in cycle if (abs(e) - 1) % 4 == 3]
    if not vertical:
        layer = (abs(cycle[0]) - 1) // 64
        HORIZONTAL[layer].append(sum(1 << ((abs(e) - 1) % 64) for e in cycle))
    elif len(vertical) == 2 and len(cycle) == 6:
        for sign in (1, -1):
            source, target = sorted((e * sign for e in vertical), reverse=True)
            assert source > 0 > target
            layer, src = divmod(source - 1, 64)
            other, dst = divmod(-target - 1, 64)
            assert other == layer
            segments = []
            for k in ((layer - 1) % 4, layer):
                segment = [e * sign for e in cycle
                           if (abs(e) - 1) // 64 == k and (abs(e) - 1) % 4 != 3]
                assert len(segment) == 2
                mask = sum(1 << ((abs(e) - 1) % 64) for e in segment)
                ones = sum(1 << ((e - 1) % 64) for e in segment if e > 0)
                segments.append((mask, ones))
            TRANSFERS[layer, src // 4].append((dst // 4, *segments))


@cache
def horizontal_classes(k, src, dst, observed):
    """Toutes les orientations de la couche et leur composante horizontale."""
    links = [[(EDGES[64 * k + 4 * a + t][1] // 2) % 16 for t in range(3)]
             for a in range(16)]
    needed = [2 - int(b == dst) for b in range(16)]
    remaining = [3] * 16
    words = set()

    def extend(a, word):
        if a == 16:
            words.add(word)
            return
        bs = links[a]
        for b in bs:
            remaining[b] -= 1
        for bits in (1, 2, 4) if a == src else (3, 5, 6):
            if k == a == 0 and bits & 1 != observed:
                continue
            for t, b in enumerate(bs):
                needed[b] -= bits >> t & 1
            if all(0 <= needed[b] <= remaining[b] for b in bs):
                extend(a + 1, word | bits << (4 * a))
            for t, b in enumerate(bs):
                needed[b] += bits >> t & 1
        for b in bs:
            remaining[b] += 1

    extend(0, 0)
    classes = {}
    sizes = []
    while words:
        stack = [words.pop()]
        n = 0
        while stack:
            word = stack.pop()
            classes[word] = len(sizes)
            n += 1
            for mask in HORIZONTAL[k]:
                successor = word ^ mask
                if successor in words:
                    words.remove(successor)
                    stack.append(successor)
        sizes.append(n)
    return classes, sizes


@cache
def transitions(k, src, dst, new_src, new_dst, observed, segment):
    old, sizes = horizontal_classes(k, src, dst, observed)
    new, _ = horizontal_classes(k, new_src, new_dst, observed)
    mask, ones = segment
    rows = [set() for _ in sizes]
    for word, group in old.items():
        if word & mask == ones:
            rows[group].add(new[word ^ mask])
    return [tuple(sorted(row)) for row in rows]


def pair_components(k, left, right, observed):
    """Contracte les mouvements horizontaux, puis parcourt les hexagones inter-couches."""
    prev = (k - 1) % 4
    obs_l = observed if prev == 0 else 1
    obs_r = observed if k == 0 else 1
    nodes = set()
    arcs = defaultdict(list)
    for mid in range(16):
        sizes_l = horizontal_classes(prev, left, mid, obs_l)[1]
        sizes_r = horizontal_classes(k, mid, right, obs_r)[1]
        nodes.update(product([mid], range(len(sizes_l)), range(len(sizes_r))))
        for target, l_seg, r_seg in TRANSFERS[k, mid]:
            l_rows = transitions(prev, left, mid, left, target, obs_l, l_seg)
            r_rows = transitions(k, mid, right, target, right, obs_r, r_seg)
            arcs[mid].append((target, l_rows, r_rows))
    groups = []
    while nodes:
        start = nodes.pop()
        stack = [start]
        group = [start]
        while stack:
            m, a, b = stack.pop()
            for target, left_rows, right_rows in arcs[m]:
                for new in product([target], left_rows[a], right_rows[b]):
                    if new in nodes:
                        nodes.remove(new)
                        stack.append(new)
                        group.append(new)
        groups.append(group)
    return groups


if __name__ == "__main__":
    for observed in (1, 0):
        for k in range(4):
            total = maximum = 0
            for left, right in product(range(16), repeat=2):
                groups = pair_components(k, left, right, observed)
                assert len(groups) == 1, (observed, k, left, right)
                group = groups[0]
                assert {p for p, _, _ in group} == set(range(16))
                total += len(group)
                maximum = max(maximum, len(group))
            print("lecture", observed, "interface", k, "256 graphes connexes,",
                  total, "sommets, maximum", maximum, flush=True)
        for label, count in (("orientations", sum), ("classes horizontales", len)):
            matrices = [
                [[count(horizontal_classes(k, i, j, observed if k == 0 else 1)[1])
                  for j in range(16)] for i in range(16)] for k in range(4)]
            size = sum(matrices[0][a][b] * matrices[1][b][c] *
                       matrices[2][c][d] * matrices[3][d][a]
                       for a, b, c, d in product(range(16), repeat=4))
            print("lecture", observed, label, size)
