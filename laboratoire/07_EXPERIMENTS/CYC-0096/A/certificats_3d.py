"""Certificats explicites de degré 3d pour les six témoins, vérifiés par développement exact sur Z.

- Cas A (lemme A.2) : un mineur 3x3 de déterminant +-1 dans un aplatissement de T. Télescopage ligne à ligne :
    det(M_T) = det(M_Q - M_f) = -sum_i sum_k f_{ik} * Cof_{ik}(lignes T_1..T_{i-1}, *, Q_{i+1}..Q_3),
  car det(M_Q) = 0 identiquement (M_Q est de rang <= 2). Chaque cofacteur contient au plus deux lignes de Q,
  donc est de degré <= 2d. On divise par det(M_T) = +-1 : coefficients entiers.
- Cas B : le certificat du tableau 9 (certificat_W9.py), transporté par la contraction (lemme A.5) :
  W complété : projection du troisième mode F^3 -> F^2 ; W4 : forme l(e1)=1, l(e2)=0 sur le quatrième mode,
  substitution y_{r,1} = x_{r,1} * V^(3)_{0,r}.
Usage : python3 -B certificats_3d.py
"""
import sys, time
from fractions import Fraction
from itertools import permutations
from commun import TEMOINS, f, pmul, padd, pscal, deg, Q, multi_indices
import certificat_W9 as C9

def sgn(perm):
    s, p = 1, list(perm)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]: s = -s
    return s

def det3_poly(Mat):
    out = {}
    for perm in permutations(range(3)):
        P = {(): sgn(perm)}
        for i in range(3):
            P = pmul(P, Mat[i][perm[i]])
        out = padd(out, P)
    return out

def cert_mineur(T, dims, A, rows, cols):
    """A : modes du paquet ligne ; rows/cols : 3 multi-indices partiels. Renvoie g (dict J -> poly)."""
    d = len(dims)
    B = [t for t in range(d) if t not in A]
    def J_of(ra, cb):
        J = [None] * d
        for t, a in zip(A, ra): J[t] = a
        for t, b in zip(B, cb): J[t] = b
        return tuple(J)
    Js = [[J_of(ra, cb) for cb in cols] for ra in rows]
    MT = [[Fraction(T.get(J, 0)) for J in row] for row in Js]
    detT = sum(sgn(pm) * MT[0][pm[0]] * MT[1][pm[1]] * MT[2][pm[2]] for pm in permutations(range(3)))
    assert detT != 0
    MQ = [[{Q(0, J): 1, Q(1, J): 1} for J in row] for row in Js]
    assert det3_poly(MQ) == {}, "det(M_Q) devrait être identiquement nul"
    g = {}
    for i in range(3):
        for k in range(3):
            # cofacteur (i,k) de la matrice de lignes T_0..T_{i-1}, (ligne i), Q_{i+1}..Q_2
            rr = [j for j in range(3) if j != i]; cc = [j for j in range(3) if j != k]
            def ent(j, l):
                return {(): MT[j][l]} if j < i else MQ[j][l]
            m2 = padd(pmul(ent(rr[0], cc[0]), ent(rr[1], cc[1])), pmul(ent(rr[0], cc[1]), ent(rr[1], cc[0])), 0, -1)
            cof = pscal(m2, (-1) ** (i + k))
            J = Js[i][k]
            g[J] = padd(g.get(J, {}), pscal(cof, Fraction(-1) / detT))
    return g, detT

def cert_W_enonce():
    """Multiplicateurs du tableau 9 dans les variables de l'énoncé (tenseur W 2x2x2)."""
    g = {}
    for kappa, p, q, (al, i, j) in C9.ROWS:
        pp, qq = C9.lire(p), C9.lire(q)
        A = {}
        for m in (tuple(sorted(C9.mono(pp, 0) + C9.mono(qq, 1))), tuple(sorted(C9.mono(pp, 1) + C9.mono(qq, 0)))):
            A[m] = A.get(m, 0) + Fraction(kappa, 2)
        J = (al, i, 1 - j)
        g[J] = padd(g.get(J, {}), {m: c for m, c in A.items() if c})
    return g

def substitue(P, sub):
    """sub : variable -> polynôme."""
    out = {}
    for m, c in P.items():
        Rm = {(): c}
        for v in m:
            Rm = pmul(Rm, sub.get(v, {(v,): 1}))
        out = padd(out, Rm)
    return out

def verifie(T, dims, g):
    tot, dm, entiers = {}, 0, True
    for J, gJ in g.items():
        entiers &= all(Fraction(c).denominator == 1 for c in gJ.values())
        P = pmul(gJ, f(T, dims, J))
        if P: dm = max(dm, deg(P))
        tot = padd(tot, P)
    return tot == {(): 1}, dm, entiers

def main():
    ok = True
    plan = {
        "I3": ("mineur", [0], [(0,), (1,), (2,)], [(0,), (1,), (2,)]),
        "S": ("mineur", [2], [(0,), (1,), (2,)], [(0, 0), (1, 1), (0, 1)]),
        "unite3": ("mineur", [0], [(0,), (1,), (2,)], [(0, 0), (1, 1), (2, 2)]),
        "W": ("tableau9",), "Wcomplete": ("tableau9",), "W4": ("tableau9",),
    }
    gW = cert_W_enonce()
    for nom, how in plan.items():
        t0 = time.time()
        T, dims = TEMOINS[nom]()
        d = len(dims)
        info = ""
        if how[0] == "mineur":
            g, detT = cert_mineur(T, dims, how[1], how[2], how[3])
            info = f"mineur 3x3 de l'aplatissement {how[1]} | reste, det = {detT}"
        elif nom == "W":
            g = gW; info = "tableau 9"
        elif nom == "Wcomplete":
            g = gW; info = "tableau 9 (projection F^3 -> F^2 du troisième mode : même polynômes)"
        else:  # W4
            sub = {(0, a, r): {tuple(sorted([(0, a, r), (3, 0, r)])): 1} for a in range(2) for r in range(2)}
            g = {J + (0,): substitue(P, sub) for J, P in gW.items()}
            info = "tableau 9 transporté : y_{r,1} = V^(0)_{a,r} * V^(3)_{0,r}"
        good, dm, entiers = verifie(T, dims, g)
        print(f"{nom:10s} d={d}: somme = 1 : {good} ; degré max = {dm} (3d = {3*d}) ; coefficients entiers : {entiers} ; {info}  {time.time()-t0:.2f}s")
        ok &= good and dm == 3 * d and entiers
    print("VERDICT :", "six certificats de degré 3d à coefficients entiers, valables sur tout corps" if ok else "ÉCHEC")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
