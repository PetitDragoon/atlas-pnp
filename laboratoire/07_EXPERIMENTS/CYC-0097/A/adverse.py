# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B adverse.py > adverse_sortie.txt
"""Tests adverses.
(A) Tous les semi-anneaux commutatifs idempotents à 3, 4 et 5 éléments (à isomorphisme près) :
    max |D(z)| (n = 1, 2) contre la largeur β et l'invariant β₂ ; erreur de décision exacte
    (q = 1, 2) contre (N - C_q)/(2N - C_q) ; restitution : nombre M_q d'indices restitués
    contre C_q.
(B) 𝒵 non symétriques tirés au hasard : la loi π de la minoration (poids (1-κ)/(2-κ) sur f ≡ 0,
    loi duale optimale sur les δ_a) contre TOUS les arbres adaptatifs déterministes
    (programmation dynamique bayésienne) ; on doit trouver exactement (1-κ)/(2-κ).
(C) Contre-exemples : C_q seul ne suffit pas sans symétrie."""
import os, sys, itertools, random
from fractions import Fraction as Fr
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *
from q1_indices_distingues import largeur, beta2
from q3_q4_erreurs_exactes import resoudre, erreur_minimax, unions, scinder


# ---------- (A) énumération
def demi_treillis(k):
    nz = list(range(1, k))
    paires = list(itertools.combinations(nz, 2))
    reps, vus = [], set()
    for vals in itertools.product(nz, repeat=len(paires)):
        T = [[0] * k for _ in range(k)]
        for x in range(k):
            T[0][x] = T[x][0] = x
            T[x][x] = x
        for (x, y), v in zip(paires, vals):
            T[x][y] = T[y][x] = v
        if any(T[T[x][y]][w] != T[x][T[y][w]] for x in nz for y in nz for w in nz):
            continue
        # forme canonique sous les permutations de nz
        best = None
        for perm in itertools.permutations(nz):
            p = [0] + list(perm)          # p : ancien -> nouveau
            inv = [0] * k
            for a, b in enumerate(p): inv[b] = a
            t = tuple(p[T[inv[x]][inv[y]]] for x in range(k) for y in range(k))
            if best is None or t < best: best = t
        if best not in vus:
            vus.add(best)
            reps.append(T)
    return reps


def semi_anneaux(k):
    res, vus = [], set()
    for T in demi_treillis(k):
        nz = list(range(1, k))
        for un in nz:
            R = [x for x in nz if x != un]
            paires = list(itertools.combinations_with_replacement(R, 2))
            for vals in itertools.product(range(k), repeat=len(paires)):
                M = [[0] * k for _ in range(k)]
                for x in range(k):
                    M[un][x] = M[x][un] = x
                for (x, y), v in zip(paires, vals):
                    M[x][y] = M[y][x] = v
                M[0] = [0] * k
                for x in range(k): M[x][0] = 0
                ok = True
                for x in R:
                    Mx = M[x]
                    for y in range(k):
                        Ty = T[y]
                        for w in range(y + 1, k):
                            if Mx[Ty[w]] != T[Mx[y]][Mx[w]]:
                                ok = False; break
                        if not ok: break
                    if not ok: break
                if not ok: continue
                if any(M[M[x][y]][w] != M[x][M[y][w]] for x in R for y in R for w in R):
                    continue
                best = None
                for perm in itertools.permutations(nz):
                    p = [0] + list(perm)
                    inv = [0] * k
                    for a, b in enumerate(p): inv[b] = a
                    t = (p[un],) + tuple(p[T[inv[x]][inv[y]]] for x in range(k) for y in range(k)) \
                        + tuple(p[M[inv[x]][inv[y]]] for x in range(k) for y in range(k))
                    if best is None or t < best: best = t
                if best in vus: continue
                vus.add(best)
                TT = [row[:] for row in T]; MM = [row[:] for row in M]
                S = SA(f'k{k}#{len(res)}', list(range(k)), lambda x, y, TT=TT: TT[x][y],
                       lambda x, y, MM=MM: MM[x][y], 0, un)
                res.append(S)
    return res


