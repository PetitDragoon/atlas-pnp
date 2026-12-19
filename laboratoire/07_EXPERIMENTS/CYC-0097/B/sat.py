# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B sat.py > sortie_sat.txt
"""Question 6 : L13 (identité, circuits) et L14 (extraction d'une affectation).

Les circuits de P_F, Q_F, H sont factorisés (par variable, par clause, par coordonnée) et
comparés aux définitions brutes (sommes sur A_F, B_F, couples). L'extraction fixe les
variables une à une par le test (P_F restreint ⊗ Q_F) ⊕ H ≠ H, avec v tests d'égalité.
Graine fixée."""
import itertools
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import SR, B, LAM, PI3, PZ3, MAT2, NINF, _mink, indices, us, H, Dset

random.seed(2026)

# ---------- semi-anneaux supplémentaires ----------
Z7 = [frozenset(s) for k in range(8) for s in itertools.combinations(range(7), k)]
PZ7 = SR("P(Z7)", Z7, lambda x, y: x | y, lambda x, y: _mink(x, y, 7), frozenset(), frozenset([0]))
ZM = [NINF] + list(range(-4, 5))
B3Z = SR("B3xZmax", [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in ZM],
         lambda x, y: (x[0] | y[0], x[1] | y[1], x[2] | y[2], max(x[3], y[3])),
         lambda x, y: (x[0] & y[0], x[1] & y[1], x[2] & y[2], x[3] + y[3]),
         (0, 0, 0, NINF), (1, 1, 1, 0))


def alea(S):
    return random.choice(S.elems)


# ---------- formules ----------
def occurrences(F):
    occ = []
    for j, cl in enumerate(F):
        for (x, pol) in cl:
            occ.append((j, x, pol))
    return occ


def ensembles(F):
    occ = occurrences(F)
    r = len(occ)
    vars_ = sorted({x for (_, x, _) in occ})
    A, Bs = set(), set()
    for a in itertools.product([0, 1], repeat=r):
        if all(len({a[i] for i, o in enumerate(occ) if o[1] == x}) <= 1 for x in vars_):
            A.add(a)
        if all(any(a[i] == o[2] for i, o in enumerate(occ) if o[0] == j) for j in range(len(F))):
            Bs.add(a)
    return occ, r, vars_, A, Bs


def satisfiable(F):
    vars_ = sorted({x for cl in F for (x, _) in cl})
    for val in itertools.product([0, 1], repeat=len(vars_)):
        d = dict(zip(vars_, val))
        if all(any(d[x] == pol for (x, pol) in cl) for cl in F):
            return True
    return False


# ---------- circuits factorisés (commutatifs) ----------
def circuit_H(S, z, n):
    s = [S.add(z[2 * i], z[2 * i + 1]) for i in range(n)]
    tot = S.zero
    for i in range(n):
        t = S.mul(z[2 * i], z[2 * i + 1])
        for j in range(n):
            if j != i:
                t = S.mul(t, S.mul(s[j], s[j]))
        tot = S.add(tot, t)
    return tot


def facteur_var(S, z, occ, x, val=None):
    ids = [i for i, o in enumerate(occ) if o[1] == x]
    p1 = S.prod(z[2 * i + 1] for i in ids)
    p0 = S.prod(z[2 * i] for i in ids)
    return p1 if val == 1 else p0 if val == 0 else S.add(p0, p1)


def circuit_P(S, z, occ, vars_):
    return S.prod(facteur_var(S, z, occ, x) for x in vars_)


def circuit_Q(S, z, occ, nclauses):
    out = S.one
    for j in range(nclauses):
        ids = [i for i, o in enumerate(occ) if o[0] == j]
        fac = S.zero
        for pat in itertools.product([0, 1], repeat=len(ids)):
            if any(pat[k] == occ[i][2] for k, i in enumerate(ids)):
                fac = S.add(fac, S.prod(z[2 * i + pat[k]] for k, i in enumerate(ids)))
        out = S.mul(out, fac)
    return out


def brut(S, z, r, ens):
    return S.somme(S.prod(z[2 * i + c] for i, c in enumerate(a)) for a in ens)


def extraire(S, z, occ, vars_, Q, h):
    """Rend (affectation, nombre de tests d'égalité)."""
    facs = [facteur_var(S, z, occ, x) for x in vars_]
    suff = [S.one] * (len(vars_) + 1)
    for k in range(len(vars_) - 1, -1, -1):
        suff[k] = S.mul(facs[k], suff[k + 1])
    pref = S.one
    aff, tests = {}, 0
    for k, x in enumerate(vars_):
        f1 = facteur_var(S, z, occ, x, 1)
        t = S.mul(S.mul(S.mul(pref, f1), suff[k + 1]), Q)
        tests += 1
        if S.add(t, h) != h:
            aff[x], pref = 1, S.mul(pref, f1)
        else:
            aff[x], pref = 0, S.mul(pref, facteur_var(S, z, occ, x, 0))
    return aff, tests


