# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B jeux.py > sortie_jeux.txt
"""Valeurs exactes (Fraction) des jeux de la question 3, 4 et 5 : L9, L10, L11, L12.

Modèle exhaustif. Entrées : x = 0 (f ≡ 0) et x = δ_a. Une évaluation en z partitionne les
entrées selon la valeur f̂(z). Un algorithme déterministe adaptatif à q évaluations réalise
exactement les partitions de R_q (raffinement récursif, un point par classe et par étape).
Un algorithme aléatoire est une loi sur les algorithmes déterministes ; l'erreur au pire cas
optimale est la valeur d'un jeu matriciel, calculée par un simplexe exact.
On compare à (1 − κ_q)/(2 − κ_q) (κ_q : jeu de couverture par les réunions de q ensembles D(z))
et, pour la restitution, à (N − C_q)/(N + 1).
"""
import itertools
import os
import random
import sys
from fractions import Fraction as Fr
from functools import lru_cache

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import FINIS, MAT2, indices, us, H, Dset, points, fhat


# ---------- simplexe exact : max Σy, M y ≤ 1, y ≥ 0, M ≥ 0 ----------
def max_somme(M):
    m, k = len(M), len(M[0])
    for j in range(k):
        if all(M[i][j] == 0 for i in range(m)):
            return None  # non borné
    # tableau : lignes de contraintes [M | I | 1], objectif
    T = [[Fr(x) for x in M[i]] + [Fr(int(i == l)) for l in range(m)] + [Fr(1)] for i in range(m)]
    obj = [Fr(-1)] * k + [Fr(0)] * m + [Fr(0)]
    base = [k + i for i in range(m)]
    while True:
        e = next((j for j in range(k + m) if obj[j] < 0), None)  # Bland
        if e is None:
            break
        best, r = None, None
        for i in range(m):
            if T[i][e] > 0:
                ratio = T[i][-1] / T[i][e]
                if best is None or ratio < best or (ratio == best and base[i] < base[r]):
                    best, r = ratio, i
        piv = T[r][e]
        T[r] = [x / piv for x in T[r]]
        for i in range(m):
            if i != r and T[i][e] != 0:
                f = T[i][e]
                T[i] = [a - f * b for a, b in zip(T[i], T[r])]
        f = obj[e]
        obj = [a - f * b for a, b in zip(obj, T[r])]
        base[r] = e
    return obj[-1]


def valeur_min_max(vecteurs):
    """min sur les lois π des stratégies de max_x Σ π_s e_s(x)."""
    vecteurs = list(vecteurs)
    if any(all(x == 0 for x in v) for v in vecteurs):
        return Fr(0)
    nx = len(vecteurs[0])
    M = [[v[x] for v in vecteurs] for x in range(nx)]
    return 1 / max_somme(M)


def kappa(unions, N):
    """max sur les lois des réunions U de min_a P(a ∈ U)."""
    unions = [U for U in set(unions)]
    if all(len(U) == 0 for U in unions):
        return Fr(0)
    idx = sorted(set().union(*unions) | set(range(N)))
    M = [[1 if a in U else 0 for a in range(N)] for U in unions]
    s = max_somme(M)
    if s is None:
        return Fr(0)  # un témoin jamais couvert
    return 1 / s


# ---------- partitions réalisables ----------
def preparer(S, n, Z=None):
    idx = indices(n)
    N = len(idx)
    reponses, familles = set(), set()
    for z in (Z if Z is not None else points(S, n)):
        U = us(S, z, n)
        h = H(S, U)
        vals = [h] + [fhat(S, U, h, [a]) for a in idx]
        # étiquettes canoniques
        lab, et = {}, []
        for v in vals:
            if v not in lab:
                lab[v] = len(lab)
            et.append(lab[v])
        reponses.add(tuple(et))
        D = Dset(S, U, h)
        familles.add(frozenset(idx.index(a) for a in D))
    return N, sorted(reponses), familles


def partitions_realisables(N, reponses, q):
    X = frozenset(range(N + 1))

    @lru_cache(maxsize=None)
    def R(Y, q):
        if q == 0 or len(Y) <= 1:
            return frozenset([frozenset([Y])])
        out = set(R(Y, q - 1))
        for et in reponses:
            classes = {}
            for x in Y:
                classes.setdefault(et[x], set()).add(x)
            blocs = [frozenset(c) for c in classes.values()]
            if len(blocs) == 1:
                continue
            for choix in itertools.product(*[R(b, q - 1) for b in blocs]):
                out.add(frozenset().union(*choix))
        return frozenset(out)

    return R(X, q)