def etude(S):
    out = {}
    for n in (1, 2):
        N = 2 ** n
        idx = indices(n)
        parts, Ds, mx = set(), set(), 0
        for z in points(S, n):
            D, u, h = D_set(S, z, n)
            mx = max(mx, len(D))
            Ds.add(frozenset(idx.index(a) + 1 for a in D))
            lab = [h] + [S.add(h, S.mul(u[a], u[a])) for a in idx]
            canon, sig = {}, []
            for v in lab:
                canon.setdefault(v, len(canon)); sig.append(canon[v])
            parts.add(tuple(sig))
        res = {'maxD': mx}
        for q in (1, 2):
            C = max(len(U) for U in unions(Ds, q, N))
            ed = erreur_minimax(*resoudre(parts, N, q, 'decision'), N)
            assert ed == Fr(N - C, 2 * N - C), (S.nom, n, q)
            b1, ba = resoudre(parts, N, q, 'restitution')
            res[q] = (C, b1, ba, erreur_minimax(b1, ba, N))
        out[n] = res
    return out


# ---------- (B) 𝒵 non symétriques
def lp_dual(aretes, N):
    """max Σ y, Σ_{v∈e} y_v ≤ 1, y ≥ 0 ; renvoie (valeur, y)."""
    cons = [([1 if v in e else 0 for v in range(N)], Fr(1)) for e in aretes]
    cons += [([-1 if v == j else 0 for v in range(N)], Fr(0)) for j in range(N)]
    best, by = Fr(-1), None
    for choix in itertools.combinations(range(len(cons)), N):
        M = [[Fr(x) for x in cons[i][0]] + [cons[i][1]] for i in choix]
        ok = True
        for c in range(N):
            piv = next((r for r in range(c, N) if M[r][c] != 0), None)
            if piv is None: ok = False; break
            M[c], M[piv] = M[piv], M[c]
            for r in range(N):
                if r != c and M[r][c] != 0:
                    t = M[r][c] / M[c][c]
                    M[r] = [M[r][kk] - t * M[c][kk] for kk in range(N + 1)]
        if not ok: continue
        y = [M[i][N] / M[i][i] for i in range(N)]
        if all(sum(a * b for a, b in zip(cl, y)) <= rhs for cl, rhs in cons) and sum(y) > best:
            best, by = sum(y), y
    return best, by


def bayes_decision(parts, poids, q):
    """Meilleur succès pondéré d'un arbre adaptatif à ≤ q évaluations (décision)."""
    @lru_cache(maxsize=None)
    def V(A, r):
        b = max(poids[0] if 0 in A else 0, sum(poids[x] for x in A if x != 0))
        if r == 0: return b
        for sig in parts:
            m = scinder(A, sig)
            if len(m) > 1:
                b = max(b, sum(V(P, r - 1) for P in m))
        return b
    return V(frozenset(range(len(poids))), q)


