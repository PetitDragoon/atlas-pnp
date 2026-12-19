"""CYC-0091, contradicteur : degré exact du Nullstellensatz de Tseitin_2(G*_{k,r}) (charge de total impair),
en caractéristique != 2 (la valeur ne dépend pas du corps).

Code neuf, bibliothèque standard. Le dual est lu dans duaux/dual_k_r.txt (écrit par surface.py à partir des
faces du § 5.1) ou reconstruit ici pour les couples plus grands.

Réduction utilisée (forme +-1, y_e = 1 - 2 t_e, changement de variables de degré 1) :
- modulo y_e^2 = 1, une réfutation NS de degré d équivaut à des g_Q multilinéaires de degré <= d - 4 avec
  sum_Q g_Q (prod_{dQ} y - eps_Q) = 1 dans l'anneau multilinéaire (la réduction de g_Q prod y se fait par des
  multiples de y^2 - 1 de degré <= d) ;
- pour un monôme m, m (prod_{dQ} y - eps_Q) = e_{m D dQ} - eps_Q e_m : un « binôme signé » entre deux parties
  d'arêtes ; 1 est dans leur span (caractéristique != 2) si et seulement si la composante de l'ensemble vide,
  dans le graphe signé dont les arêtes sont ces binômes, n'est pas équilibrée ;
- les sommets de cette composante sont des cocycles E(S), S partie des faces ; un cycle de signe -1 revient
  à une suite de bascules de faces qui va de S = vide à S = toutes les faces (charge totale impaire) ;
- donc d_NS = 4 + W, W = min sur ces suites du max, sur les pas S -> S D {Q}, de min(|E(S)|, |E(S D {Q})|).
On calcule W par seuils croissants (parcours en largeur des S autorisés).
Usage : python3 -B tseitin.py k r [k r ...]
"""
import sys
import time


def dual(k, r):
    n = 2 * k + 1
    F = [(i, j) for i in range(r + 1) for j in range(n)]
    idx = {q: t for t, q in enumerate(F)}
    E = set()
    for j in range(n):
        E.add(frozenset((idx[(0, j)], idx[(0, (j + 1) % n)])))
        E.add(frozenset((idx[(r, j)], idx[(r, (j + 2) % n)])))
        for i in range(r):
            E.add(frozenset((idx[(i, j)], idx[(i + 1, (j + 1) % n)])))
            E.add(frozenset((idx[(i, j)], idx[(i + 1, (j - 1) % n)])))
    return len(F), [tuple(e) for e in E]


def lire(k, r):
    import os
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'duaux', f'dual_{k}_{r}.txt')
    if not os.path.exists(f):
        return None
    with open(f) as fh:
        _, _, N, M = map(int, fh.readline().split())
        E = [tuple(map(int, fh.readline().split())) for _ in range(M)]
    return N, E


def W(N, E, limite=5_000_000):
    adj = [[] for _ in range(N)]
    for a, b in E:
        adj[a].append(b)
        adj[b].append(a)
    plein = (1 << N) - 1
    T = 0
    while True:
        vus = {0: 0}
        file = [0]
        atteint = False
        while file and not atteint:
            nf = []
            for S in file:
                b = vus[S]
                for q in range(N):
                    bit = 1 << q
                    dans = (S >> q) & 1
                    db = 0
                    for u in adj[q]:
                        db += 1 if ((S >> u) & 1) == dans else -1
                    b2 = b + db
                    if min(b, b2) > T:
                        continue
                    S2 = S ^ bit
                    if S2 not in vus:
                        vus[S2] = b2
                        nf.append(S2)
                        if S2 == plein:
                            atteint = True
                if len(vus) > limite:
                    return None, T, len(vus)
            file = nf
        if atteint:
            return T, T, len(vus)
        T += 2


def direct(N, E, d, p=5):
    """Contrôle direct (petits cas) : 1 dans le span, sur F_p, des m (prod_{dQ} y - eps_Q), |m| <= d - 4,
    dans l'anneau multilinéaire ; charge 1 sur la face 0, 0 ailleurs."""
    from itertools import combinations
    M = len(E)
    bord = [0] * N
    for t, (a, b) in enumerate(E):
        bord[a] |= 1 << t
        bord[b] |= 1 << t
    piv = {}
    def ajoute(row, rhs):
        while row:
            l = min(row)
            if l not in piv:
                iv = pow(row[l], p - 2, p)
                piv[l] = ({c: v * iv % p for c, v in row.items()}, rhs * iv % p)
                return False
            pr, prh = piv[l]
            f = row[l]
            for c, v in pr.items():
                y = (row.get(c, 0) - f * v) % p
                if y:
                    row[c] = y
                else:
                    row.pop(c, None)
            rhs = (rhs - f * prh) % p
        return rhs != 0
    for s in range(0, d - 3):
        for comb in combinations(range(M), s):
            m = 0
            for t in comb:
                m |= 1 << t
            for q in range(N):
                eps = -1 if q == 0 else 1
                row = {}
                m2 = m ^ bord[q]
                row[m2] = (row.get(m2, 0) + 1) % p
                row[m] = (row.get(m, 0) - eps) % p
                row = {c: v for c, v in row.items() if v}
                ajoute(row, 0)
    # 1 dans le span <=> le système [A | e_vide] est incohérent avec la ligne e_vide = 1 ajoutée comme test
    return test_vide(piv, p)


def test_vide(piv, p):
    row = {0: 1}
    while row:
        l = min(row)
        if l not in piv:
            return False
        pr, _ = piv[l]
        f = row[l]
        for c, v in pr.items():
            y = (row.get(c, 0) - f * v) % p
            if y:
                row[c] = y
            else:
                row.pop(c, None)
    return True


def main():
    if sys.argv[1] == 'direct':
        for (k, r) in ((1, 1), (1, 2), (2, 1)):
            N, E = lire(k, r)
            t0 = time.time()
            res = [d for d in range(4, 11) if direct(N, E, d)]
            print(f'direct G*_{{{k},{r}}} sur F_5 : plus petit d avec 1 dans le span = {res[0] if res else "> 10"} [{time.time()-t0:.1f} s]')
        return
    args = list(map(int, sys.argv[1:]))
    for t in range(0, len(args), 2):
        k, r = args[t], args[t + 1]
        t0 = time.time()
        src = 'faces'
        lu = lire(k, r)
        if lu is None:
            lu = dual(k, r)
            src = 'formule du § 5.3 (contrôlée contre les faces par surface.py pour k, r <= 10)'
        N, E = lu
        import os
        w, T, nb = W(N, E, int(os.environ.get('LIMITE', 5_000_000)))
        if w is None:
            print(f'G*_{{{k},{r}}} (N={N}, |E|={len(E)}, dual : {src}) : arrêt au seuil T={T}, {nb} états ; '
                  f'd_NS >= {T + 4} [{time.time()-t0:.1f} s]')
        else:
            print(f'G*_{{{k},{r}}} (N={N}, |E|={len(E)}, dual : {src}) : W = {w}, d_NS(Ts_2) = {w + 4} '
                  f'(min(k,r) = {min(k, r)} ; minorant 6.4 = {max(4, min(k, r) // 2 + 1)} ; 2 d_NS = {2 * (w + 4)}) ; '
                  f'{nb} états au dernier seuil [{time.time()-t0:.1f} s]')


if __name__ == '__main__':
    main()
