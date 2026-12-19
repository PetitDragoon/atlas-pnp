"""Valeurs exactes des témoins : max|D|, nu(S), largeur, erreurs optimales (décision, restitution)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from itertools import product, combinations
from semirings import *


def nu_and_width(S):
    nz = [x for x in S.E if x != S.zero]
    nu, w = 0, 0
    for m in range(1, len(nz) + 1):
        for Y in combinations(nz, m):
            if all(not S.le(Y[i], Y[j]) for i in range(m) for j in range(m) if i != j):
                w = max(w, m)
            h = sum_(S, [S.mul(Y[i], Y[j]) for i in range(m) for j in range(m) if i != j])
            if all(S.add(h, S.mul(y, y)) != h for y in Y):
                nu = max(nu, m)
    return nu, w


def all_points(S, n):
    return product(S.E, repeat=2 * n)


def canon_partition(vals, V):
    keys = ['bot'] + V
    groups = {}
    for k in keys:
        groups.setdefault(vals[k], []).append(k)
    return frozenset(frozenset(g) for g in groups.values())


def best(Cstate, k, parts, pi, mode, memo):
    """Succès bayésien maximal (valeur, ligne (alpha,beta)) depuis l'état C avec k requêtes."""
    key = (Cstate, k)
    if key in memo:
        return memo[key]
    # arrêt
    if mode == 'dec':
        vb = pi['bot'] if 'bot' in Cstate else (Fr(0), (Fr(0), Fr(0)))
        vb = pi['bot'] if 'bot' in Cstate else None
        sv = sum((pi[x][0] for x in Cstate if x != 'bot'), Fr(0))
        sl = (sum((pi[x][1][0] for x in Cstate if x != 'bot'), Fr(0)), sum((pi[x][1][1] for x in Cstate if x != 'bot'), Fr(0)))
        cand = [(sv, sl)]
        if vb is not None:
            cand.append(vb)
    else:
        cand = [pi[x] for x in Cstate] or [(Fr(0), (Fr(0), Fr(0)))]
    res = max(cand, key=lambda t: t[0])
    if k > 0:
        for P in parts:
            tot, a, b = Fr(0), Fr(0), Fr(0)
            for B in P:
                C2 = Cstate & B
                if C2:
                    v, (al, be) = best(C2, k - 1, parts, pi, mode, memo)
                    tot += v; a += al; b += be
            if tot > res[0]:
                res = (tot, (a, b))
    memo[key] = res
    return res


def optimal_error(parts, V, q, mode):
    """Prior symétrique : pi(bot)=p, pi(a)=(1-p)/N. min_p max_arbre succès -> erreur = 1 - ce min."""
    N = len(V)
    full = frozenset(['bot'] + V)

    def evalp(p):
        pi = {'bot': (p, (Fr(0), Fr(1)))}
        for a in V:
            pi[a] = ((1 - p) / N, (Fr(1, N), Fr(-1, N)))
        return best(full, q, parts, pi, mode, {})
    lines = []
    for p in [Fr(0), Fr(1), Fr(1, 2)]:
        lines.append(evalp(p)[1])
    for _ in range(200):
        # minimise max des lignes sur [0,1]
        cands = {Fr(0), Fr(1)}
        for (a1, b1), (a2, b2) in combinations(lines, 2):
            if b1 != b2:
                p = (a2 - a1) / (b1 - b2)
                if 0 <= p <= 1:
                    cands.add(p)
        pstar = min(cands, key=lambda p: max(a + b * p for a, b in lines))
        env = max(a + b * pstar for a, b in lines)
        v, ln = evalp(pstar)
        if v <= env:
            return 1 - env, pstar
        lines.append(ln)
    raise RuntimeError


def run(S, n, qs=(1, 2, 3)):
    V = [a for a in indices(n)]
    N = len(V)
    maxD = 0
    Dfam = set()
    parts = set()
    redundant = None
    for z in all_points(S, n):
        D = D_of(S, n, z)
        maxD = max(maxD, len(D))
        Dfam.add(frozenset(D))
        vals = partition(S, n, z)
        P = canon_partition(vals, V)
        parts.add(P)
        # irredondance : chaque carré hors de H + autres carrés
        if len(D) >= 2 and redundant is None:
            x = ux(S, n, z); h = Hval(S, n, x)
            for a in D:
                rest = sum_(S, [h] + [S.mul(x[b], x[b]) for b in D if b != a])
                if S.add(rest, S.mul(x[a], x[a])) == rest:
                    redundant = (z, D, a)
                    break
    U = {}
    fam = list(Dfam)
    for q in qs:
        best_u = 0
        for T in product(fam, repeat=min(q, len(fam))):
            best_u = max(best_u, len(frozenset().union(*T)))
        U[q] = best_u
    out = {'maxD': maxD, 'nfam': len(Dfam), 'nparts': len(parts), 'U': U, 'redundant': redundant}
    out['dec'], out['res'] = {}, {}
    for q in qs:
        e, p = optimal_error(list(parts), V, q, 'dec')
        out['dec'][q] = (e, p, Fr(N - U[q], 2 * N - U[q]))
        e2, p2 = optimal_error(list(parts), V, q, 'res')
        out['res'][q] = (e2, p2, Fr(N - U[q], N + 1))
    # D-ensembles de taille maximale : valeurs séparées ?
    return out


if __name__ == '__main__':
    for mk in ALL:
        S = mk()
        S.check()
        nu, w = nu_and_width(S)
        print(f"== {S.name} : |S|={len(S.E)} nu={nu} largeur={w}")
        for n in (1, 2):
            o = run(S, n)
            print(f"  n={n} max|D|={o['maxD']} #familles D={o['nfam']} #partitions={o['nparts']} U={o['U']}")
            for q in (1, 2, 3):
                e, p, f = o['dec'][q]
                e2, p2, f2 = o['res'][q]
                print(f"    q={q} decision={e} (p*={p}, formule (N-U)/(2N-U)={f})  restitution={e2} (p*={p2}, (N-U)/(N+1)={f2})")
            if o['redundant']:
                print("    exemple redondant :", o['redundant'])
        sys.stdout.flush()
