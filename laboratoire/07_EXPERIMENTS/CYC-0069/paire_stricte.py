"""Vérifier sur les mêmes ports les deux 3-CNF de la preuve de CYC-0069."""
from fractions import Fraction
from itertools import product
from math import factorial, prod
from pathlib import Path


def clauses(second_positive: bool) -> list[tuple[int, int, int]]:
    signs = (1, -1)
    first = [(1, s * 2, t * 3) for s, t in product(signs, repeat=2)]
    second = [
        (1 if second_positive and s == t == 1 else -1, s * 4, t * 5)
        for s, t in product(signs, repeat=2)
    ]
    return first + second


def count_at_origin(formula: list[tuple[int, int, int]]) -> int:
    return sum(
        all(any(bits[abs(lit) - 1] == (lit > 0) for lit in clause) for clause in formula)
        for bits in product((False, True), repeat=5)
    )


def local_witness(formula: list[tuple[int, int, int]], edges: int) -> Fraction:
    # Emballage illustratif par paquets contigus. Les deux derniers ports ont
    # leurs homologues, et les deux slots éventuellement libres sont ignorés.
    size = 4
    grid = range(-size, size)
    at = -size - Fraction(1, 4 * size * factorial(2 * size))
    shared = prod(at - point for point in grid) / prod(-p for p in grid if p)
    z = []
    for first in range(0, edges, size):
        used = min(size, edges - first)
        for x in range(used):
            z.append(sum(shared / (at - (y - x)) for y in range(used)))
    assert all(0 < value <= Fraction(1, 4) for value in z)
    # Côté ancien : 8 clauses ternaires, puis toutes les égalités trivalentes
    # des cinq arbres (6 pour x, 2 pour chacune des quatre autres variables).
    cursor = 0
    weight = Fraction(1)
    for clause in formula:
        word = z[cursor:cursor + 3]
        false_weights = [1 - w if lit > 0 else w for lit, w in zip(clause, word)]
        weight *= 1 - prod(false_weights)
        cursor += 3
    while cursor < edges:
        word = z[cursor:cursor + 3]
        assert len(word) == 3
        weight *= prod(word) + prod(1 - w for w in word)
        cursor += 3
    assert weight > 0
    return weight


def main() -> None:
    raw = []
    for positive, name, expected in ((False, "strict-non", 0), (True, "strict-oui", 4)):
        formula = clauses(positive)
        original = Path(__file__).with_name(name + ".cnf").read_text()
        literals = [tuple(map(int, line.split()[:-1])) for line in original.splitlines()
                    if line and line[0] not in "cp"]
        assert literals == formula
        raw.append([tuple(map(abs, c)) for c in formula])
        degrees = [sum(any(abs(lit) == i for lit in c) for c in formula) for i in range(1, 6)]
        ports = sum(degrees)
        edges = 2 * (ports + sum(max(0, d - 3) for d in degrees))
        count = count_at_origin(formula)
        assert edges == 66 and count == expected
        assert local_witness(formula, edges) > 0
        print(name, "variables=5 clauses=8 fils=", edges, "F(0)=", count, "support=OUI")
    assert raw[0] == raw[1]


if __name__ == "__main__":
    main()
