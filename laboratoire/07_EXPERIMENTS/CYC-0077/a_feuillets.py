"""Construit le feuillet de référence et lance sa vérification exhaustive (C++17)."""
from collections import Counter
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "experiences"))
from reseau_glace import reseau


def construire():
    coords, edges = reseau(6)
    adjacency = [[] for _ in coords]
    for edge, (a, b) in enumerate(edges):
        if edge % 4:
            adjacency[a].append((b, edge))
            adjacency[b].append((a, edge))
    sheet = {0}
    queue = [0]
    for u in queue:
        for v, _ in adjacency[u]:
            if v not in sheet:
                sheet.add(v)
                queue.append(v)
    left = sorted(u for u in sheet if u % 2 == 0)
    right = sorted(sheet.difference(left))
    labels = sorted(e for u in left for _, e in adjacency[u])
    assert len(left) == len(right) == 36 and len(labels) == 108

    # Translation en y. Les six images du feuillet partitionnent le graphe.
    def translate(u, shift):
        x, y, k = coords[u]
        return 2 * (36 * k + 6 * ((y + shift) % 6) + x) + u % 2

    sheet_id = {}
    for shift in range(6):
        for u in sheet:
            v = translate(u, shift)
            assert v not in sheet_id
            sheet_id[v] = shift
        for e in labels:
            a, b = edges[e]
            assert edges[4 * (translate(a, shift) // 2) + e % 4] == (translate(a, shift), translate(b, shift))
    assert len(sheet_id) == 432

    cycles = []

    def visit(start, current, seen, path):
        for v, edge in adjacency[current]:
            if v == start:
                if len(path) >= 5 and path[0] < edge:
                    cycles.append((*path, edge))
            elif len(path) < 11 and v > start and v not in seen:
                visit(start, v, seen | {v}, (*path, edge))

    for u in sorted(sheet):
        visit(u, u, {u}, ())
    assert Counter(map(len, cycles)) == {6: 36, 10: 108, 12: 198}
    assert len({frozenset(c) for c in cycles}) == len(cycles)

    rows = [str(len(left))]
    for u in left:
        rows.append(" ".join(f"{right.index(v)} {labels.index(e)}" for v, e in adjacency[u]))
    rows.append(str(len(cycles)))
    for cycle in cycles:
        rows.append(" ".join(map(str, [len(cycle), *(labels.index(e) for e in cycle)])))

    # Chaque circuit des types 0,t en couche 1 ou 2 rencontre une fois
    # chaque feuillet sur les arêtes t. Les deux couches donnent des tours disjoints.
    for e in labels:
        a, b = edges[e]
        x, y, k = coords[a]
        typ = e % 4
        rows.append(f"{typ} {k} {x}")
        if k not in (1, 2) or typ not in (1, 2):
            continue
        for shift in range(6):
            u = translate(a, shift)
            first = u
            sites = set()
            visited_sheets = []
            for _ in range(6):
                t_edge = 4 * (u // 2) + typ
                _, other = edges[t_edge]
                assert u not in sites and other not in sites
                sites.update([u, other])
                visited_sheets.append(sheet_id[u])
                offset = (sheet_id[u] - shift) % 6
                expected_x = (x + offset) % 6 if typ == 1 else x
                assert coords[u][0] == expected_x
                u = other - 1
                assert edges[4 * (u // 2)] == (u, other) and 4 * (u // 2) != 0
            assert u == first and sorted(visited_sheets) == list(range(6))
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        executable = Path(directory) / "composantes"
        subprocess.run(["c++", "-std=c++17", "-O3", str(HERE / "a_feuillets.cpp"), "-o", str(executable)], check=True)
        subprocess.run([str(executable)], input=construire(), text=True, check=True)
