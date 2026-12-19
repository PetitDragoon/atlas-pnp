"""Rejouer les bornes sur parités par blocs et les coûts du certificat sur faces."""
from itertools import combinations
from math import comb, exp, log, log2


def parity_tables(arity: int) -> list[int]:
    width = 1 << arity
    return [sum(((x & mask).bit_count() % 2) << x for x in range(width))
            for mask in range(width)]


def check_centres(arity: int, prefix: int) -> None:
    width = 1 << arity
    blocks = 1 << prefix
    length = width // blocks
    parities = parity_tables(arity - prefix)
    mask = (1 << length) - 1
    # Les deux signes donnent les distances w et length−w au même bloc.
    distances = [min(min(w, length - w) for p in parities
                     for w in [(centre ^ p).bit_count()])
                 for centre in range(1 << length)]
    radius = -1
    for centre in range(1 << width):
        nearest = sum(distances[(centre >> (block * length)) & mask]
                      for block in range(blocks))
        assert width - 2 * nearest >= 0
        assert (width - 2 * nearest) ** 2 >= blocks * width
        radius = max(radius, nearest - 1)
    volume = sum(comb(width, i) for i in range(radius + 1))
    assert volume / (1 << width) <= exp(-blocks / 2)
    print(f'j={arity}, blocs={blocks}, centres={1 << width}, rayon_vide_max={radius}, '
          f'volume_max_contre_parites={volume}/{1 << width}')


def check_faces() -> None:
    for n in range(3, 10):
        quotient = set(range(1 << n)) - {0, *(1 << i for i in range(n))}
        for j in range(1, n):
            width = 1 << j
            faces = sum(all((prefix << j) + suffix in quotient for suffix in range(width))
                        for prefix in range(1 << (n - j)))
            assert faces == (1 << (n - j)) - (n - j) - 1
            for cost in [1, width, 10 * width]:
                budget = n * (1 << n)
                available = min(faces, (budget + 1) // (cost + 1))
                assert available * (cost + 1) - 1 <= budget
                assert available == faces or (available + 1) * (cost + 1) - 1 > budget
    print('Faces, disjonction et coût du ET vérifiés pour 3 ≤ n ≤ 9.')


def schedule_example() -> None:
    n, j = 320, 40  # β=1/4, γ=1/8, c=10.
    m = (1 << (n // 8)) // (10 * n) - n - 1
    u = m + j * j + 1
    cap = min(1 << j, u // (j + 4))
    blocks = 1 << (cap.bit_length() - 1)
    width = 1 << j
    # Une réalisation de taille au plus 12W est largement couverte par nW.
    g = 12 * width
    faces = (1 << (n - j)) - (n - j) - 1
    copies = min(faces, (n * (1 << n) + 1) // (g + 1))
    k = (n + 1) // 2
    b = 1 << (k // 4)
    V_log_upper = (4 + 2 * log2(k + b + 2)) * b + log2(k + b + 2)
    assert V_log_upper < (1 << k) / 2 and copies == faces
    print(f'n={n}, j={j}, m={m}, u={u}, blocs={blocks}, copies=2^280−281')
    print(f'log2(alpha_boule) ≤ {-blocks / (2 * log(2)):.2f}, T > 2^159')
    # 1−2^(−x)≥x/2 pour 0≤x≤1, par concavité ; T≤K et copies>K.
    assert (1 << k) < copies and copies < 1 << 280
    print('Seuil de rejet strictement supérieur à 2^(−122) pour ce montage.')
    d, h = 30, 4
    library = 3 * ((1 << h) - 1) * (1 << (1 << h))
    selection = 3 * ((1 << (d - h)) - 1)
    assert d <= j and library + selection == 204_275_709 <= m
    print(f'Correctif sur {1 << d} blocs, coût {library + selection}, '
          f'log2(alpha_boule) ≤ {-(1 << d) / (6 * log(2)):.2f}.')


def check_quadratics() -> None:
    arity = 3
    width = 1 << arity
    masks = [mask for mask in range(width) if mask.bit_count() <= 2]
    monomials = [sum(int(x & mask == mask) << x for x in range(width)) for mask in masks]
    quadratics = [0]
    for term in monomials:
        quadratics += [q ^ term for q in quadratics]
    assert len(set(quadratics)) == 128
    for points in combinations(range(width), 4):
        patterns = [sum(((q >> x) & 1) << pos for pos, x in enumerate(points))
                    for q in quadratics]
        assert all(patterns.count(word) == 8 for word in range(16))
    worst = []
    for blocks in (1, 2, 4, 8):
        length = width // blocks
        mask = (1 << length) - 1
        scores = [sum(abs(length - 2 * ((word >> shift) & mask).bit_count())
                      for shift in range(0, width, length)) for word in range(1 << width)]
        worst.append(min(max(scores[centre ^ q] for q in quadratics) for centre in range(1 << width)))
        assert 3 * worst[-1] ** 2 >= blocks * width
    print(f'70 quadruples équiprobables ; corrélations minimales en blocs à j=3 : {worst}')


if __name__ == '__main__':
    check_faces()
    for arity in (3, 4):
        for prefix in range(arity + 1):
            check_centres(arity, prefix)
    schedule_example()
    check_quadratics()
