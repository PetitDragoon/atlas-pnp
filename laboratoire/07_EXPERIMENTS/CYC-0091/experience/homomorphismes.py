"""CYC-0091, expérimentateur, E2 : recherche d'homomorphismes de graphes G_{k,r} -> G_{k',r'}.

Si psi : H -> G est un homomorphisme, la substitution x_{w,a} -> x_{psi(w),a} envoie chaque axiome
de P(H) sur un axiome de P(G) (arête sur arête, sommet sur sommet), donc une réfutation de H de
degré d sur une réfutation de G de degré <= d : d(G) <= d(H).

Recherche exhaustive par retour arrière avec filtrage des domaines (cohérence d'arc à l'avance).
Usage : python3 -B homomorphismes.py k r k2 r2
Sortie : un homomorphisme explicite (revérifié arête par arête), ou « aucun » (recherche complète).
"""
import sys


def graphe(k, r):
    n = 2 * k + 1
    N = n * (r + 1) + 1
    z = N - 1
    adj = [set() for _ in range(N)]

    def s(j, i):
        return i * n + (j % n)

    def ar(a, b):
        adj[a].add(b)
        adj[b].add(a)

    for j in range(n):
        ar(s(j, 0), s(j + 1, 0))
        for i in range(r):
            ar(s(j, i), s(j + 1, i + 1))
            ar(s(j + 1, i), s(j, i + 1))
        ar(z, s(j, r))
    return N, adj


def cherche(k, r, k2, r2):
    N, A = graphe(k, r)
    M, B = graphe(k2, r2)
    # ordre : z d'abord, puis par niveaux décroissants (le sommet de plus haut degré en tête)
    ordre = [N - 1] + sorted(range(N - 1), key=lambda v: (-(v // (2 * k + 1)), v % (2 * k + 1)))
    # réordonner pour que chaque sommet ait un voisin déjà placé si possible
    vu, ordre2 = set(), []
    file = [N - 1]
    while len(ordre2) < N:
        if not file:
            file = [v for v in ordre if v not in vu][:1]
        v = file.pop(0)
        if v in vu:
            continue
        vu.add(v)
        ordre2.append(v)
        file.extend(sorted(A[v] - vu))
    ordre = ordre2
    dom0 = {v: set(range(M)) for v in range(N)}
    psi = {}
    noeuds = [0]

    def rec(t, dom):
        noeuds[0] += 1
        if t == N:
            return True
        v = ordre[t]
        for img in sorted(dom[v]):
            nd = dict(dom)
            ok = True
            for w in A[v]:
                if w in psi:
                    continue
                nd[w] = nd[w] & B[img]
                if not nd[w]:
                    ok = False
                    break
            if not ok:
                continue
            psi[v] = img
            if rec(t + 1, nd):
                return True
            del psi[v]
        return False

    # par symétrie de la cible (rotations, réflexion, z fixe), on peut fixer l'image de z
    # parmi les représentants d'orbites de sommets de G_{k2,r2} : z' ou un sommet de chaque niveau, colonne 0
    n2 = 2 * k2 + 1
    reps = [M - 1] + [i * n2 for i in range(r2 + 1)]
    for zr in reps:
        d = dict(dom0)
        d[N - 1] = {zr}
        psi.clear()
        if rec(0, d):
            assert all(psi[b] in B[psi[a]] for a in range(N) for b in A[a])
            return psi, noeuds[0]
    return None, noeuds[0]


if __name__ == "__main__":
    k, r, k2, r2 = map(int, sys.argv[1:5])
    psi, nn = cherche(k, r, k2, r2)
    if psi is None:
        print(f"G_{{{k},{r}}} -> G_{{{k2},{r2}}} : aucun homomorphisme (recherche complète, {nn} nœuds)")
    else:
        n, n2 = 2 * k + 1, 2 * k2 + 1

        def nom(v, nn_, rr):
            return "z" if v == nn_ * (rr + 1) else f"({v % nn_},{v // nn_})"
        print(f"G_{{{k},{r}}} -> G_{{{k2},{r2}}} : homomorphisme trouvé ({nn} nœuds), revérifié sur toutes les arêtes")
        print(" ".join(f"{nom(v, n, r)}->{nom(psi[v], n2, r2)}" for v in sorted(psi)))
