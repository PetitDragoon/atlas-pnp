"""Construit les excursions dans les deux feuillets voisins et vérifie les chemins."""
from pathlib import Path
import subprocess
import tempfile

from a_feuillets import construire
from reseau_glace import reseau


def excursions():
    coords, edges = reseau(6)
    adjacency = [[] for _ in coords]
    for e, (a, b) in enumerate(edges):
        if e % 4:
            adjacency[a].append((b, e))
            adjacency[b].append((a, e))

    def sheet(u):
        x, y, k = coords[u]
        return (x + y + ((1 - k % 2) if u % 2 else (k % 2))) % 6

    def translate(u, shift):
        x, y, k = coords[u]
        return 2 * (36*k + 6*((y + shift) % 6) + x) + u % 2

    vertices = [u for u in range(432) if sheet(u) == 0]
    labels = sorted(e for a in vertices if not a % 2 for _, e in adjacency[a])
    assert len(labels) == 108
    descriptions = []
    for a in vertices:
        if a % 2:
            continue
        x, y, k = coords[a]
        if k in (0, 5) and x == 0:
            continue
        b = 2 * (36*((k + 1) % 6) + 6*y + x) + 1
        assert sheet(b) == 0
        # A actif -> B voisin ; B voisin -> A voisin sur la verticale ;
        # A voisin -> B actif. Toute translation en y préserve la lecture.
        helper_ids = []
        for shift in range(6):
            start, end = translate(a, shift), translate(b, shift)
            first, last = 4*(start // 2), 4*(end // 2)
            assert edges[first] == (start, start + 1) and edges[last] == (end - 1, end)
            vertical = last + 3
            assert edges[vertical] == (end - 1, start + 1)
            assert first and last and len({start, start + 1, end - 1, end}) == 4
            neighbor = sheet(end - 1)
            assert neighbor == sheet(start + 1) == (shift + (1 if k % 2 == 0 else -1)) % 6
            local_vertical = 4*(translate(end - 1, -neighbor) // 2) + 3
            helper_ids.append(labels.index(local_vertical))
        assert len(set(helper_ids)) == 1
        paths = []

        def visit(u, seen, path):
            if u == b:
                paths.append(path)
            elif len(path) < 9:
                for v, e in adjacency[u]:
                    if v not in seen:
                        visit(v, seen | {v}, (*path, labels.index(e)))

        visit(a, {a}, ())
        assert all(len(p) in (3, 5, 7, 9) for p in paths) and len(paths) == 18
        descriptions.append(f"{k} {x} {helper_ids[0]} {len(paths)}")
        descriptions.extend(" ".join(map(str, (len(p), *p))) for p in paths)
    return "\n".join(descriptions) + "\n"


if __name__ == "__main__":
    script = Path(__file__).resolve()
    with tempfile.TemporaryDirectory() as directory:
        executable = Path(directory) / "excursions"
        subprocess.run(["c++", "-std=c++17", "-O3", str(script.with_suffix(".cpp")), "-o", str(executable)], check=True)
        subprocess.run([str(executable)], input=construire() + excursions(), text=True, check=True)