def vecteurs_decision(parts, N):
    vs = set()
    for P in parts:
        opts = []
        for c in P:
            if 0 in c:
                dire_nul = tuple(int(x in c and x != 0) for x in range(N + 1))
                dire_non = tuple(int(x == 0) for x in range(N + 1))
                opts.append([dire_nul, dire_non])
            else:
                opts.append([tuple([0] * (N + 1))])
        for ch in itertools.product(*opts):
            vs.add(tuple(sum(v[x] for v in ch) for x in range(N + 1)))
    return vs


def vecteurs_restitution(parts, N):
    vs = set()
    for P in parts:
        opts = []
        for c in P:
            opts.append([tuple(int(x in c and x != o) for x in range(N + 1)) for o in c])
        for ch in itertools.product(*opts):
            vs.add(tuple(sum(v[x] for v in ch) for x in range(N + 1)))
    return vs


def pareto(vs):
    vs = list(vs)
    return [v for v in vs if not any(w != v and all(a <= b for a, b in zip(w, v)) for w in vs)]


def unions_q(familles, q):
    fam = list(familles)
    out = set()
    for k in range(1, q + 1):
        for ch in itertools.combinations_with_replacement(fam, k):
            out.add(frozenset().union(*ch))
    return out


def etude(S, n, qs=(1, 2, 3), Z=None, titre=None, restit=True):
    N, rep, fam = preparer(S, n, Z)
    lignes = []
    for q in qs:
        parts = partitions_realisables(N, rep, q)
        dec = valeur_min_max(pareto(vecteurs_decision(parts, N)))
        un = unions_q(fam, q)
        k = kappa(un, N)
        C = max(len(U) for U in un)
        formule = (1 - k) / (2 - k)
        ligne = dict(q=q, kappa=k, C=C, dec=dec, formule=formule)
        if restit:
            ligne["res"] = valeur_min_max(pareto(vecteurs_restitution(parts, N)))
            ligne["borne_res"] = Fr(N - C, N + 1)
        lignes.append(ligne)
    return N, lignes


def fmt(x):
    return str(x)


if __name__ == "__main__":
    print("== 𝒵 = S^{2n} (exhaustif), valeurs exactes ==")
    print("S, n, q : κ_q, C_q/N, erreur de décision (jeu exact), (1−κ)/(2−κ), "
          "erreur de restitution (jeu exact), (N−C)/(N+1)")
    for S in FINIS + [MAT2]:
        for n in (1, 2):
            N, L = etude(S, n)
            for l in L:
                print(f"{S.nom:8s} n={n} q={l['q']} : κ={fmt(l['kappa'])} C/N={fmt(Fr(l['C'], N))} "
                      f"déc={fmt(l['dec'])} formule={fmt(l['formule'])} "
                      f"{'OK' if l['dec'] == l['formule'] else 'ÉCART'} | "
                      f"rest={fmt(l['res'])} borne={fmt(l['borne_res'])} "
                      f"{'=' if l['res'] == l['borne_res'] else '>'}")

    print("\n== L10 sans symétrie : n = 1, 𝒵 = un seul point ==")
    from semianneaux import B, PI3
    z = (0, 1)  # dans B : Z_{1,0}=0, Z_{1,1}=1 ; D(z) = {1}
    N, L = etude(B, 1, qs=(1,), Z=[z])
    l = L[0]
    print(f"B, Z={{(0,1)}} : κ={l['kappa']} C={l['C']} C/N={Fr(l['C'], N)} déc={l['dec']} "
          f"(1−C/N)/(2−C/N)={(1 - Fr(l['C'], N)) / (2 - Fr(l['C'], N))} formule κ={l['formule']}")

    print("\n== L9 sur des 𝒵 non symétriques tirés au hasard (graine 97) ==")
    random.seed(97)
    ecarts = 0
    total = 0
    for S in FINIS + [MAT2]:
        for n in (1, 2):
            P = list(points(S, n))
            for _ in range(15):
                Z = random.sample(P, random.randint(1, min(4, len(P))))
                N, L = etude(S, n, qs=(1, 2), Z=Z, restit=False)
                for l in L:
                    total += 1
                    if l["dec"] != l["formule"]:
                        ecarts += 1
                        print("ÉCART", S.nom, n, Z, l)
    print(f"cas testés={total} écarts à (1−κ)/(2−κ)={ecarts}")

    print("\n== L11 sans symétrie ni injectivité : 𝒵 réduits dans Pi3, n = 1 ==")
    for Z in ([(frozenset([0]), frozenset([1]))], [(frozenset([0]), frozenset([1])), (frozenset([1]), frozenset([0]))]):
        N, L = etude(PI3, 1, qs=(1, 2), Z=Z)
        for l in L:
            print(f"Z={[tuple(sorted(x) for x in z) for z in Z]} q={l['q']} κ={l['kappa']} C={l['C']} "
                  f"rest={l['res']} borne (N−C)/(N+1)={l['borne_res']}")
