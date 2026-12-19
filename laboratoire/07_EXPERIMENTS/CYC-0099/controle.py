"""CYC-0099. Tables de vérité en parallèle, un bit par entrée de permissions."""
from itertools import combinations, product
from functools import reduce
from operator import and_, or_


def check_tables(n: int, k: int, affine: bool) -> None:
    triples = list(combinations(range(n), k))
    alphabet = 2 if affine else 2**k
    width = alphabet * len(triples)
    count = 1 << width
    full = (1 << count) - 1
    # Colonne i, périodique de période 2^(i+1).
    columns = []
    for i in range(width):
        run = 1 << i
        if run < 8:
            byte = {1: 170, 2: 204, 4: 240}[run]
            pattern = bytes([byte]) * (count // 8)
        else:
            block = bytes(run // 8) + b"\xff" * (run // 8)
            pattern = block * (count // (2 * run))
        columns.append(int.from_bytes(pattern, "little"))

    def minimal(x: int) -> tuple[int, ...]:
        result = []
        for j, support in enumerate(triples):
            pattern = sum(((x >> v) & 1) << b for b, v in enumerate(support))
            a = pattern.bit_count() % 2 if affine else pattern
            result.append(j * alphabet + a)
        return tuple(result)

    terms = [minimal(x) for x in range(1 << n)]

    def oracle(inputs: list[int]) -> int:
        return reduce(or_, (reduce(and_, (inputs[i] for i in t)) for t in terms))

    expected = oracle(columns)
    # Pivot p, puis ses deux cofacteurs Q et R. Le même OU est réutilisé.
    p = columns[0]
    q = oracle([0] + columns[1:])
    r = oracle([full] + columns[1:])
    shared = p | q
    circuit = shared & shared & ((full ^ p) | r)
    assert circuit == expected
    assert (shared ^ expected) != 0  # effacer aveuglément la négation
    simulated = 0
    for fixed in combinations(range(n), k):
        for values in product((0, 1), repeat=k):
            possible = set()
            for x, term in enumerate(terms):
                if all((x >> i) & 1 == b for i, b in zip(fixed, values)):
                    possible.update(term)
            inputs = [v if i in possible else 0 for i, v in enumerate(columns)]
            left = inputs[0] | oracle([0] + inputs[1:])
            right = (full if 0 not in possible else 0) | oracle([full] + inputs[1:])
            branch = left & left & right
            assert not (branch & ~expected)
            simulated |= branch
    assert simulated == expected
    # Piège du OU partagé. Pour X, q est requis. Pour Y, le terme
    # supplémentaire vaut Y seulement si H est vrai. Garder Y également.
    x, y = terms[0], terms[-1]
    assert x[0] == 0 and not set(x).intersection(y)
    rest = reduce(and_, (columns[i] for i in x if i != x[1]))
    other = reduce(or_, (reduce(and_, (columns[i] for i in t)) for t in terms[1:]))
    last = reduce(and_, (columns[i] for i in y))
    h = columns[x[1]] | (full ^ p)
    assert ((rest & h) | (last & h) | other) == expected
    missing = sum(1 << i for i in x if i != x[1])
    assert ((rest | other) & ~expected) >> missing & 1
    # Deux couleurs suffisent et sont nécessaires (X et Y adjacents).
    # Dans la première, H ne garde que q. Dans la seconde, Y suffit.
    assert ((rest & columns[x[1]]) | other | last) == expected
    print(n, k, affine, count, expected.bit_count(),
          (shared ^ expected).bit_count(), ((rest | other) ^ expected).bit_count())


def check_parity() -> None:
    """Toutes les listes d'équations après fusion sur quatre variables."""
    n = 4
    supports = list(combinations(range(n), 3))
    rows = [(i,) for i in range(n)] + supports
    for triple in product(range(n), repeat=3):
        reduced = tuple(i for i in range(n) if triple.count(i) % 2)
        assert reduced in rows
        for x in product((0, 1), repeat=n):
            assert sum(x[i] for i in triple) % 2 == sum(x[i] for i in reduced) % 2

    def satisfied(x: tuple[int, ...], constraints: list[tuple[int, ...]]) -> int:
        return sum(1 << (2 * j + sum(x[i] for i in row) % 2)
                   for j, row in enumerate(constraints))

    source = {satisfied(x, rows) for x in product((0, 1), repeat=n)}
    lifted = [(i, n, n + 1) for i in range(n)] + supports
    image = set()
    for x in product((0, 1), repeat=n + 4):
        u, v, c, d = x[n:]
        if not (u ^ c ^ d) and not (v ^ c ^ d):
            image.add(satisfied(x, lifted))
    assert source == image
    yes = 0
    for present in range(1 << (2 * len(rows))):
        unsat = all(present & ~truth for truth in source)
        permissions = 0
        for j in range(len(rows)):
            for a in range(2):
                if not present >> (2 * j + 1 - a) & 1:
                    permissions |= 1 << (2 * j + a)
        sat = any(not (truth & ~permissions) for truth in image)
        assert sat != unsat
        yes += sat
    # Les quatre copies de même parité donnent exactement le verdict de G.
    projections = 0
    for z in range(256):
        expanded = sum(1 << (8 * j + a) for j in range(4) for a in range(8)
                       if z >> (2 * j + a.bit_count() % 2) & 1)
        sat = any(all(expanded >> (8 * j + sum(x[i] << b for b, i in enumerate(t)))
                      & 1 for j, t in enumerate(supports))
                  for x in product((0, 1), repeat=4))
        assert sat == any(not ((truth >> 8) & ~z) for truth in source)
        if any(z == truth >> 8 for truth in source):
            assert expanded.bit_count() == 16
            projections += 1
    print("Projections, minimaux élargis", 256, projections)
    print("Triplets ordonnés, systèmes fusionnés, SAT", n**3, 4**len(rows), yes)


def check_prefix() -> None:
    """Contrôles locaux de A, une fois l'unicité de chaque valeur imposée."""
    triples = list(combinations(range(5), 3))
    valid = set()
    for values in product((0, 1), repeat=len(triples)):
        def read(*indices: int) -> int:
            return values[triples.index(tuple(sorted(indices)))]

        x = []
        for i in range(5):
            j, k, a, b = [v for v in range(5) if v != i]
            x.append(read(i, j, k) ^ read(j, a, b) ^ read(k, a, b))
        if all(x[i] ^ x[j] ^ x[k] == read(i, j, k) for i, j, k in triples):
            valid.add(values)
    assert valid == {tuple(x[i] ^ x[j] ^ x[k] for i, j, k in triples)
                     for x in product((0, 1), repeat=5)}
    print("Tables à une valeur, minimaux", 2**len(triples), len(valid))


if __name__ == "__main__":
    print("n k affine entrées OUI faux_pivot faux_OU")
    check_tables(4, 2, False)
    check_tables(4, 3, True)
    check_tables(5, 3, True)
    check_parity()
    check_prefix()
