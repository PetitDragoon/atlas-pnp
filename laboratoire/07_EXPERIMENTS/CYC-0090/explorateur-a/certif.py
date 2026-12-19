"""Certificat exhaustif « rang > r » (r <= 3) pour un vecteur Psi de Z[i]^(2^n).

Principe (voir rapport, Dérivation, lemme 3).
* rang <= 1 : Psi proportionnel à un terme.
* rang <= 2 : dans le quotient V / <Psi>, deux termes ont des images
  proportionnelles (ou une image nulle).
* rang <= 3 : il existe g1 tel que, dans V / <Psi, g1>, deux autres termes
  ont des images proportionnelles (ou une image nulle).  Par symétrie on
  ne parcourt g1 que parmi des représentants d'orbites du groupe G qui
  fixe Psi (permutations de coordonnées par des applications affines
  inversibles de F_2^n, et conjugaison complexe si Psi est réel).

Tout est calculé modulo un premier P = 1 mod 4 où i a une racine.  Le rang
modulo P d'une matrice de Z[i] est au plus son rang sur Q(i) ; donc toute
vraie dépendance apparaît modulo P.  Chaque candidat modulo P est ensuite
contrôlé modulo un second premier P2, puis, s'il survit, exactement sur
Q(i) en fractions.  « Aucun candidat exact » est donc une preuve.
"""
from fractions import Fraction
from stab import stabilizer_states, to_modp, to_gauss, normalize, P, I

# second premier = 1 mod 4
def _find_prime_1mod4(start):
    def isprime(m):
        if m < 2:
            return False
        d = 2
        while d * d <= m:
            if m % d == 0:
                return False
            d += 1
        return True
    m = start
    while not (m % 4 == 1 and isprime(m)):
        m += 1
    return m


P2 = _find_prime_1mod4(2000000000)
I2 = None
for g in range(2, 200):
    c = pow(g, (P2 - 1) // 4, P2)
    if c * c % P2 == P2 - 1:
        I2 = c
        break


def gmod(v, p, i):
    return [(a + b * i) % p for (a, b) in v]


def rank_mod(rows, p):
    M = [list(r) for r in rows]
    rk = 0
    ncol = len(M[0])
    for c in range(ncol):
        piv = None
        for r in range(rk, len(M)):
            if M[r][c] % p:
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c]:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


# ---- arithmétique exacte dans Q(i) : couples de Fraction
def gq(a):
    return (Fraction(a[0]), Fraction(a[1]))


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def rank_exact(rows):
    M = [[gq(x) for x in r] for r in rows]
    rk = 0
    ncol = len(M[0])
    for c in range(ncol):
        piv = None
        for r in range(rk, len(M)):
            if M[r][c] != (0, 0):
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = ginv(M[rk][c])
        M[rk] = [gmul(x, inv) for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != (0, 0):
                f = M[r][c]
                M[r] = [gsub(x, gmul(f, y)) for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def proj_key(v):
    """Point projectif d'un vecteur mod P (None si nul)."""
    for x in v:
        if x:
            inv = pow(x, P - 2, P)
            return tuple(y * inv % P for y in v)
    return None


def permute(st, perm):
    return tuple(st[perm[x]] for x in range(len(st)))


def conj(st):
    return tuple(-1 if e < 0 else (-e) & 3 for e in st)


def close_group(gens, N):
    ident = tuple(range(N))
    G = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                c = tuple(g[h[x]] for x in range(N))
                if c not in G:
                    G.add(c)
                    new.append(c)
        frontier = new
    return list(G)


def orbit_reps(states, group, use_conj):
    rep_of = {}
    reps = []
    for s in states:
        if s in rep_of:
            continue
        orb = set()
        for g in group:
            t = normalize(list(permute(s, g)))
            orb.add(t)
            if use_conj:
                orb.add(normalize(list(conj(t))))
        for t in orb:
            rep_of[t] = s
        reps.append((s, len(orb)))
    return reps


class Certifier:
    def __init__(self, n, states=None):
        self.n = n
        self.N = 1 << n
        self.states = states if states is not None else stabilizer_states(n)
        self.mods = [to_modp(s) for s in self.states]
        self.gauss = None

    def exact_dependent(self, psi_gauss, idxs):
        """Psi est-il dans le sous-espace engendré par les termes idxs ?
        Contrôle modulo P2 puis exact sur Q(i)."""
        rows_g = [to_gauss(self.states[j]) for j in idxs]
        r_g = len(idxs)
        rows2 = [gmod(r, P2, I2) for r in rows_g]
        full2 = rank_mod(rows2 + [gmod(psi_gauss, P2, I2)], P2)
        if full2 == rank_mod(rows2, P2) + 1:
            return False   # Psi hors du sous-espace : candidat parasite
        re = rank_exact(rows_g)
        rf = rank_exact(rows_g + [psi_gauss])
        return rf == re

    def rank_le1(self, psi_gauss):
        k = proj_key(gmod(psi_gauss, P, I))
        hits = [j for j, m in enumerate(self.mods) if proj_key(m) == k]
        return [j for j in hits if self.exact_dependent(psi_gauss, [j])]

    def rank_le2(self, psi_gauss):
        psi = gmod(psi_gauss, P, I)
        j0 = next(j for j, x in enumerate(psi) if x)
        inv = pow(psi[j0], P - 2, P)
        w = [x * inv % P for x in psi]
        table = {}
        cands = []
        for idx, g in enumerate(self.mods):
            c = g[j0]
            red = [(a - c * b) % P for a, b in zip(g, w)] if c else g
            k = proj_key(red)
            if k is None:
                cands.append((idx,))
                continue
            if k in table:
                cands.append((table[k], idx))
            else:
                table[k] = idx
        exact = [c for c in cands if self.exact_dependent(psi_gauss, list(c))]
        return len(cands), exact

    def rank_le3(self, psi_gauss, reps, log=None, max_exact=50):
        """reps : indices (dans self.states) des représentants de g1."""
        psi = gmod(psi_gauss, P, I)
        n_mod = 0
        exact = []
        for t, i1 in enumerate(reps):
            g1 = self.mods[i1]
            # base réduite de W = <psi, g1>
            j0 = next(j for j, x in enumerate(psi) if x)
            inv = pow(psi[j0], P - 2, P)
            w1 = [x * inv % P for x in psi]
            c = g1[j0]
            h = [(a - c * b) % P for a, b in zip(g1, w1)]
            j1 = next((j for j, x in enumerate(h) if x), None)
            if j1 is None:
                n_mod += 1
                if self.exact_dependent(psi_gauss, [i1]):
                    exact.append((i1,))
                continue
            inv = pow(h[j1], P - 2, P)
            w2 = [x * inv % P for x in h]
            c = w1[j1]
            if c:
                w1 = [(a - c * b) % P for a, b in zip(w1, w2)]
            table = {}
            for idx, g in enumerate(self.mods):
                if idx == i1:
                    continue
                a0, a1 = g[j0], g[j1]
                red = [(x - a0 * y - a1 * z) % P for x, y, z in zip(g, w1, w2)]
                k = proj_key(red)
                if k is None:
                    cand = (i1, idx)
                elif k in table:
                    cand = (i1, table[k], idx)
                else:
                    table[k] = idx
                    continue
                n_mod += 1
                if self.exact_dependent(psi_gauss, list(cand)):
                    exact.append(cand)
                    if len(exact) >= max_exact:
                        return n_mod, exact
            if log and (t + 1) % 100 == 0:
                log(f"  ... {t+1}/{len(reps)} représentants, candidats mod P : {n_mod}, exacts : {len(exact)}")
        return n_mod, exact
