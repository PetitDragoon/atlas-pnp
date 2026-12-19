#!/usr/bin/env python3
"""CYC-0093, explorateur A : contrôles exacts des identités finies du rapport.

Bibliothèque standard seulement. Graine fixe. Lancer :
    python3 -B controles_a.py > sortie_controles_a.txt

Contrôles :
  K1  potentiel tiré d'un ensemble Z (étape 3 de la déduction de la question 2) :
      phi = min(dist(., Z), R) est 1-lipschitzienne, U = {phi(d)-phi(a) >= R} est dans B',
      sans cycle, et rang(I - M) >= |U| pour des M admissibles aléatoires (rang exact sur Q).
  K2  lemme du triangle transitif (question 1) : pour les étiquettes de distance propre
      >= 3R-2, aucun motif v->u, v->w, u->w ; voisinages sortants et entrants indépendants ;
      et max(Delta+, |U|/(2 Delta+ + 1)) >= (sqrt(8|U|+1)-1)/4.
  K3  cliques par familles croisées : étiquettes (1_S, 1_{[R]\\S}), |S| = floor(R/2) ;
      distance propre R, tous les arcs, matrice admissible de rang 1 ; unions disjointes.
  K4  toutes les clauses ont le même horaire : c_X(R) = |B'| (minoration identité, construction).
  K5  graphes bipartis 3-réguliers aléatoires : lemme de coupe spectral, identité
      somme des distances >= Q * (clauses coupées), et comptage des occurrences éloignées.
  K6  cube binaire recopié : la structure d'arcs de K x K à (Q, R) est celle de {1,2}^k x {1,2}^k
      à R' = floor((R-1)k/Q) + 1.
  K7  grille des bornes de la question 1 et du facteur N^{-lambda^2} de la question 2
      (ce dernier calculé à constantes beta, kappa0 laissées symboliques : on tabule l'exposant).
  K8  clauses disjointes : coût exact du choix explicite.
"""
import itertools
import math
import random
from fractions import Fraction

random.seed(93)


def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)


