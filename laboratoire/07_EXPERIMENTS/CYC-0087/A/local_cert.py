# CYC-0087, explorateur A : appartenance d'un polynôme à l'idéal du codage figé
# d'un petit graphe, au degré d (convention deg(g_p * p) <= d), sur F_p ou sur Q,
# avec extraction d'un certificat explicite et vérification indépendante.
#
# Les axiomes (B) sont traités par réduction multilinéaire : ML(m*p) - m*p est une
# combinaison de multiples de (B) de degré <= deg(m*p), donc on travaille dans
# l'espace des polynômes multilinéaires.
#
# Usage : python3 -B local_cert.py      (exécute les contrôles du rapport)
import itertools
from fractions import Fraction


class Field:
    def __init__(self, p):
        self.p = p
    def norm(self, x):
        return x % self.p if self.p else Fraction(x)
    def inv(self, x):
        return pow(x, self.p - 2, self.p) if self.p else 1 / Fraction(x)


def axioms(nv, edges):
    """Axiomes S, U, A du codage figé ; un polynôme = dict {frozenset(variables): coef}."""
    var = lambda v, a: 3 * v + a
    ax = []
    for v in range(nv):
        P = {frozenset([var(v, a)]): 1 for a in range(3)}; P[frozenset()] = -1
        ax.append(('S', (v,), P))
        for a, b in itertools.combinations(range(3), 2):
            ax.append(('U', (v, a, b), {frozenset([var(v, a), var(v, b)]): 1}))
    for (u, v) in edges:
        for a in range(3):
            ax.append(('A', (u, v, a), {frozenset([var(u, a), var(v, a)]): 1}))
    return ax


def mlmul(m, P, F):
    out = {}
    for t, c in P.items():
        x = m | t
        out[x] = F.norm(out.get(x, 0) + c)
    return {t: c for t, c in out.items() if c}


def member(nv, edges, target, d, F):
    """Renvoie None si target n'est pas dans l'espace de degré d, sinon un certificat
    [(monôme m, axiome), coef] tel que sum coef * ML(m * axiome) = target."""
    ax = axioms(nv, edges)
    N = 3 * nv
    gens = []
    for name, data, P in ax:
        dp = max(len(t) for t in P)
        for e in range(0, d - dp + 1):
            for m in itertools.combinations(range(N), e):
                m = frozenset(m)
                Q = mlmul(m, P, F)
                if Q:
                    gens.append(((tuple(sorted(m)), name, data), Q))
    # élimination avec suivi des combinaisons
    order = {}
    def key(t):
        if t not in order:
            order[t] = len(order)
        return order[t]
    pivots = {}  # colonne -> (ligne, combinaison)
    def reduce(row, comb):
        row = dict(row); comb = dict(comb)
        while row:
            c = min(row, key=key)
            if c not in pivots:
                return row, comb, c
            prow, pcomb = pivots[c]
            f = row[c]
            for t, x in prow.items():
                y = F.norm(row.get(t, 0) - f * x)
                if y: row[t] = y
                else: row.pop(t, None)
            for g, x in pcomb.items():
                y = F.norm(comb.get(g, 0) - f * x)
                if y: comb[g] = y
                else: comb.pop(g, None)
        return row, comb, None
    for gi, (g, Q) in enumerate(gens):
        row, comb, c = reduce(Q, {gi: F.norm(1)})
        if c is not None:
            inv = F.inv(row[c])
            pivots[c] = ({t: F.norm(x * inv) for t, x in row.items()},
                         {h: F.norm(x * inv) for h, x in comb.items()})
    row, comb, c = reduce(target, {})
    if c is not None:
        return None
    # target - sum comb*gens = 0  =>  target = sum (-comb) * gens
    cert = [(gens[gi][0], F.norm(-x)) for gi, x in comb.items()]
    # vérification indépendante
    acc = {}
    for gi, x in comb.items():
        for t, y in gens[gi][1].items():
            acc[t] = F.norm(acc.get(t, 0) - x * y)
    for t, y in target.items():
        acc[t] = F.norm(acc.get(t, 0) - y)
    assert all(v == 0 for v in acc.values()), 'certificat faux'
    return cert


def s_arc(u, v):
    return {frozenset([3 * u + a, 3 * v + (a + 1) % 3]): 1 for a in range(3)}


def add(P, Q, c, F):
    R = dict(P)
    for t, x in Q.items():
        y = F.norm(R.get(t, 0) + c * x)
        if y: R[t] = y
        else: R.pop(t, None)
    return R


def w_arc(u, v, F):
    return add(add({}, s_arc(u, v), 1, F), s_arc(v, u), -1, F)


def mindeg(nv, edges, target, F, dmax=8):
    for d in range(0, dmax + 1):
        cert = member(nv, edges, target, d, F)
        if cert is not None:
            return d, cert
    return None, None


def show(cert):
    lines = []
    for (m, name, data), c in sorted(cert, key=lambda z: (len(z[0][0]), z[0])):
        mon = '*'.join(f'x{v//3}{"abc"[v%3]}' for v in m) or '1'
        lines.append(f'    {c} * {mon} * {name}{data}')
    return '\n'.join(lines)


if __name__ == '__main__':
    C4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    for p in (2, 0, 3, 1000003):
        F = Field(p)
        nom = 'Q' if p == 0 else f'F_{p}'
        S = {}
        W = {}
        for u, v in [(0, 1), (1, 2), (2, 3), (3, 0)]:
            S = add(S, s_arc(u, v), 1, F)
            W = add(W, w_arc(u, v, F), 1, F)
        if p == 2:
            d, cert = mindeg(4, C4, S, F)
            print(f'{nom} : S(F) sur un 4-cycle, degré minimal {d}, certificat à {len(cert)} termes')
            print(show(cert))
        d, cert = mindeg(4, C4, W, F)
        print(f'{nom} : W(F) sur un 4-cycle, degré minimal {d}, certificat à {len(cert)} termes')
        # arête : s(u,v)+s(v,u)-1 ; w(u,v)^2 - 1
        E = [(0, 1)]
        T = add(add(s_arc(0, 1), s_arc(1, 0), 1, F), {frozenset(): 1}, -1, F)
        d2, _ = mindeg(2, E, T, F)
        w = w_arc(0, 1, F)
        w2 = {}
        for t1, c1 in w.items():
            for t2, c2 in w.items():
                t = t1 | t2
                w2[t] = F.norm(w2.get(t, 0) + c1 * c2)
        w2 = add({t: c for t, c in w2.items() if c}, {frozenset(): 1}, -1, F)
        d3, _ = mindeg(2, E, w2, F)
        print(f'{nom} : arête, s(u,v)+s(v,u)-1 au degré {d2} ; w(u,v)^2-1 au degré {d3}')
