"""CYC-0082, explorateur C : noyau commun, écrit pour ce cycle (aucun script du jet ni de cas16.py).

Conventions. Un point x de {0,1}^n est un entier ; le bit i est la coordonnée i (0 ≤ i < n).
Une fonction f d'arité n est une liste de 2^n bits. A est donné par ses mots de 5 lettres :
la lettre j du mot est la valeur de la ligne j dans la colonne.
f est une symétrie (polymorphisme) de (A, OU_5) si, pour toute matrice 5 × n à colonnes dans A,
au moins une des cinq lignes est envoyée sur 1.
"""
import itertools, math, random

A_MOTS = ("00111", "01011", "01100", "01101", "10001", "10010")
A = [tuple(int(c) for c in w) for w in A_MOTS]


def lignes_de(colonnes, n):
    """Les cinq lignes (entiers) d'une matrice dont la colonne i est le mot colonnes[i]."""
    return tuple(sum(colonnes[i][j] << i for i in range(n)) for j in range(5))


def est_symetrie(f, n):
    """Contrôle direct, par énumération des 6^n matrices (indépendant de tout codage SAT)."""
    # programmation dynamique sur les colonnes : ensemble des 5-uplets de lignes partiels
    # trop coûteux en mémoire au-delà de n = 7 ; on énumère donc, avec coupure par préfixe.
    plein = (1 << n) - 1
    for cols in itertools.product(A, repeat=n):
        if not any(f[r] for r in lignes_de(cols, n)):
            return False, cols
    return True, None


def est_symetrie_rapide(f, n):
    """Même contrôle, énumération itérative (lignes construites colonne par colonne)."""
    pile = [(0, (0, 0, 0, 0, 0))]
    while pile:
        i, rows = pile.pop()
        if i == n:
            if not (f[rows[0]] or f[rows[1]] or f[rows[2]] or f[rows[3]] or f[rows[4]]):
                return False, rows
            continue
        b = 1 << i
        for a in A:
            pile.append((i + 1, tuple(rows[j] | (b if a[j] else 0) for j in range(5))))
    return True, None


def pliee(f, n):
    plein = (1 << n) - 1
    return all(f[x] != f[plein ^ x] for x in range(1 << n))


def idempotente(f, n):
    return f[0] == 0 and f[(1 << n) - 1] == 1


def sens(f, n, i):
    """+1 croissante, -1 décroissante, 0 fictive, None si non monotone en la coordonnée i."""
    b = 1 << i; up = down = False
    for x in range(1 << n):
        if x & b: continue
        if f[x] < f[x | b]: up = True
        elif f[x] > f[x | b]: down = True
    if up and down: return None
    return 1 if up else (-1 if down else 0)


def unate(f, n):
    return all(sens(f, n, i) is not None for i in range(n))


def influences_p(f, n, p):
    """Inf_i^(p)[f] = Pr_{x ~ mu_p}[f(x) != f(x xor e_i)] (convention de Banakh–Michno, déf. « Influence »)."""
    poids = [p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    inf = [0.0] * n
    for x in range(1 << n):
        w = poids[bin(x).count("1")]
        for i in range(n):
            if f[x] != f[x ^ (1 << i)]:
                inf[i] += w
    return inf


def influences_shapley(f, n):
    """Inf_i^Sh[f] = somme sur les x pivots de |x|!(n-|x|)!/(n+1)! = intégrale sur p des influences biaisées (prop. 2.3)."""
    poids = [math.factorial(k) * math.factorial(n - k) / math.factorial(n + 1) for k in range(n + 1)]
    inf = [0.0] * n
    for x in range(1 << n):
        w = poids[bin(x).count("1")]
        for i in range(n):
            if f[x] != f[x ^ (1 << i)]:
                inf[i] += w
    return inf


def mineur(f, n, pi, m):
    """f^pi(y) = f(y_pi(0), ..., y_pi(n-1)), pi : [n] -> [m]."""
    g = [0] * (1 << m)
    for y in range(1 << m):
        x = 0
        for i in range(n):
            if (y >> pi[i]) & 1: x |= 1 << i
        g[y] = f[x]
    return g


def couplages(elts):
    """Tous les découpages de la liste elts en paires (les 2-à-1 à renommage près)."""
    if not elts:
        yield []
        return
    a = elts[0]
    for k in range(1, len(elts)):
        b = elts[k]
        reste = elts[1:k] + elts[k + 1:]
        for c in couplages(reste):
            yield [(a, b)] + c


def carte_de(couplage, n2):
    pi = [0] * n2
    for k, (a, b) in enumerate(couplage):
        pi[a] = pi[b] = k
    return pi


def de_vote(poids, seuil=None):
    """Fonction seuil x -> [sum w_i l_i > 0] ; poids signés : un poids négatif nie la coordonnée.
    f(x) = 1 ssi sum_{w_i>0} w_i x_i + sum_{w_i<0} |w_i| (1-x_i) > W/2, W = sum |w_i| (sans égalité)."""
    n = len(poids); W = sum(abs(w) for w in poids)
    f = []
    for x in range(1 << n):
        s = sum((abs(w) if ((x >> i) & 1) == (w > 0) else 0) for i, w in enumerate(poids))
        assert 2 * s != W, "égalité"
        f.append(int(2 * s > W))
    return f