def rank_q(rows):
    """Rang exact sur Q (élimination de Gauss en fractions)."""
    m = [[Fraction(v) for v in row] for row in rows]
    if not m:
        return 0
    nr, nc = len(m), len(m[0])
    rk = 0
    col = 0
    for col in range(nc):
        piv = None
        for i in range(rk, nr):
            if m[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        p = m[rk][col]
        for i in range(nr):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / p
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
        if rk == nr:
            break
    return rk


def random_admissible(X, R, dens=0.7):
    n = len(X)
    M = [[0] * n for _ in range(n)]
    for i, (au, du) in enumerate(X):
        for j, (aw, dw) in enumerate(X):
            if dist(du, aw) <= R - 1 and random.random() < dens:
                M[i][j] = random.randint(-3, 3)
    return M


def i_minus(M):
    n = len(M)
    return [[(1 if i == j else 0) - M[i][j] for j in range(n)] for i in range(n)]


def is_acyclic(U, X, R):
    # arcs u->w (u != w) si dist(d_u, a_w) <= R-1 ; test par retrait de puits
    U = list(U)
    alive = set(U)
    while alive:
        sink = None
        for u in alive:
            if not any(w != u and dist(X[u][1], X[w][0]) <= R - 1 for w in alive):
                sink = u
                break
        if sink is None:
            return False
        alive.discard(sink)
    return True


def K1(trials=60):
    ok = 0
    for _ in range(trials):
        r = random.choice([2, 3, 4])
        Q = random.randint(3, 7)
        R = random.randint(1, Q)
        pts = list({tuple(random.randrange(r) for _ in range(Q)) for _ in range(random.randint(3, 9))})
        X = list({(random.choice(pts), random.choice(pts)) for _ in range(random.randint(3, 14))})
        Z = random.sample(pts, random.randint(1, len(pts)))
        phi = lambda x: min(min(dist(x, z) for z in Z), R)
        # 1-lipschitz sur tout [r]^Q (contrôle exhaustif si petit, sinon sur pts)
        cube = list(itertools.product(range(r), repeat=Q)) if r ** Q <= 800 else pts
        for x in cube[:200]:
            for y in cube[:200]:
                assert abs(phi(x) - phi(y)) <= dist(x, y)
        U = [i for i, (a, d) in enumerate(X) if phi(d) - phi(a) >= R]
        for i in U:
            assert dist(X[i][0], X[i][1]) >= R
        assert is_acyclic(U, X, R)
        for _ in range(3):
            M = random_admissible(X, R)
            assert rank_q(i_minus(M)) >= len(U)
        ok += 1
    print(f"K1 potentiel min(dist(.,Z),R) : {ok} instances, U dans B', sans cycle, rang >= |U| : OK")


def K2(trials=200):
    ok = 0
    worst = None
    for _ in range(trials):
        r = random.choice([2, 3])
        Q = random.randint(6, 10)
        R = random.randint(2, 3)
        if 3 * R - 2 > Q:
            continue
        # horaires groupés autour de quelques centres pour créer beaucoup d'arcs
        centers = [tuple(random.randrange(r) for _ in range(Q)) for _ in range(4)]

        def near(c):
            x = list(c)
            for t in random.sample(range(Q), random.randint(0, R - 1)):
                x[t] = random.randrange(r)
            return tuple(x)
        X = list({(near(random.choice(centers)), near(random.choice(centers))) for _ in range(40)})
        U = [i for i, (a, d) in enumerate(X) if dist(a, d) >= 3 * R - 2]
        arc = lambda u, w: u != w and dist(X[u][1], X[w][0]) <= R - 1
        for v in U:
            for u in U:
                for w in U:
                    if len({u, v, w}) == 3 and arc(v, u) and arc(v, w):
                        assert not arc(u, w)
        outdeg = {v: [w for w in U if arc(v, w)] for v in U}
        for v in U:
            Np = outdeg[v]
            for u in Np:
                for w in Np:
                    assert not arc(u, w)
            Nm = [u for u in U if arc(u, v)]
            for u in Nm:
                for w in Nm:
                    assert not arc(u, w)
        if U:
            D = max(len(outdeg[v]) for v in U)
            # indépendant glouton (Caro-Wei constructif : sommet de plus petit degré)
            alive = set(U)
            ind = []
            und = {v: set() for v in U}
            for v in U:
                for w in U:
                    if arc(v, w):
                        und[v].add(w)
                        und[w].add(v)
            while alive:
                v = min(alive, key=lambda x: len(und[x] & alive))
                ind.append(v)
                alive -= und[v] | {v}
            for u in ind:
                for w in ind:
                    assert not arc(u, w)
            assert len(ind) >= len(U) / (2 * D + 1) - 1e-12
            b = (math.sqrt(8 * len(U) + 1) - 1) / 4
            assert max(D, len(ind)) >= b - 1e-12
            worst = (len(U), D, len(ind), round(b, 3)) if worst is None or max(D, len(ind)) / b < worst[1] else worst
        ok += 1
    print(f"K2 étiquettes à distance >= 3R-2 : {ok} instances ; aucun triangle transitif ; voisinages indépendants ; "
          f"max(Delta+, independant glouton) >= (sqrt(8|U|+1)-1)/4 : OK")


def K3():
    for R in range(2, 8):
        a_ = R // 2
        Ss = list(itertools.combinations(range(R), a_))
        X = []
        for S in Ss:
            a = tuple(1 if t in S else 0 for t in range(R))
            d = tuple(1 - v for v in a)
            X.append((a, d))
        k = len(X)
        assert all(dist(a, d) == R for a, d in X)
        assert all(dist(X[i][1], X[j][0]) <= R - 2 for i in range(k) for j in range(k) if i != j)
        M = [[0 if i == j else -1 for j in range(k)] for i in range(k)]
        assert rank_q(i_minus(M)) == 1
        # deux copies éloignées : marqueurs de longueur L = R sur des positions propres
        L = R
        X2 = []
        for g in range(2):
            for a, d in X:
                pad = tuple([1] * L if g == 0 else [0] * L)
                pad2 = tuple([0] * L if g == 0 else [1] * L)
                X2.append((a + pad + pad2, d + pad + pad2))
        n2 = len(X2)
        M2 = [[0] * n2 for _ in range(n2)]
        for i in range(n2):
            for j in range(n2):
                if i != j and (i < k) == (j < k):
                    assert dist(X2[i][1], X2[j][0]) <= R - 1
                    M2[i][j] = -1
                if (i < k) != (j < k):
                    assert dist(X2[i][1], X2[j][0]) >= R
        assert rank_q(i_minus(M2)) == 2
        print(f"K3 R={R}: {k} étiquettes (= C({R},{a_})), distance propre R, clique bidirigée, rang 1 ; deux copies : rang 2 : OK")


def K4(trials=40):
    ok = 0
    for _ in range(trials):
        r = random.choice([2, 3, 4])
        Q = random.randint(3, 6)
        R = random.randint(1, Q)
        d0 = tuple(random.randrange(r) for _ in range(Q))
        As = list({tuple(random.randrange(r) for _ in range(Q)) for _ in range(random.randint(2, 12))})
        X = [(a, d0) for a in As]
        Bp = [i for i, (a, d) in enumerate(X) if dist(a, d) >= R]
        for u in Bp:
            for w in Bp:
                assert not (u != w and dist(X[u][1], X[w][0]) <= R - 1)
        # construction : M[u,u] = 1 hors de B', 0 ailleurs
        n = len(X)
        M = [[(1 if (i == j and i not in Bp) else 0) for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                if M[i][j] != 0:
                    assert dist(X[i][1], X[j][0]) <= R - 1
        assert rank_q(i_minus(M)) == len(Bp)
        for _ in range(2):
            assert rank_q(i_minus(random_admissible(X, R))) >= len(Bp)
        ok += 1
    print(f"K4 clauses de même horaire : {ok} instances, c_X(R) = |B'| exactement : OK")


def random_cubic_bipartite(n):
    """Graphe biparti 3-régulier simple (variables x clauses), modèle de configuration avec rejet.
    Retourne la liste des clauses (triplets de variables distinctes)."""
    while True:
        stubs = [v for v in range(n) for _ in range(3)]
        random.shuffle(stubs)
        clauses = [tuple(stubs[3 * e:3 * e + 3]) for e in range(n)]
        if all(len(set(c)) == 3 for c in clauses):
            pairs = set()
            okk = True
            for e, c in enumerate(clauses):
                for v in c:
                    if (e, v) in pairs:
                        okk = False
                    pairs.add((e, v))
            if okk:
                return clauses


def sigma2_sq(clauses, n, iters=3000):
    """Deuxième valeur propre de N N^T (n x n), par itération de puissance orthogonale à 1."""
    A = [[0] * n for _ in range(n)]
    for c in clauses:
        for v in c:
            for w in c:
                A[v][w] += 1
    x = [random.gauss(0, 1) for _ in range(n)]
    lam = 0.0
    for _ in range(iters):
        m = sum(x) / n
        x = [xi - m for xi in x]
        y = [sum(A[i][j] * x[j] for j in range(n)) for i in range(n)]
        m = sum(y) / n
        y = [yi - m for yi in y]
        nrm = math.sqrt(sum(v * v for v in y))
        num = sum(a * b for a, b in zip(x, y))
        den = sum(a * a for a in x)
        lam = num / den
        x = [v / nrm for v in y]
    return lam  # = sigma_2^2 (A = N N^T a pour valeurs propres sigma_i^2)


def K5(graphs=6):
    for gi in range(graphs):
        n = random.choice([24, 30, 36])
        clauses = random_cubic_bipartite(n)
        s2 = sigma2_sq(clauses, n)
        gamma0 = 9 - s2
        # lemme de coupe : parties de taille <= 2n/r
        for _ in range(40):
            r = random.choice([4, 5, 6, 8])
            # partition équilibrée aléatoire
            perm = list(range(n))
            random.shuffle(perm)
            cap = (2 * n) // r
            parts = {}
            letter = [0] * n
            # on remplit r lettres jusqu'à cap
            sizes = [0] * r
            for v in perm:
                g = random.choice([g for g in range(r) if sizes[g] < cap])
                sizes[g] += 1
                letter[v] = g
            pmax = max(sizes)
            split = sum(1 for c in clauses if len({letter[v] for v in c}) >= 2)
            assert split >= gamma0 * (n - pmax) / 6 - 1e-6, (split, gamma0, n, pmax)
        # identité somme des distances >= Q * somme des clauses coupées, horaires équilibrés
        r, Q = 4, 8
        cap = (2 * n) // r
        a = [[0] * Q for _ in range(n)]
        for t in range(Q):
            perm = list(range(n))
            random.shuffle(perm)
            for i, v in enumerate(perm):
                a[v][t] = i % r  # n/r par lettre <= 2n/r
        dd = [[random.randrange(r) for _ in range(Q)] for _ in range(n)]
        # meilleur choix glouton de d_e : lettre majoritaire (minimise les désaccords)
        for e, c in enumerate(clauses):
            for t in range(Q):
                cnt = {}
                for v in c:
                    cnt[a[v][t]] = cnt.get(a[v][t], 0) + 1
                dd[e][t] = max(cnt, key=cnt.get)
        tot = sum(dist(a[v], dd[e]) for e, c in enumerate(clauses) for v in c)
        splits = sum(1 for t in range(Q) for c in clauses if len({a[v][t] for v in c}) >= 2)
        assert tot >= splits
        mean = tot / (3 * n * Q)
        s = mean / 2
        ms = sum(1 for e, c in enumerate(clauses) for v in c if dist(a[v], dd[e]) >= s * Q)
        assert ms >= 3 * n * (mean - s) / (1 - s) - 1e-9
        print(f"K5 graphe {gi}: n={n}, sigma2^2={s2:.4f}, 9-sigma2^2={gamma0:.4f} ; coupe >= (9-s2^2)(n-pmax)/6 sur 40 partitions : OK ; "
              f"somme dist {tot} >= Q*coupées {splits} ; occurrences éloignées {ms} >= {3*n*(mean-s)/(1-s):.2f} : OK")


def K6():
    for k in range(1, 4):
        for rep in range(1, 4):
            Q = k * rep
            cube = list(itertools.product((1, 2), repeat=k))
            K = [tuple(x[t // rep] for t in range(Q)) for x in cube]
            for R in range(1, Q + 1):
                Rp = (R - 1) * k // Q + 1
                for i, x in enumerate(K):
                    for j, y in enumerate(K):
                        assert (dist(x, y) <= R - 1) == (dist(cube[i], cube[j]) <= Rp - 1)
    print("K6 cube binaire recopié : arcs de K x K à (Q,R) = arcs de {1,2}^k x {1,2}^k à R' = floor((R-1)k/Q)+1 : OK (k<=3, Q<=9)")


def K7():
    print("K7 grille, borne de la question 1 (iii) : b(U) = (sqrt(8U+1)-1)/4 (entier : plafond)")
    for U in [1, 2, 3, 5, 10, 21, 50, 100, 1000, 10**4, 10**6]:
        b = (math.sqrt(8 * U + 1) - 1) / 4
        print(f"   |U| = {U:>8} : c_X(R) >= {math.ceil(b - 1e-12)}  (b = {b:.3f})")
    print("K7 grille, question 2 : exposant -(R/(beta s Q))^2 * ln N, en unités de (beta s)^-2 : t^2 ln N")
    for N in [2 ** 10, 2 ** 20, 2 ** 40]:
        row = []
        for t in [0.001, 0.01, 0.05, 0.1]:
            row.append(f"t={t}: {t * t * math.log(N):.4f}")
        print(f"   N = 2^{int(math.log2(N))} : " + " ; ".join(row))
    print("   seuil de la fraction constante : t <= beta s / sqrt(ln N) ; ln N = ", [round(math.log(2 ** e), 2) for e in (10, 20, 40)])


def K8():
    for m in [3, 10, 100, 1000]:
        n = 3 * m
        r = 2 * m
        Q = 3 * n + 1
        R = 1
        q = (3 * n * R) // Q
        assert q == 0
        # équilibre : à chaque position, la clause j porte la lettre j ; 3 variables par lettre <= 2n/r = 3
        assert 3 <= 2 * n / r
        E = math.log2(2 * Q * r) + 0 + 0 + 2 * n / r
        print(f"K8 clauses disjointes, n={n}: r={r}, Q={Q}, R=1, q=0, c=0 : E = log2(2Qr) + 2n/r = {E:.3f} ; log2 n = {math.log2(n):.3f}")


if __name__ == "__main__":
    K1()
    K2()
    K3()
    K4()
    K5()
    K6()
    K7()
    K8()
    print("Tous les contrôles sont passés.")
