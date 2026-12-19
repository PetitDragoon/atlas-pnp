# Orientation « listee » des faces (invariante par rotation) ; coherence par classe d'aretes.
from ns import graphe
for (k, r) in [(2, 1), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6)]:
    n = 2 * k + 1; V, E, idx, z = graphe(k, r)
    faces = []
    for j in range(n):
        faces.append([idx(j-1, 0), idx(j, 1), idx(j+1, 0), idx(j, 0)])
        for i in range(1, r):
            faces.append([idx(j, i-1), idx(j-1, i), idx(j, i+1), idx(j+1, i)])
        faces.append([z, idx(j-1, r), idx(j, r-1), idx(j+1, r)])
    dirs = {}
    for f in faces:
        for t in range(4):
            dirs.setdefault(frozenset((f[t], f[(t+1) % 4])), []).append((f[t], f[(t+1) % 4]))
    assert all(len(l) == 2 for l in dirs.values())
    def classe(e):
        a, b = sorted(e)
        if b == z: return 'z'
        ia, ib = a // n, b // n
        if ia == ib: return 'niv0'
        va, vb = a % n, b % n
        return f"{ia}-{ib}{'/' if (vb - va) % n == 1 else chr(92)}"
    cl = {}
    for e, l in dirs.items():
        cl.setdefault(classe(e), set()).add(l[0] != l[1])
    cons = [c for c, s in cl.items() if s == {True}]
    print(k, r, 'classes coherentes :', sorted(cons), 'nombre', len(cons), '| aretes coherentes', sum(1 for l in dirs.values() if l[0] != l[1]))
