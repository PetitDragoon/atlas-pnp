# Relancer : cd laboratoire/07_EXPERIMENTS/CYC-0097/A && python3 -I -B q6_3sat.py > q6_sortie.txt
"""Question 6 : circuits P_F, Q_F, G_F ; G_F ≡ H ⟺ F insatisfaisable ; extraction par
scission à partir d'un seul point z où G_F(z) ≠ H(z).
Formules : cas dégénérés imposés (vide, clause vide, tautologie, variable répétée,
clauses répétées) + formules aléatoires (graine fixe)."""
import os, sys, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import *
from q2_une_evaluation import H_recurrence

# Une formule : liste de clauses ; une clause : liste de littéraux (var, signe), signe 1 = positif.


def occurrences(F):
    occ = []  # (clause, var, signe)
    for j, C in enumerate(F):
        for (x, s) in C:
            occ.append((j, x, s))
    return occ


def P_circ(S, F, z):
    occ = occurrences(F)
    vars_ = sorted({x for _, x, _ in occ})
    res = S.one
    for x in vars_:
        O = [i for i, o in enumerate(occ) if o[1] == x]
        t0 = S.prod(z[i][0] for i in O)
        t1 = S.prod(z[i][1] for i in O)
        res = S.mul(res, S.add(t0, t1))
    return res


def Q_circ(S, F, z):
    occ = occurrences(F)
    res = S.one
    for j, C in enumerate(F):
        O = [i for i, o in enumerate(occ) if o[0] == j]
        loc = S.zero
        for beta in itertools.product((0, 1), repeat=len(O)):
            if any(beta[k] == occ[i][2] for k, i in enumerate(O)):
                loc = S.add(loc, S.prod(z[i][beta[k]] for k, i in enumerate(O)))
        res = S.mul(res, loc)
    return res


def ensembles(F):
    occ = occurrences(F)
    r = len(occ)
    A = [a for a in itertools.product((0, 1), repeat=r)
         if all(a[i] == a[k] for i in range(r) for k in range(r) if occ[i][1] == occ[k][1])]
    Bs = [b for b in itertools.product((0, 1), repeat=r)
          if all(any(b[i] == occ[i][2] for i in range(r) if occ[i][0] == j) for j in range(len(F)))]
    return A, Bs


def satisfaisable(F):
    vars_ = sorted({x for C in F for x, _ in C})
    for val in itertools.product((0, 1), repeat=len(vars_)):
        d = dict(zip(vars_, val))
        if all(any(d[x] == s for x, s in C) for C in F):
            return True
    return False


def G_circ(S, F, z):
    r = len(z)
    return S.add(H_recurrence(S, z, r), S.mul(P_circ(S, F, z), Q_circ(S, F, z)))


def extraire(S, F, z):
    """Scission : renvoie (a, tests, évaluations de circuits)."""
    r = len(z)
    h = H_recurrence(S, z, r)
    Qz = Q_circ(S, F, z)
    tests = evals = 0
    p = ()
    for k in range(r):
        c = 0
        zz = list(z)
        for i, b in enumerate(p + (c,)):
            zz[i] = (z[i][0], S.zero) if b == 0 else (S.zero, z[i][1])
        v = S.add(h, S.mul(P_circ(S, F, tuple(zz)), Qz))
        tests += 1; evals += 1
        p = p + ((0,) if v != h else (1,))
    return p, tests, evals


def tirer_formule(rng, v, m):
    F = []
    for _ in range(m):
        k = rng.randint(0, 3)
        F.append([(rng.randrange(v), rng.randint(0, 1)) for _ in range(k)])
    return F


if __name__ == '__main__':
    rng = random.Random(97)
    degeneres = {
        'formule vide': [],
        'clause vide seule': [[]],
        'clause vide + clause': [[(0, 1)], []],
        'tautologie x ∨ ¬x': [[(0, 1), (0, 0)]],
        'variable répétée x ∨ x ∨ y': [[(0, 1), (0, 1), (1, 1)]],
        'clauses répétées (x)(x)(¬x)': [[(0, 1)], [(0, 1)], [(0, 0)]],
        'x ∧ ¬x': [[(0, 1)], [(0, 0)]],
        'clauses répétées satisfaisables': [[(0, 1), (1, 0)], [(0, 1), (1, 0)]],
    }
    formules = list(degeneres.items())
    for t in range(60):
        F = tirer_formule(rng, rng.randint(1, 3), rng.randint(1, 3))
        if len(occurrences(F)) <= 5:
            formules.append((f'aléatoire {t}', F))
    nb_ok = 0
    for nom, F in formules:
        occ = occurrences(F)
        r = len(occ)
        A, Bs = ensembles(F)
        AB = set(A) & set(Bs)
        sat = satisfaisable(F)
        assert (len(AB) > 0) == sat, nom
        # P, Q, G exacts (sommes brutes) sur des points aléatoires de plusieurs S
        for S in [B, C3, PI3, PZ3, LAM]:
            for _ in range(20):
                z = tuple((rng.choice(S.elems), rng.choice(S.elems)) for _ in range(r))
                u = u_vals(S, z, r)
                assert P_circ(S, F, z) == S.somme(u[a] for a in A)
                assert Q_circ(S, F, z) == S.somme(u[b] for b in Bs)
                assert G_circ(S, F, z) == fhat(S, u, H_val(S, u), AB)
        # G ≡ H ⟺ insatisfaisable : tous les points de 𝔹 et de C3 (si r ≤ 4)
        for S in [B, C3] if r <= 4 else [B]:
            egal = all(G_circ(S, F, z) == H_recurrence(S, z, r) for z in points(S, r))
            assert egal == (not sat), (nom, S.nom)
        # extraction depuis des points distinguants
        for S in [B, PI3, PZ3, C3, LAM]:
            essais = 0
            source = points(S, r) if len(S.elems) ** (2 * r) <= 4096 else (
                tuple((rng.choice(S.elems), rng.choice(S.elems)) for _ in range(r)) for _ in range(3000))
            for z in source:
                if G_circ(S, F, z) != H_recurrence(S, z, r):
                    a, tests, ev = extraire(S, F, z)
                    assert a in AB, (nom, S.nom, z, a)
                    assert tests == r
                    essais += 1
                    if essais >= 30:
                        break
        nb_ok += 1
        if nom in degeneres:
            print(f'{nom:34s} r={r} sat={sat} |A∩B|={len(AB)} : P,Q,G = sommes ; G≡H ⟺ insat ; extraction juste')
    # ℤ_max : points aléatoires
    for nom, F in formules:
        r = len(occurrences(F))
        A, Bs = ensembles(F); AB = set(A) & set(Bs)
        for _ in range(30):
            z = tuple((rng.choice([NEG, -3, -1, 0, 2, 5]), rng.choice([NEG, -3, -1, 0, 2, 5])) for _ in range(r))
            if G_circ(ZMAX, F, z) != H_recurrence(ZMAX, z, r):
                a, t, ev = extraire(ZMAX, F, z)
                assert a in AB
    print(f'{nb_ok} formules contrôlées (dont {len(degeneres)} dégénérées), sur 𝔹, C3, Λ, Π3, 𝒫(ℤ3), ℤ_max')
