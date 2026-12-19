# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B q7_ingredients.py > q7_sortie.txt
"""Question 7 : variantes du prolongement, exhaustif n = 1, 2, 𝒵 = S^{2n}.
 - sans masque     : f ↦ ⊕_{f(a)=1} u_a
 - sans carrés     : f ↦ H ⊕ ⊕_{f(a)=1} u_a
 - masqué (énoncé) : f ↦ H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a, aussi dans des semi-anneaux NON idempotents
   (𝔽2, 𝔽3, ℕ tronqué à 2).
On donne max |D(z)| et l'erreur optimale exacte de la décision pour q = 1, 2
(même programmation dynamique que q3_q4 ; la symétrie des rails vaut pour chaque variante)."""
import os, sys, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *
from q3_q4_erreurs_exactes import resoudre, erreur_minimax

F2 = SA('F2', [0, 1], lambda x, y: (x + y) % 2, lambda x, y: x * y, 0, 1)
F3s = SA('F3', [0, 1, 2], lambda x, y: (x + y) % 3, lambda x, y: x * y % 3, 0, 1)
N2 = SA('N<=2', [0, 1, 2], lambda x, y: min(x + y, 2), lambda x, y: min(x * y, 2), 0, 1)


def variante(nom, S, u, h, f):
    if nom == 'sans masque':
        return S.somme(u[a] for a in f)
    if nom == 'sans carrés':
        return S.somme([h] + [u[a] for a in f])
    return S.somme([h] + [S.mul(u[a], u[a]) for a in f])


def analyse(nom, S, n):
    idx = indices(n)
    parts, best = set(), 0
    for z in points(S, n):
        u = u_vals(S, z, n)
        h = H_val(S, u)
        lab = [variante(nom, S, u, h, [])] + [variante(nom, S, u, h, [a]) for a in idx]
        D = sum(1 for v in lab[1:] if v != lab[0])
        best = max(best, D)
        canon, sig = {}, []
        for v in lab:
            canon.setdefault(v, len(canon)); sig.append(canon[v])
        parts.add(tuple(sig))
    N = 2 ** n
    errs = [erreur_minimax(*resoudre(parts, N, q, 'decision'), N) for q in (1, 2)]
    return best, errs


if __name__ == '__main__':
    for nom in ('masqué', 'sans masque', 'sans carrés'):
        for S in FINIS:
            for n in (1, 2):
                m, e = analyse(nom, S, n)
                print(f'{nom:12s} {S.nom:7s} n={n}: max|D|={m}  err(q=1)={e[0]}  err(q=2)={e[1]}')
    for S in (F2, F3s, N2):
        for n in (1, 2):
            m, e = analyse('masqué', S, n)
            print(f'non idempotent {S.nom:5s} n={n}: max|D|={m}  err(q=1)={e[0]}  err(q=2)={e[1]}')
    # ℤ_max sans carrés : tous les rails à -1 sur la coordonnée 1, 0 ailleurs
    for n in (1, 2, 3):
        z = tuple(((-1, -1) if i == 0 else (0, 0)) for i in range(n))
        u = u_vals(ZMAX, z, n); h = H_val(ZMAX, u)
        D = [a for a in u if ZMAX.add(h, u[a]) != h]
        print(f'Zmax sans carrés n={n}: z={z}, H={h}, |D|={len(D)} = N={2**n}')
    # Λ sans carrés : rails (ε, ε) sur la coordonnée 1, (1, 1) ailleurs
    eps, one = (0, 1), (1, 0)
    for n in (1, 2, 3):
        z = tuple(((eps, eps) if i == 0 else (one, one)) for i in range(n))
        u = u_vals(LAM, z, n); h = H_val(LAM, u)
        D = [a for a in u if LAM.add(h, u[a]) != h]
        print(f'Lambda sans carrés n={n}: H={h}, |D|={len(D)} = N={2**n}')
