"""CYC-0071. Vérifie la longueur de préparation extérieure du témoin CYC-0056."""

import sys
from collections import deque
from itertools import combinations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiences"))
from reseau_glace import reseau

SITES, EDGES = reseau(4)
DECAGON = (80, 147, 145, 156, 157, 152, 153, 148, 151, 81)
PASSAGE = (144, 149)
STATE = int("ac566c966ca655c9533953a9a6a33aaa9a3c3c6cc559563cca53ac5395599593", 16)
PREPARATION = (
    (5, 7, 193, 195, 128, 131, 64, 67),
    (128, 146, 144, 162, 160, 178, 176, 130),
)
FACES = ((80, 147, 144, 149, 151, 81), (144, 149, 148, 153, 152, 157, 156, 145))


def mask(edges):
    return sum(1 << e for e in edges)


def verify_cycle(state, cycle):
    assert len(set(cycle)) == len(cycle) and 0 not in cycle
    vertices = []
    for first, second in zip(cycle, cycle[1:] + cycle[:1]):
        common, = set(EDGES[first]).intersection(EDGES[second])
        vertices.append(common)
    assert len(set(vertices)) == len(vertices)
    m = mask(cycle)
    assert state & m in (mask(cycle[::2]), mask(cycle[1::2]))
    return state ^ m


def distances(state):
    """Plus courts retours du milieu 73 aux deux extrémités du passage."""
    arcs = [[] for _ in SITES]
    for e, (a, b) in enumerate(EDGES):
        if e in DECAGON or e == 0:
            continue
        if not (state >> e) & 1:
            a, b = b, a
        arcs[a].append(b)
    distance = {73: 0}
    queue = deque([73])
    while queue:
        a = queue.popleft()
        for b in arcs[a]:
            if b not in distance:
                distance[b] = distance[a] + 1
                queue.append(b)
    return [distance.get(x) for x in (72, 74)]


def exclusion(radius):
    """Extérieur équilibré empêchant les deux retours en au plus radius pas."""
    clauses = []
    for v in range(len(SITES)):
        incident = [e + 1 for e, ends in enumerate(EDGES)
                    if v in ends and e not in DECAGON]
        for subset in combinations(incident, len(incident) // 2 + 1):
            clauses.extend((subset, tuple(-e for e in subset)))
    for e in PASSAGE:
        clauses.append((e + 1,))

    def reached(t, v):
        return len(EDGES) + 1 + len(SITES) * t + v

    clauses.append((reached(0, 73),))
    clauses.extend([(-reached(radius, v),) for v in (72, 74)])
    for t in range(radius):
        for v in range(len(SITES)):
            clauses.append((-reached(t, v), reached(t + 1, v)))
        for e, (a, b) in enumerate(EDGES):
            if e in DECAGON or e == 0:
                continue
            clauses.extend(((-(e + 1), -reached(t, a), reached(t + 1, b)),
                            (e + 1, -reached(t, b), reached(t + 1, a))))
    return clauses


def verify_upper_bound():
    clauses = exclusion(13)
    solver = ROOT / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical"
    with TemporaryDirectory() as tmp:
        cnf, proof = Path(tmp) / "test.cnf", Path(tmp) / "preuve.lrat"
        with cnf.open("w") as out:
            nvars = max(abs(lit) for clause in clauses for lit in clause)
            print("p cnf", nvars, len(clauses), file=out)
            for clause in clauses:
                print(*clause, 0, file=out)
        result = run([solver, "-q", "--check", "--lrat", "--checkproof=2", cnf, proof],
                     capture_output=True, text=True)
        assert result.returncode == 20, (result.stdout, result.stderr)
        assert proof.stat().st_size > 0
        print("Rayon 13, formule insatisfiable, preuve contrôlée.")


def verify_witness():
    assert EDGES[144] == (72, 73) and EDGES[149] == (74, 73)
    assert STATE & 1 and STATE & mask(PASSAGE) == mask(PASSAGE)
    for v in range(len(SITES)):
        assert sum((STATE >> e) & 1 for e, ends in enumerate(EDGES) if v in ends) == 2
    target = verify_cycle(STATE, DECAGON)
    assert distances(STATE) == [13, 13]
    state = STATE
    for cycle in PREPARATION:
        assert not set(DECAGON).intersection(cycle)
        state = verify_cycle(state, cycle)
    for order in (FACES, FACES[::-1]):
        try:
            middle = verify_cycle(verify_cycle(state, order[0]), order[1])
        except AssertionError:
            continue
        break
    else:
        raise AssertionError("Aucun ordre ne dirige les deux faces.")
    for cycle in PREPARATION[::-1]:
        middle = verify_cycle(middle, cycle)
    assert middle == target
    print("Deux circuits extérieurs les plus courts de longueur 14. Six pas de plafond huit vérifiés.")


if __name__ == "__main__":
    verify_witness()
    verify_upper_bound()
