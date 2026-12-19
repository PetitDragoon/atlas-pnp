# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B q2_une_evaluation.py > q2_sortie.txt
"""Question 2, exhaustif n = 1, 2 sur les six semi-anneaux finis :
(i) f̂(z) ne dépend que de f restreinte à D(z), et dépend de chaque a ∈ D(z) ;
(ii) H par la récurrence linéaire (A_k, B_k) = H brut ;
(iii) D(z) par l'arbre des préfixes (test U_p² ⊕ H ≠ H) = D(z) brut ; nombre de tests ;
(iv) profondeur minimale exacte d'un arbre de requêtes à f calculant f̂(z) = |D(z)| ;
(v) injectivité de T ⊆ D(z) ↦ f̂(z) : points où elle échoue."""
import os, sys, itertools
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *


def H_recurrence(S, z, n):
    A, Bk = S.one, S.zero  # diagonale, hors diagonale (préfixes vides : A = 1, B = 0)
    for i in range(n):
        z0, z1 = z[i]
        s = S.add(z0, z1)
        Bk2 = S.add(S.mul(Bk, S.mul(s, s)), S.mul(A, S.mul(z0, z1)))
        A = S.mul(A, S.add(S.mul(z0, z0), S.mul(z1, z1)))
        Bk = Bk2
    return Bk


def D_prefixes(S, z, n, h):
    """Arbre des préfixes ; renvoie (D, nombre de tests d'égalité)."""
    suff = [S.one] * (n + 1)
    for i in range(n - 1, -1, -1):
        suff[i] = S.mul(S.add(z[i][0], z[i][1]), suff[i + 1])
    tests = 0
    vivants = [((), S.one)]  # (préfixe, produit des rails du préfixe)
    U = suff[0]
    tests += 1
    if S.add(h, S.mul(U, U)) == h:
        return frozenset(), tests
    for k in range(n):
        nv = []
        for p, pr in vivants:
            for c in (0, 1):
                pr2 = S.mul(pr, z[k][c])
                U = S.mul(pr2, suff[k + 1])
                tests += 1
                if S.add(h, S.mul(U, U)) != h:
                    nv.append((p + (c,), pr2))
        vivants = nv
    return frozenset(p for p, _ in vivants), tests


def profondeur_min(S, u, h, n):
    """Profondeur minimale d'un arbre de décision déterministe, requêtes f(a),
    qui calcule f ↦ f̂(z) sur toutes les f : {0,1}^n → {0,1}."""
    idx = indices(n)
    N = len(idx)

    @lru_cache(maxsize=None)
    def prof(partiel):  # partiel : tuple de N valeurs dans {0,1,None}
        libres = [i for i in range(N) if partiel[i] is None]
        vals = set()
        for bits in itertools.product((0, 1), repeat=len(libres)):
            g = list(partiel)
            for i, b in zip(libres, bits):
                g[i] = b
            vals.add(fhat(S, u, h, [idx[i] for i in range(N) if g[i]]))
            if len(vals) > 1:
                break
        if len(vals) <= 1:
            return 0
        best = None
        for i in libres:
            d = 0
            for b in (0, 1):
                g = list(partiel); g[i] = b
                d = max(d, prof(tuple(g)))
            if best is None or 1 + d < best:
                best = 1 + d
        return best
    return prof(tuple([None] * N))


if __name__ == '__main__':
    for S in FINIS:
        for n in (1, 2):
            idx = indices(n)
            npts = noninj = 0
            maxtests = {}
            temoin = None
            for z in points(S, n):
                D, u, h = D_set(S, z, n)
                npts += 1
                assert H_recurrence(S, z, n) == h
                # (i) dépendance
                for fs in itertools.product((0, 1), repeat=len(idx)):
                    f = [a for a, b in zip(idx, fs) if b]
                    fD = [a for a in f if a in D]
                    assert fhat(S, u, h, f) == fhat(S, u, h, fD)
                for a in D:
                    assert fhat(S, u, h, [a]) != h
                # (iii) préfixes
                Dp, t = D_prefixes(S, z, n, h)
                assert Dp == D, (S.nom, z)
                k = len(D)
                maxtests[k] = max(maxtests.get(k, 0), t)
                assert t <= 1 + 2 * n * max(k, 1)
                # (iv) profondeur exacte
                if n == 2 or True:
                    assert profondeur_min(S, u, h, n) == len(D), (S.nom, z)
                # (v) injectivité
                Dl = sorted(D)
                vus = {}
                inj = True
                for r in range(len(Dl) + 1):
                    for T in itertools.combinations(Dl, r):
                        v = fhat(S, u, h, T)
                        if v in vus:
                            inj = False
                            if temoin is None:
                                temoin = (z, vus[v], T, v)
                        vus[v] = T
                if not inj:
                    noninj += 1
            print(f'{S.nom:7s} n={n}: {npts} points ; dépendance = D(z) vérifiée ; H récurrent = H brut ;'
                  f' préfixes = D brut ; profondeur exacte = |D| ; tests max par |D| : {dict(sorted(maxtests.items()))} ;'
                  f' points non injectifs : {noninj}')
            if temoin:
                print(f'        témoin de non-injectivité : z={temoin[0]}, f=1 sur {temoin[1]} et sur {temoin[2]} donnent {temoin[3]}')