if __name__ == '__main__':
    print('(A) énumération des semi-anneaux commutatifs idempotents')
    for k in (3, 4, 5):
        SS = semi_anneaux(k)
        ecarts_b2, ecarts_rest, inj_gap = [], 0, 0
        pire = None
        for S in SS:
            S.verifier_axiomes()
            b, b2 = largeur(S), beta2(S)
            r = etude(S)
            assert r[1]['maxD'] <= b2 <= b and r[2]['maxD'] <= b2
            if r[2]['maxD'] < min(4, b2):
                ecarts_b2.append(S.nom)
            for q in (1, 2):
                C, b1, ba, er = r[2][q]
                assert b1 <= ba <= b1 + 1
                if b1 < C:
                    ecarts_rest += 1
        print(f'  |S|={k}: {len(SS)} semi-anneaux ; |D| ≤ β₂ ≤ β partout ; décision = (N-C)/(2N-C) partout ;'
              f' max|D| (n=2) < min(4, β₂) : {len(ecarts_b2)} cas {ecarts_b2[:5]} ;'
              f' (S, q) avec M_q < C_q (n=2) : {ecarts_rest}')
        stats = {}
        for S in SS:
            key = (largeur(S), beta2(S), etude(S)[2]['maxD'])
            stats[key] = stats.get(key, 0) + 1
        print(f'        répartition (β, β₂, max|D| à n=2) : {dict(sorted(stats.items()))}')

    print('(B) 𝒵 non symétriques : minoration contre tous les arbres adaptatifs')
    rng = random.Random(1997)
    n, N = 2, 4
    for S in (B2, PI3, PZ3, C3):
        tous = list(points(S, n))
        for essai in range(25):
            Zs = rng.sample(tous, rng.randint(1, 6))
            parts, Ds = set(), set()
            idx = indices(n)
            for z in Zs:
                D, u, h = D_set(S, z, n)
                Ds.add(frozenset(idx.index(a) for a in D))
                lab = [h] + [S.add(h, S.mul(u[a], u[a])) for a in idx]
                canon, sig = {}, []
                for v in lab:
                    canon.setdefault(v, len(canon)); sig.append(canon[v])
                parts.add(tuple(sig))
            for q in (1, 2, 3):
                aretes = [tuple(U) for U in unions(Ds, q, N) if U]
                couverts = set().union(*[set(e) for e in aretes]) if aretes else set()
                if len(couverts) < N:   # un indice jamais couvert : κ = 0, π concentrée sur lui
                    kap = Fr(0)
                    v0 = min(set(range(N)) - couverts)
                    pi = [Fr(1) if v == v0 else Fr(0) for v in range(N)]
                elif aretes:
                    tau, y = lp_dual(aretes, N)
                    kap = 1 / tau
                    pi = [v / tau for v in y]
                else:
                    kap, pi = Fr(0), [Fr(1, N)] * N
                w = (1 - kap) / (2 - kap)
                poids = [w] + [(1 - w) * p for p in pi]
                err = 1 - bayes_decision(parts, tuple(poids), q)
                assert err == (1 - kap) / (2 - kap), (S.nom, essai, q, err, kap)
    print('  4 semi-anneaux × 25 ensembles 𝒵 × q = 1, 2, 3 : erreur bayésienne = (1-κ)/(2-κ) partout')

    print('(C) contre-exemples, n = 2, N = 4')
    def kappa_de(familles, q):
        aretes = [tuple(U) for U in unions(familles, q, 4) if U]
        if len(set().union(*[set(e) for e in aretes])) < 4:
            return Fr(0)
        return 1 / lp_dual(aretes, 4)[0]
    fam1 = {frozenset({0}), frozenset({1}), frozenset({2})}          # 3 points cohérents dans 𝔹
    fam2 = {frozenset({0}), frozenset({1}), frozenset({2}), frozenset({3})}  # 4 points cohérents
    for nom, fam in (('3 points cohérents', fam1), ('4 points cohérents', fam2)):
        kap = kappa_de(fam, 1)
        print(f'  {nom}: C_1 = 1, κ_1 = {kap}, erreur = {(1 - kap) / (2 - kap)}')
    # 𝔹² : D = {00, 01} et deux singletons
    z1 = (((1, 1), (0, 0)), ((1, 0), (0, 1)))
    D1 = D_set(B2, z1, 2)[0]
    print(f'  𝔹², z1 = {z1} : D(z1) = {sorted(D1)}')
    idx = indices(2)
    famA = {frozenset(idx.index(a) for a in D1), frozenset({2}), frozenset({3})}
    famB = {frozenset({0, 1}), frozenset({2, 3})}
    for nom, fam in (('{00,01},{10},{11}', famA), ('{00,01},{10,11}', famB)):
        kap = kappa_de(fam, 1)
        print(f'  familles {nom}: C_1 = 2, κ_1 = {kap}, erreur = {(1 - kap) / (2 - kap)}')

    print('(D) 𝔹³ (β₂ = 3), n = 2 : la borne min(N, β₂) est-elle atteinte ?')
    B3 = SA('B3', list(itertools.product((0, 1), repeat=3)),
            lambda x, y: tuple(a | b for a, b in zip(x, y)),
            lambda x, y: tuple(a & b for a, b in zip(x, y)), (0, 0, 0), (1, 1, 1))
    B3.verifier_axiomes()
    r = etude(B3)
    print(f'  β = {largeur(B3)}, β₂ = {beta2(B3)}, max|D| n=1 : {r[1]["maxD"]}, n=2 : {r[2]["maxD"]} ;'
          f' n=2, q=1 : (C, M, M\', erreur restitution) = {r[2][1]}')
