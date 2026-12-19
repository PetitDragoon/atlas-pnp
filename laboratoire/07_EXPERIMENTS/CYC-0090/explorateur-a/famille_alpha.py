"""Analogue du théorème 4.1 de Lovitz et Steffan pour la famille à trois bits
Psi_alpha = C_2 (x) (e_0 + alpha e_1) = A + alpha B,
A = C_2 (x) e_0, B = C_2 (x) e_1 (bits 0,1 : la clause ; bit 2 : z).

Calcul de l'ensemble EXACT E des alpha complexes pour lesquels
R(Psi_alpha) <= 3 (alpha = infini compris sous la forme B).

Méthode (rapport, Dérivation, lemme 4) : Psi_alpha est dans vect(g1,g2,g3)
ssi A + alpha B y est.  Pour chaque g1 (les 1080 termes, sans réduction
par symétrie), on hache les images des autres termes dans
V / <A, B, g1> (dimension 5) ; une collision (g2, g3) ou une image nulle
est nécessaire.  Pour chaque candidat on résout exactement sur Q(i)
le système  alpha B - sum c_j g_j = -A  (inconnues alpha, c_j) ; on garde
les solutions, et on signale si A et B sont tous deux dans vect(g)
(rang <= 3 pour tout alpha).  La condition étant linéaire en alpha,
chaque triplet donne au plus une valeur, toujours dans Q(i).
"""
import time
from fractions import Fraction
from stab import to_gauss, P, I
from certif import Certifier, gmod, proj_key, rank_mod, rank_exact
from contractions4 import tensor, C2

A = tensor(C2, [(1, 0), (0, 0)])
B = tensor(C2, [(0, 0), (1, 0)])


def gfr(a):
    return (Fraction(a[0]), Fraction(a[1]))


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def solve_exact(cols, rhs):
    """Résout sum x_j cols[j] = rhs sur Q(i).  Renvoie (statut, x) :
    statut 'aucune', 'unique' ou 'multiple' (x = une solution)."""
    m = len(rhs)
    k = len(cols)
    M = [[gfr(cols[j][r]) for j in range(k)] + [gfr(rhs[r])] for r in range(m)]
    piv_cols = []
    row = 0
    for c in range(k):
        pr = next((r for r in range(row, m) if M[r][c] != (0, 0)), None)
        if pr is None:
            continue
        M[row], M[pr] = M[pr], M[row]
        inv = ginv(M[row][c])
        M[row] = [gmul(x, inv) for x in M[row]]
        for r in range(m):
            if r != row and M[r][c] != (0, 0):
                f = M[r][c]
                M[r] = [gsub(x, gmul(f, y)) for x, y in zip(M[r], M[row])]
        piv_cols.append(c)
        row += 1
    for r in range(row, m):
        if M[r][k] != (0, 0):
            return "aucune", None
    x = [(Fraction(0), Fraction(0))] * k
    for r, c in enumerate(piv_cols):
        x[c] = M[r][k]
    return ("unique" if len(piv_cols) == k else "multiple"), x


def main():
    cert = Certifier(3)
    S = cert.states
    mods = cert.mods
    Am, Bm = gmod(A, P, I), gmod(B, P, I)
    alphas = {}
    all_alpha = []
    t0 = time.time()
    ncand = 0
    for i1 in range(len(S)):
        g1 = mods[i1]
        # base réduite de W = <A, B, g1> modulo P
        basis = []
        pivs = []
        for v in (Am, Bm, g1):
            w = list(v)
            for b, pc in zip(basis, pivs):
                if w[pc]:
                    f = w[pc]
                    w = [(x - f * y) % P for x, y in zip(w, b)]
            pc = next((j for j, x in enumerate(w) if x), None)
            if pc is None:
                continue
            inv = pow(w[pc], P - 2, P)
            w = [x * inv % P for x in w]
            for t in range(len(basis)):
                if basis[t][pc]:
                    f = basis[t][pc]
                    basis[t] = [(x - f * y) % P for x, y in zip(basis[t], w)]
            basis.append(w)
            pivs.append(pc)
        # classes d'images proportionnelles ; TOUTES les paires de chaque
        # classe sont examinées (avec A et B dans le quotient, un premier
        # représentant ne suffit pas : il peut donner une autre valeur de alpha)
        classes = {}
        for idx in range(len(S)):
            if idx == i1:
                continue
            w = list(mods[idx])
            for b, pc in zip(basis, pivs):
                if w[pc]:
                    f = w[pc]
                    w = [(x - f * y) % P for x, y in zip(w, b)]
            classes.setdefault(proj_key(w), []).append(idx)
        cands = []
        for k, members in classes.items():
            if k is None:
                cands.extend((i1, m) for m in members)
            for a in range(len(members)):
                for b in range(a + 1, len(members)):
                    cands.append((i1, members[a], members[b]))
        for cand in cands:
            ncand += 1
            gs = [to_gauss(S[j]) for j in cand]
            # A et B tous deux dans vect(gs) ?
            rg = rank_exact(gs)
            if rank_exact(gs + [A]) == rg and rank_exact(gs + [B]) == rg:
                all_alpha.append(cand)
                continue
            negA = [(-a, -b) for (a, b) in A]
            st, x = solve_exact([B] + gs, negA)
            if st == "aucune":
                # peut-être alpha = infini : B dans vect(gs)
                if rank_exact(gs + [B]) == rg:
                    alphas.setdefault("infini", cand)
                continue
            # ici B n'est pas dans vect(gs) (sinon : A aussi, cas traité, ou aucune
            # solution) ; deux solutions ont donc le même alpha : alpha = x[0].
            a = x[0]
            key = (a[0], a[1])
            alphas.setdefault(key, cand)
        if (i1 + 1) % 200 == 0:
            print(f"  ... {i1+1}/1080, candidats {ncand}, valeurs de alpha {len(alphas)}, {time.time()-t0:.0f} s", flush=True)
    print(f"candidats examinés : {ncand}")
    print(f"triplets avec rang <= 3 pour tout alpha : {len(all_alpha)}")
    def show(k):
        if k == "infini":
            return "infini"
        re, im = k
        return f"{re}" if im == 0 else f"{re} + {im} i"
    print(f"ensemble E des alpha avec R(C_2 (x) (e0 + alpha e1)) <= 3 : {len(alphas)} valeurs")
    for k in sorted(alphas, key=lambda z: (z == "infini", str(z))):
        print(f"   alpha = {show(k):>20}   triplet {alphas[k]}")
    print(f"4/3 dans E : {(Fraction(4, 3), Fraction(0)) in alphas}")
    # contrôle de cohérence : E est stable par le groupe de Clifford à un bit
    # agissant sur z (alpha -> i alpha, 1/alpha, (1-alpha)/(1+alpha)),
    # puisque ces unitaires envoient termes élémentaires sur termes élémentaires.
    def act(k, which):
        if k == "infini":
            return {"S": "infini", "X": (Fraction(0), Fraction(0)), "H": (Fraction(-1), Fraction(0))}[which]
        a = k
        if which == "S":
            return (-a[1], a[0])
        if which == "X":
            if a == (0, 0):
                return "infini"
            return ginv(a)
        num = (1 - a[0], -a[1])
        den = (1 + a[0], a[1])
        if den == (0, 0):
            return "infini"
        return gmul(num, ginv(den))
    stable = all(act(k, w) in alphas for k in alphas for w in "SXH")
    print(f"E stable par alpha -> i alpha, 1/alpha, (1-alpha)/(1+alpha) : {stable}")
    print(f"durée {time.time()-t0:.0f} s")


if __name__ == "__main__":
    main()