def formule_aleatoire(nv, ncl):
    F = []
    for _ in range(ncl):
        k = random.choice([0, 1, 2, 3, 3, 3]) if random.random() < 0.15 else random.choice([1, 2, 3])
        F.append([(random.randrange(nv), random.randint(0, 1)) for _ in range(k)])
    return F


CAS = {
    "formule vide": [],
    "clause vide": [[]],
    "clause vide + autre": [[(0, 1)], []],
    "tautologie": [[(0, 1), (0, 0)]],
    "variable répétée": [[(0, 1), (0, 1), (1, 0)]],
    "clauses répétées": [[(0, 1), (1, 1)], [(0, 1), (1, 1)]],
    "contradiction x, ¬x": [[(0, 1)], [(0, 0)]],
    "x∨x∨x, ¬x": [[(0, 1), (0, 1), (0, 1)], [(0, 0)]],
}

if __name__ == "__main__":
    SRS = [B, LAM, PI3, PZ3, PZ7, B3Z]
    print("== L13 : cas limites (points aléatoires, 30 par semi-anneau) ==")
    for nom, F in CAS.items():
        occ, r, vars_, A, Bs = ensembles(F)
        sat = satisfiable(F)
        ecarts = 0
        for S in SRS:
            for _ in range(30):
                z = tuple(alea(S) for _ in range(2 * r))
                U = us(S, z, r)
                h = H(S, U)
                P, Q = brut(S, z, r, A), brut(S, z, r, Bs)
                if (P, Q, h) != (circuit_P(S, z, occ, vars_), circuit_Q(S, z, occ, len(F)), circuit_H(S, z, r)):
                    ecarts += 1
                G = S.add(h, S.mul(P, Q))
                droite = S.add(h, S.somme(S.mul(U[a], U[a]) for a in A & Bs))
                if G != droite:
                    ecarts += 1
                if not sat and G != h:
                    ecarts += 1
        # point cohérent d'une affectation satisfaisante
        diff = None
        for a in A & Bs:
            S = B
            z = tuple(1 if a[i] == c else 0 for i in range(r) for c in (0, 1))
            U = us(S, z, r)
            diff = S.add(H(S, U), S.mul(brut(S, z, r, A), brut(S, z, r, Bs))) != H(S, U)
            break
        print(f"{nom:22s} r={r} v={len(vars_)} sat={sat} |A∩B|={len(A & Bs)} "
              f"G≠H en un point cohérent={diff} écarts={ecarts}")

    print("\n== L13 et L14 : formules aléatoires, r ≤ 7 ==")
    stats = {}
    for S in SRS:
        st = dict(formules=0, ecarts=0, extractions=0, echecs=0, tests_max_moins_v=0, noncoh=0)
        for _ in range(60):
            nv = random.randint(1, 3)
            while True:
                F = formule_aleatoire(nv, random.randint(0, 4))
                if len(occurrences(F)) <= 7:
                    break
            occ, r, vars_, A, Bs = ensembles(F)
            sat = satisfiable(F)
            st["formules"] += 1
            if sat != bool(A & Bs):
                st["ecarts"] += 1
            for _ in range(15):
                z = tuple(alea(S) for _ in range(2 * r))
                U = us(S, z, r)
                h = H(S, U)
                P, Q = circuit_P(S, z, occ, vars_), circuit_Q(S, z, occ, len(F))
                if (P, Q, h) != (brut(S, z, r, A), brut(S, z, r, Bs), circuit_H(S, z, r)) or h != circuit_H(S, z, r):
                    st["ecarts"] += 1
                G = S.add(h, S.mul(P, Q))
                if not sat and G != h:
                    st["ecarts"] += 1
                if G != h:
                    if not sat:
                        continue
                    if any(x not in (S.zero, S.one) for x in z):
                        st["noncoh"] += 1
                    aff, t = extraire(S, z, occ, vars_, Q, h)
                    st["extractions"] += 1
                    if t != len(vars_):
                        st["tests_max_moins_v"] += 1
                    if not all(any(aff[x] == pol for (x, pol) in cl) for cl in F):
                        st["echecs"] += 1
        print(f"{S.nom:8s} {st}")

    print("\n== Sans commutativité : Mat2(B), circuit de P_F par variable contre la somme ordonnée ==")
    F = [[(0, 1), (1, 1)], [(0, 0), (1, 0)]]  # occurrences de x0 non contiguës
    occ, r, vars_, A, Bs = ensembles(F)
    diff = 0
    for _ in range(200):
        z = tuple(alea(MAT2) for _ in range(2 * r))
        if circuit_P(MAT2, z, occ, vars_) != brut(MAT2, z, r, A):
            diff += 1
    print(f"points où le circuit factorisé diffère de P_F : {diff}/200")
    diff = 0
    for _ in range(200):
        z = tuple(alea(MAT2) for _ in range(2 * r))
        U = us(MAT2, z, r)
        h = H(MAT2, U)
        if circuit_H(MAT2, z, r) != h:
            diff += 1
    print(f"points où le circuit commutatif de H diffère de H : {diff}/200")
