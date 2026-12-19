# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B q3_q4_erreurs_exactes.py > q3_q4_sortie.txt
"""Questions 3 et 4 : erreurs optimales exactes (Fraction), 𝒵 = S^{2n}, n = 1, 2, q = 1, 2, 3.

Méthode, indépendante des formules : principe minimax (jeu fini : arbres déterministes
contre les N + 1 entrées). 𝒵 = S^{2n} est stable par les échanges de rails, qui
translatent les indices ; la valeur max_π min_T err_π(T) est atteinte en une loi π
invariante : π(0) = w, π(δ_a) = (1 - w)/N. Pour w fixé, le meilleur arbre adaptatif
s'obtient par programmation dynamique sur les ensembles d'entrées compatibles. Comme le
succès d'un arbre vaut w·s0 + (1 - w)·s1/N avec s0 ∈ {0,1}, il suffit de garder, par
état, le meilleur s1 avec s0 = 1 et le meilleur s1 tout court. On maximise ensuite en w
le minimum de deux fonctions affines.
On compare à (1-κ)/(2-κ) (décision), κ = C_q/N et κ = 1/τ* (PL exact par sommets),
et à (N - C_q)/(N + 1) (restitution). On calcule aussi l'optimum non adaptatif."""
import os, sys, itertools
from fractions import Fraction as Fr
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *

NEGINF = None


def partitions_et_D(S, n):
    idx = indices(n)
    parts, Ds = set(), set()
    for z in points(S, n):
        D, u, h = D_set(S, z, n)
        Ds.add(D)
        lab = [h] + [S.add(h, S.mul(u[a], u[a])) for a in idx]
        canon, sig = {}, []
        for v in lab:
            canon.setdefault(v, len(canon))
            sig.append(canon[v])
        parts.add(tuple(sig))
    return parts, Ds


def scinder(A, sig):
    d = {}
    for x in A:
        d.setdefault(sig[x], set()).add(x)
    return [frozenset(p) for p in d.values()]


def resoudre(parts, N, q, mode, adaptatif=True):
    """Renvoie (best1, bestall) : meilleur s1 avec 0 juste (None si impossible), meilleur s1."""
    def feuille(A):
        a_set = A - {0}
        if mode == 'decision':
            return (0 if 0 in A else None, len(a_set))
        return (0 if 0 in A else None, 1 if a_set else 0)

    def combine(morceaux, r):
        b1, ba = 0, 0
        for P in morceaux:
            x1, xa = V(P, r)
            b1 += x1 if 0 in P else xa
            ba += xa
        return b1, ba

    @lru_cache(maxsize=None)
    def V(A, r):
        b1, ba = feuille(A)
        if r == 0 or len(A) <= 1:
            return b1, ba
        for sig in parts:
            m = scinder(A, sig)
            if len(m) == 1:
                continue
            c1, ca = combine(m, r - 1)
            if 0 in A and (b1 is None or c1 > b1):
                b1 = c1
            ba = max(ba, ca)
        return b1, ba

    racine = frozenset(range(N + 1))
    if adaptatif:
        return V(racine, q)
    # non adaptatif : q points fixés, puis feuille
    best1, bestall = 0, 0
    lst = sorted(parts)
    for combo in itertools.combinations_with_replacement(lst, q):
        blocs = [racine]
        for sig in combo:
            blocs = [P for B_ in blocs for P in scinder(B_, sig)]
        s1_0 = sum(feuille(P)[0] for P in blocs if 0 in P)
        s1_all = sum(feuille(P)[1] for P in blocs)
        best1, bestall = max(best1, s1_0 + sum(feuille(P)[1] for P in blocs if 0 not in P)), max(bestall, s1_all)
    return best1, bestall


def erreur_minimax(b1, ba, N):
    """max_{w∈[0,1]} min(1 - w - (1-w) b1/N, 1 - (1-w) ba/N)."""
    f1 = lambda w: 1 - w - (1 - w) * Fr(b1, N)
    f2 = lambda w: 1 - (1 - w) * Fr(ba, N)
    cands = [Fr(0), Fr(1)]
    # f1 = f2 : -w + (1-w)(ba-b1)/N = 0 -> w (1 + (ba-b1)/N) = (ba-b1)/N
    d = Fr(ba - b1, N)
    if 1 + d != 0:
        w = d / (1 + d)
        if 0 <= w <= 1:
            cands.append(w)
    return max(min(f1(w), f2(w)) for w in cands)


def tau_etoile(aretes, N):
    """max Σ y_v, Σ_{v∈e} y_v ≤ 1, y ≥ 0 ; énumération des sommets (Fraction)."""
    cons = [([1 if v in e else 0 for v in range(N)], Fr(1)) for e in aretes]
    cons += [([-1 if v == j else 0 for v in range(N)], Fr(0)) for j in range(N)]
    best = Fr(0)
    for choix in itertools.combinations(range(len(cons)), N):
        M = [[Fr(x) for x in cons[i][0]] + [cons[i][1]] for i in choix]
        # Gauss
        ok = True
        for c in range(N):
            piv = next((r for r in range(c, N) if M[r][c] != 0), None)
            if piv is None:
                ok = False; break
            M[c], M[piv] = M[piv], M[c]
            for r in range(N):
                if r != c and M[r][c] != 0:
                    t = M[r][c] / M[c][c]
                    M[r] = [M[r][k] - t * M[c][k] for k in range(N + 1)]
        if not ok:
            continue
        y = [M[i][N] / M[i][i] for i in range(N)]
        if all(sum(a * b for a, b in zip(cl, y)) <= rhs for cl, rhs in cons):
            best = max(best, sum(y))
    return best


def unions(Ds, q, N):
    U = {frozenset()}
    for _ in range(q):
        U = {u | D for u in U for D in Ds}
    return U


if __name__ == '__main__':
    print('S       n  q  C_q  kappa(=1/tau*)  err_dec  (1-k)/(2-k)  err_rest  (N-C)/(N+1)  rest_non_adapt  b1/ba(rest)')
    for S in FINIS:
        for n in (1, 2):
            N = 2 ** n
            parts, Ds = partitions_et_D(S, n)
            idx = indices(n)
            # D en indices 1..N
            Dn = {frozenset(idx.index(a) + 1 for a in D) for D in Ds}
            for q in (1, 2, 3):
                Us = unions(Dn, q, N)
                C = max(len(u) for u in Us)
                aretes = [tuple(v - 1 for v in u) for u in Us if u]
                ts = tau_etoile(aretes, N) if aretes else Fr(0)
                kap = Fr(1) / ts if ts else Fr(0)
                assert kap == Fr(C, N), (S.nom, n, q, kap, C)
                ed = erreur_minimax(*resoudre(parts, N, q, 'decision'), N)
                formule_d = (1 - kap) / (2 - kap)
                assert ed == formule_d, (S.nom, n, q, ed, formule_d)
                b1, ba = resoudre(parts, N, q, 'restitution')
                er = erreur_minimax(b1, ba, N)
                ern = erreur_minimax(*resoudre(parts, N, q, 'restitution', adaptatif=False), N)
                edn = erreur_minimax(*resoudre(parts, N, q, 'decision', adaptatif=False), N)
                assert edn == ed
                print(f'{S.nom:7s} {n}  {q}  {C:3d}  {str(kap):14s}  {str(ed):7s}  {str(formule_d):11s}  {str(er):8s}  {str(Fr(N - C, N + 1)):11s}  {str(ern):14s}  {b1}/{ba}')
