"""Décider les clauses du réseau direct par branchement puis orientation."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations, product
from pathlib import Path
import sys


Formula = list[tuple[int, ...]]


def read_dimacs(path: Path) -> tuple[int, Formula]:
    header = None
    clauses = []
    clause = []
    for line in path.read_text().splitlines():
        words = line.split()
        if not words or words[0] == "c":
            continue
        if words[0] == "p":
            if header is not None or len(words) != 4 or words[1] != "cnf":
                raise ValueError("En-tête DIMACS incorrect")
            header = tuple(map(int, words[2:]))
            continue
        if header is None:
            raise ValueError("En-tête DIMACS absent")
        for literal in map(int, words):
            if abs(literal) > header[0]:
                raise ValueError("Variable non déclarée")
            if literal == 0:
                clauses.append(tuple(clause))
                clause = []
            else:
                clause.append(literal)
    if header is None or min(header) < 0 or clause or len(clauses) != header[1]:
        raise ValueError("Fichier DIMACS incomplet")
    return header[0], clauses


def normalize(formula: Formula) -> Formula:
    result = []
    for clause in formula:
        unique = set(clause)
        if all(-literal not in unique for literal in unique):
            result.append(tuple(sorted(unique)))
    return result


def purge(formula: Formula) -> Formula:
    while formula and () not in formula:
        present = {literal for clause in formula for literal in clause}
        pure = {literal for literal in present if -literal not in present}
        if not pure:
            break
        formula = [clause for clause in formula if pure.isdisjoint(clause)]
    return formula


def components(formula: Formula) -> list[tuple[int, int]]:
    """Taille (sommets, arêtes) de chaque composante du résidu à deux occurrences."""
    ends = defaultdict(list)
    for vertex, clause in enumerate(formula):
        for literal in clause:
            ends[abs(literal)].append((vertex, literal))
    adjacency = [[] for _ in formula]
    for (u, first_literal), (v, second_literal) in ends.values():
        assert u != v and first_literal == -second_literal
        adjacency[u].append(v)
        adjacency[v].append(u)
    sizes = []
    seen = set()
    for vertex in range(len(formula)):
        if vertex in seen:
            continue
        seen.add(vertex)
        stack = [vertex]
        vertices = total_degree = 0
        while stack:
            current = stack.pop()
            vertices += 1
            total_degree += len(adjacency[current])
            for neighbor in adjacency[current]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        sizes.append((vertices, total_degree // 2))
    return sizes


@dataclass(frozen=True)
class Decision:
    yes: bool
    b: int
    branches: int


def solve(formula: Formula) -> Decision:
    core = purge(normalize(formula))
    if () in core:
        return Decision(False, 0, 0)
    frequency = Counter(literal for clause in core for literal in clause)
    heavy = sorted({abs(literal) for literal, count in frequency.items() if count > 1})
    for index, signs in enumerate(product((-1, 1), repeat=len(heavy)), start=1):
        fixed = {var * sign for var, sign in zip(heavy, signs)}
        residual = purge([
            tuple(literal for literal in clause if -literal not in fixed)
            for clause in core if fixed.isdisjoint(clause)
        ])
        if () not in residual and all(e >= n for n, e in components(residual)):
            return Decision(True, len(heavy), index)
    return Decision(False, len(heavy), 2 ** len(heavy))


def cube_count(formula: Formula, variables: int) -> int:
    return sum(
        all(any(bits[abs(lit) - 1] == (lit > 0) for lit in clause) for clause in formula)
        for bits in product((False, True), repeat=variables)
    )


def from_graph(vertices: int, edges: list[tuple[int, int]]) -> Formula:
    clauses = [[] for _ in range(vertices)]
    for variable, (u, v) in enumerate(edges, start=1):
        clauses[u].append(variable)
        clauses[v].append(-variable)
    return [tuple(clause) for clause in clauses]


def checks() -> None:
    incidences = []
    for name, expected in (("strict-non", 0), ("strict-oui", 4)):
        variables, clauses = read_dimacs(Path(__file__).with_name(name + ".cnf"))
        ports = [tuple(map(abs, clause)) for clause in clauses]
        incidences.append(ports)
        degrees = Counter(var for clause in ports for var in clause)
        wires = 2 * (sum(degrees.values()) + sum(max(0, d - 3) for d in degrees.values()))
        count = cube_count(clauses, variables)
        result = solve(clauses)
        assert (variables, len(clauses), wires, result.b) == (5, 8, 66, 5)
        assert count == expected and result.yes == bool(count)
        print(name, result, "cube =", count, "fils =", wires)
    assert incidences[0] == incidences[1]

    for k in (3, 4, 8, 12, 64, 256, 1024):
        path_edges = [(i, i + 1) for i in range(k)]
        cycle_edges = [(i, (i + 1) % k) for i in range(k)]
        for name, vertices, edges, expected in (
            ("cycle", k, cycle_edges, 2), ("chemin", k + 1, path_edges, 0)
        ):
            formula = from_graph(vertices, edges)
            assert components(formula) == [(vertices, k)]
            assert solve(formula) == Decision(bool(expected), 0, 1)
            count = cube_count(formula, k) if k <= 12 else None
            assert count is None or count == expected
            print(name, "variables =", k, "composante =", (vertices, k),
                  "décision =", "OUI" if expected else "NON",
                  "cube =", "non parcouru" if count is None else count)

    for edges, expected_sizes, expected in (
        ([(0, 1)] * 2 + [(2, 3)] * 2, [(2, 2), (2, 2)], 4),
        ([(0, 1)] + [(2, 3)] * 3, [(2, 1), (2, 3)], 0),
    ):
        formula = from_graph(4, edges)
        assert components(formula) == expected_sizes
        assert solve(formula) == Decision(bool(expected), 0, 1)
        assert cube_count(formula, 4) == expected
        print("deux composantes", expected_sizes, "cube =", expected)

    all_clauses = [
        tuple(i * sign for i, sign in enumerate(signs, start=1) if sign)
        for signs in product((-1, 0, 1), repeat=3) if any(signs)
    ]
    yes = no = 0
    for size in range(5):
        for subset in combinations(all_clauses, size):
            formula = list(subset)
            positive = bool(cube_count(formula, 3))
            assert solve(formula).yes == positive
            yes += positive
            no += not positive
    assert (yes, no) == (16241, 1661)
    for formula in ([], [()], [(1, 1), (-1,)], [(1, -1, 2), (2,)]):
        assert solve(formula).yes == bool(cube_count(formula, 3))
    print("énumération sur trois variables", yes, "OUI,", no, "NON")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        checks()
    elif len(sys.argv) == 2:
        _, formula = read_dimacs(Path(sys.argv[1]))
        result = solve(formula)
        print("OUI" if result.yes else "NON", "b =", result.b, "branches =", result.branches)
    else:
        raise SystemExit("Utilisation : python3 -B orientations.py [formule.cnf]")
