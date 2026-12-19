"""CYC-0091, expérimentateur : graphe G_{k,r} = M_r(C_{2k+1}) et ses faces (C, § Idée centrale 1).

Sommets : (j, i) codé i*n + j, j dans Z/n, 0 <= i <= r ; z = n(r+1).
Faces orientées, dans l'ordre cyclique donné par C :
  B_j     = ((j-1,0), (j,1), (j+1,0), (j,0))
  D_{i,j} = ((j,i-1), (j-1,i), (j,i+1), (j+1,i))   1 <= i <= r-1
  T_j     = (z, (j-1,r), (j,r-1), (j+1,r))
Bibliothèque standard seulement.
"""


def graphe(k, r):
    n = 2 * k + 1

    def s(j, i):
        return i * n + (j % n)

    z = n * (r + 1)
    aretes = set()
    for j in range(n):
        aretes.add(frozenset((s(j, 0), s(j + 1, 0))))
        for i in range(r):
            aretes.add(frozenset((s(j, i), s(j + 1, i + 1))))
            aretes.add(frozenset((s(j + 1, i), s(j, i + 1))))
        aretes.add(frozenset((z, s(j, r))))
    assert len(aretes) == n * (2 * r + 2)
    return n, z + 1, aretes, s, z


def faces(k, r):
    n, N, aretes, s, z = graphe(k, r)
    F = []
    for j in range(n):
        F.append(("B", 0, j, (s(j - 1, 0), s(j, 1), s(j + 1, 0), s(j, 0))))
    for i in range(1, r):
        for j in range(n):
            F.append(("D", i, j, (s(j, i - 1), s(j - 1, i), s(j, i + 1), s(j + 1, i))))
    for j in range(n):
        F.append(("T", r, j, (z, s(j - 1, r), s(j, r - 1), s(j + 1, r))))
    # contrôles : chaque côté est une arête, chaque arête est dans exactement deux faces
    compte = {}
    for _, _, _, cyc in F:
        for t in range(4):
            e = frozenset((cyc[t], cyc[(t + 1) % 4]))
            assert e in aretes, (k, r, cyc)
            compte[e] = compte.get(e, 0) + 1
    assert set(compte) == aretes and all(c == 2 for c in compte.values()), (k, r)
    return n, N, sorted(tuple(sorted(e)) for e in aretes), F


def cotes_orientes(cyc):
    return [(cyc[t], cyc[(t + 1) % 4]) for t in range(4)]
