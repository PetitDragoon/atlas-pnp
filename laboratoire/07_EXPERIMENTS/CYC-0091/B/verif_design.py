# CYC-0091, explorateur B : vérification indépendante (Python) d'un design écrit par ns_orbites.c,
# sur le système NON réduit : toutes les colorations partielles propres d'au plus d - 1 sommets
# et tous les sommets hors domaine. La valeur d'une coloration est lue sur son représentant
# canonique, recalculé ici (minimum lexicographique des octets v*3+a triés, sur le groupe annoncé).
# Usage : python3 -B verif_design.py k r p d fichier [premier|plein|sommets]
import sys
from itertools import permutations


def main():
    k, r, p, d = map(int, sys.argv[1:5])
    fichier = sys.argv[5]
    mode = sys.argv[6] if len(sys.argv) > 6 else 'premier'
    n = 2 * k + 1
    N = n * (r + 1) + 1
    z = N - 1
    idx = lambda v, i: i * n + (v % n)
    adj = [set() for _ in range(N)]
    def add(a, b):
        adj[a].add(b)
        adj[b].add(a)
    for v in range(n):
        add(idx(v, 0), idx(v + 1, 0))
        for i in range(r):
            add(idx(v, i), idx(v + 1, i + 1))
            add(idx(v + 1, i), idx(v, i + 1))
        add(z, idx(v, r))
    s = 1
    if mode == 'premier':
        m = n
        while m % p == 0:
            m //= p
            s *= p
    use_ref = mode != 'premier' or p != 2
    if mode == 'sommets' or (mode == 'premier' and p == 3):
        cols = [(0, 1, 2), (0, 2, 1)]
    elif mode == 'plein' or p > 3:
        cols = list(permutations(range(3)))
    else:
        cols = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    H = []
    for t in range(0, n, s):
        for f in ((1, -1) if use_ref else (1,)):
            g = [0] * N
            for i in range(r + 1):
                for v in range(n):
                    g[idx(v, i)] = idx(f * v + t, i)
            g[z] = z
            for c in cols:
                H.append((g, c))
    val = {}
    with open(fichier) as fh:
        for ligne in fh:
            if ligne.startswith('#'):
                continue
            gauche, droite = ligne.split(':')
            nums = list(map(int, gauche.split()))
            val[tuple(nums[1:])] = int(droite) % p
    def L(alpha):
        key = min(tuple(sorted(g[v] * 3 + c[a] for v, a in alpha)) for g, c in H)
        return val.get(key)
    assert L(()) == 1
    props = [()]
    nb = 0
    for e in range(d):
        for alpha in props:
            dom = dict(alpha)
            for v in range(N):
                if v in dom:
                    continue
                tot = 0
                for a in range(3):
                    if any(dom.get(w) == a for w in adj[v]):
                        continue
                    x = L(alpha + ((v, a),))
                    assert x is not None, 'représentant absent'
                    tot += x
                assert (tot - L(alpha)) % p == 0, (alpha, v)
                nb += 1
        if e < d - 1:
            suiv = []
            for alpha in props:
                dom = dict(alpha)
                mx = max([v for v, a in alpha], default=-1)
                for v in range(mx + 1, N):
                    for a in range(3):
                        if not any(dom.get(w) == a for w in adj[v]):
                            suiv.append(alpha + ((v, a),))
            props = suiv
    print(f"G_{{{k},{r}}} F_{p} degré {d} : design de {fichier} vérifié sur {nb} équations non réduites, |H| = {len(H)} : tout vrai")


if __name__ == '__main__':
    main()
