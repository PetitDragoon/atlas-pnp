# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B q1_indices_distingues.py > q1_sortie.txt
"""Question 1 : max |D(z)| exhaustif (n = 1, 2) sur les six semi-anneaux finis,
largeur β(S) (famille irrédondante maximale), invariant β₂(S) (carrés
irrédondants), plancher de log2|S| ; contrôle du lemme d'irrédondance en tout point ;
ℤ_max sur une boîte de valeurs ; treillis 𝔹² ⊕ chaîne (5 éléments) pour le cas (c)."""
import os, sys, itertools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *


def largeur(S):
    """Plus grande famille (ensemble) x_1..x_m avec x_k ≰ ⊕_{j≠k} x_j."""
    E = [x for x in S.elems if x != S.zero]
    best = 0
    for m in range(1, len(E) + 1):
        ok = False
        for fam in itertools.combinations(E, m):
            if all(not S.le(fam[k], S.somme(fam[:k] + fam[k + 1:])) for k in range(m)):
                ok = True
                break
        if ok:
            best = m
        else:
            break
    return best


def beta2(S):
    """Plus grande famille x_1..x_m (distincts) avec x_k² ≰ ⊕_{j≠l} x_j x_l."""
    E = list(S.elems)
    best = 0
    for m in range(1, len(E) + 1):
        ok = False
        for fam in itertools.combinations(E, m):
            h = S.somme(S.mul(fam[j], fam[l]) for j in range(m) for l in range(m) if j != l)
            if all(not S.le(S.mul(x, x), h) for x in fam):
                ok = True
                break
        if ok:
            best = m
        else:
            break
    return best


def max_D(S, n):
    best, temoin, nb = 0, None, 0
    for z in points(S, n):
        D, u, h = D_set(S, z, n)
        nb += 1
        # lemme : a ∈ D(z) ⇒ u_a ≰ ⊕_{b≠a} u_b
        for a in D:
            reste = S.somme(u[b] for b in u if b != a)
            assert not S.le(u[a], reste), (S.nom, z, a)
        if len(D) > best:
            best, temoin = len(D), (z, sorted(D))
    return best, temoin, nb


# treillis distributif 𝔹² ⊕ {T} (T au sommet) : 5 éléments
T = 'T'
def _j(x, y):
    if x == T or y == T: return T
    return (x[0] | y[0], x[1] | y[1])
def _m(x, y):
    if x == T: return y
    if y == T: return x
    return (x[0] & y[0], x[1] & y[1])
B2T = SA('B2+T', [(0, 0), (0, 1), (1, 0), (1, 1), T], _j, _m, (0, 0), T)

if __name__ == '__main__':
    print('Question 1 — max |D(z)| exhaustif')
    for S in FINIS + [B2T]:
        S.verifier_axiomes()
        lb, b2 = largeur(S), beta2(S)
        lg = math.floor(math.log2(len(S.elems)))
        row = []
        for n in (1, 2):
            m, tem, nb = max_D(S, n)
            row.append((n, m, nb, tem))
        print(f'{S.nom:7s} |S|={len(S.elems)} largeur={lb} beta2={b2} floor(log2|S|)={lg}')
        for n, m, nb, tem in row:
            print(f'    n={n}: max|D|={m} sur {nb} points ; témoin {tem}')
    # ℤ_max : boîte de valeurs
    print('Zmax — boîte {-inf,-2,...,2}, n = 1, 2 : D(z) non vide ⟺ ∀i Z_{i,0} ≠ Z_{i,1} ; D = {argmax}')
    vals = [NEG, -2, -1, 0, 1, 2]
    for n in (1, 2):
        cnt = 0
        for flat in itertools.product(vals, repeat=2 * n):
            z = tuple((flat[2 * i], flat[2 * i + 1]) for i in range(n))
            D, u, h = D_set(ZMAX, z, n)
            pred = all(z[i][0] != z[i][1] for i in range(n))
            assert (len(D) > 0) == pred, z
            if pred:
                astar = tuple(0 if z[i][0] > z[i][1] else 1 for i in range(n))
                assert D == frozenset({astar}), (z, D)
            assert len(D) <= 1
            cnt += 1
        print(f'    n={n}: {cnt} points, caractérisation vérifiée')
