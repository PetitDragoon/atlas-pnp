"""CYC-0090, rédaction : contrôles des étapes écrites à la main.

1. Supports (preuve de R(2,2) >= 3) : énumère toutes les paires de sous-espaces affines (A1, A2) de F_2^4
   avec P inclus dans A1 u A2 et Z n A1 = Z n A2 ; contrôle les deux faits de comptage utilisés.
2. Rôles : valeurs des termes de K1 et K2 aux points utilisés, invariance par GL(2,2) x GL(2,2) et l'échange.
3. Phase cubique : (-1)^delta sur F_2^k n'est pas élémentaire pour k = 3, 4, 5 ; l'est pour k = 1, 2.
4. Majorations : chaque identité vérifiée point par point en rationnels exacts, chaque terme testé élémentaire.
Sortie : sortie_controles_main.txt.
"""
from fractions import Fraction
from itertools import product

from termes import sous_espaces_affines, est_affine
from elementaire import est_multiple_de_terme

H = Fraction(1, 2)


def bloc(z, b, k):
    return (z >> (b * k)) & ((1 << k) - 1)


# ------------------------------------------------------------------ 1. supports
def supports():
    V = range(16)
    Pset = {z for z in V if (z & 3) and (z >> 2)}
    Z = set(V) - Pset
    print(f"|P| = {len(Pset)}, |Z| = {len(Z)}")
    aff = sous_espaces_affines(4)
    ok = []
    for A1 in aff:
        for A2 in aff:
            if Pset <= (A1 | A2) and (Z & A1) == (Z & A2):
                ok.append((len(A1), len(A2)))
    print(f"paires (A1, A2) avec P dans A1 u A2 et Z n A1 = Z n A2 : {len(ok)} ; tailles : {sorted(set(ok))}")
    hyper = [A for A in aff if len(A) == 8]
    print(f"hyperplans affines : {len(hyper)} ; max |Z n H| = {max(len(Z & A) for A in hyper)}")
    plans_dans_Z = [sorted(A) for A in aff if len(A) == 4 and A <= Z]
    print(f"plans affines contenus dans Z : {plans_dans_Z}")
    # cas (a) : aucune matrice B 2x2 sur F_2 avec x^T B y = 1 pour tous x, y non nuls
    n = 0
    for bits in range(16):
        B = [[(bits >> (2 * r + c)) & 1 for c in range(2)] for r in range(2)]
        if all(((x & 1) * (B[0][0] * (y & 1) ^ B[0][1] * (y >> 1)) ^ (x >> 1) * (B[1][0] * (y & 1) ^ B[1][1] * (y >> 1))) == 1
               for x in (1, 2, 3) for y in (1, 2, 3)):
            n += 1
    print(f"formes bilinéaires valant 1 sur tous les couples non nuls : {n}")
    # contrôle par la définition de l'élémentarité, cas (a) : phases elementaires de support plein
    # valant 1 sur Z et != 1 sur P
    from termes import termes
    T = termes(4)
    pleins = [t for t in T if all(e is not None for e in t)]
    m = 0
    for t in pleins:
        # t normalisé vaut 1 en 0 ; on teste t == 1 sur Z et t != 1 sur P
        if all(t[z] == 0 for z in Z) and all(t[z] != 0 for z in Pset):
            m += 1
    print(f"termes de support plein valant 1 sur Z et != 1 sur tout P : {m}")


# ------------------------------------------------------------------ 2. rôles
d = [1, 0, 0, 0]
v = [-1, 1, 1, 1]
un = [1, 1, 1, 1]


def prod(a, b, c):
    return tuple(c * a[x] * b[y] for y in range(4) for x in range(4))  # indice z = x + 4 y


def val(f, x, y):
    return f[x + 4 * y]


K1 = [prod(d, d, -1), prod(un, un, H), prod(v, v, H)]
K2 = [prod(d, d, 1), prod(v, un, H), prod(un, v, H)]
F = tuple(Fraction(1 if (x and y) else 0) for y in range(4) for x in range(4))

GL2 = []
for a, b in product(range(1, 4), repeat=2):
    if a != b:
        GL2.append({0: 0, 1: a, 2: b, 3: a ^ b})  # e1 -> a, e2 -> b


def roles():
    for nom, K in (("K1", K1), ("K2", K2)):
        s = tuple(sum(f[z] for f in K) for z in range(16))
        print(f"{nom} : somme = C2 (x) C2 : {s == F}")
        print(f"   valeurs en (0,0) : {sorted(val(f, 0, 0) for f in K)}")
        for x0 in (1, 2, 3):
            vals = [val(f, x0, 0) for f in K]
            print(f"   valeurs en (x0,0), x0 = {x0} : {vals}")
        # tranche x = 0 du terme qui vaut -1/2 en (x0, 0)
        j1 = [j for j in range(3) if val(K[j], 1, 0) == -H]
        assert len(j1) == 1
        tr = [val(K[j1[0]], 0, y) for y in range(4)]
        print(f"   terme de rôle j1 (valeur -1/2 en (x0,0)) : tranche x = 0 : {tr}")
        # points de (X\\0) x (Y\\0) : exactement un terme nul, les autres valent 1/2
        okp = all(sorted(val(f, x, y) for f in K) == [0, H, H] for x in (1, 2, 3) for y in (1, 2, 3))
        print(f"   en tout (x, y) avec x, y non nuls : valeurs {{0, 1/2, 1/2}} : {okp}")
        # le terme nul sur ces points est le même (rôle delta (x) delta)
        nuls = {j for x in (1, 2, 3) for y in (1, 2, 3) for j in range(3) if val(K[j], x, y) == 0}
        print(f"   indice du terme nul sur (X\\0) x (Y\\0) : {nuls}")
        # invariance : chaque terme est invariant par (x, y) -> (Mx, Ny)
        inv = all(tuple(f[M[x] + 4 * Nn[y]] for y in range(4) for x in range(4)) == f
                  for f in K for M in GL2 for Nn in GL2)
        ech = set(K) == {tuple(f[y + 4 * x] for y in range(4) for x in range(4)) for f in K}
        print(f"   termes invariants un par un par GL(2,2) x GL(2,2) ({len(GL2)}^2 éléments) : {inv} ;"
              f" ensemble stable par l'échange des blocs : {ech}")
        # chaque terme est élémentaire (réel)
        print(f"   termes élémentaires réels : {all(est_multiple_de_terme([(Fraction(c), 0) for c in f], reel=True) for f in K)}")


# ------------------------------------------------------------------ 3. phase cubique
def phase_cubique():
    for k in range(1, 6):
        f = [(-1 if z == 0 else 1, 0) for z in range(2 ** k)]
        print(f"(-1)^delta sur F_2^{k} élémentaire : {est_multiple_de_terme(f)}")


# ------------------------------------------------------------------ 4. majorations
def verifie(nom, n, termes_coeffs, cible):
    ok = True
    for z in range(2 ** n):
        s = sum(c * f(z) for c, f in termes_coeffs)
        if s != cible(z):
            ok = False
    elem = all(est_multiple_de_terme([(Fraction(f(z)), 0) for z in range(2 ** n)], reel=True) for _, f in termes_coeffs)
    coeffs_reels = all(isinstance(c, (int, Fraction)) for c, _ in termes_coeffs)
    print(f"{nom} : {len(termes_coeffs)} termes ; égalité sur les {2 ** n} points : {ok} ;"
          f" termes élémentaires réels : {elem} ; coefficients réels : {coeffs_reels}")
    return ok and elem


def Cw(k):
    return lambda y: 0 if y == 0 else 1


def majorations():
    D = lambda y: 1 if y == 0 else 0
    Vv = lambda y: -1 if y == 0 else 1
    U = lambda y: 1

    def tens(fs, k):
        return lambda z: __import__('math').prod(f(bloc(z, b, k)) for b, f in enumerate(fs))

    def tens_var(fs, ks):
        def g(z):
            r, off = 1, 0
            for f, k in zip(fs, ks):
                r *= f((z >> off) & ((1 << k) - 1))
                off += k
            return r
        return g

    # (M1) C2 (x) C2
    verifie("(M1) C2(x)C2 = 1/2 1(x)1 - d(x)d + 1/2 v(x)v", 4,
            [(H, tens([U, U], 2)), (-1, tens([D, D], 2)), (H, tens([Vv, Vv], 2))], tens([Cw(2), Cw(2)], 2))
    # (M2) C_j (x) C_k = (1 - d) (x) (1 - d), quatre termes
    for j, k in ((2, 3), (3, 3), (3, 2)):
        verifie(f"(M2) C{j}(x)C{k} = 1(x)1 - d(x)1 - 1(x)d + d(x)d", j + k,
                [(1, tens_var([U, U], [j, k])), (-1, tens_var([D, U], [j, k])), (-1, tens_var([U, D], [j, k])),
                 (1, tens_var([D, D], [j, k]))], tens_var([Cw(j), Cw(k)], [j, k]))
    # (M3) C2^(x)3, cinq termes réels, et la variante
    verifie("(M3) C2^(x)3 = 1/4 (111 + 1vv + v1v + vv1) - ddd", 6,
            [(Fraction(1, 4), tens([U, U, U], 2)), (Fraction(1, 4), tens([U, Vv, Vv], 2)),
             (Fraction(1, 4), tens([Vv, U, Vv], 2)), (Fraction(1, 4), tens([Vv, Vv, U], 2)), (-1, tens([D, D, D], 2))],
            tens([Cw(2)] * 3, 2))
    verifie("(M3') C2^(x)3 = ddd + 1/4 (11v + 1v1 + v11 + vvv)", 6,
            [(1, tens([D, D, D], 2)), (Fraction(1, 4), tens([U, U, Vv], 2)), (Fraction(1, 4), tens([U, Vv, U], 2)),
             (Fraction(1, 4), tens([Vv, U, U], 2)), (Fraction(1, 4), tens([Vv, Vv, Vv], 2))],
            tens([Cw(2)] * 3, 2))
    # (M3'') forme générale m = 2..5 : C2^(x)m = 2^(1-m) sum_{|S| = m+1 mod 2} v^S + (-1)^m d^(x)m
    for m in range(2, 6):
        tc = []
        for S in range(2 ** m):
            if bin(S).count("1") % 2 == (m + 1) % 2:
                tc.append((Fraction(1, 2 ** (m - 1)), tens([Vv if (S >> b) & 1 else U for b in range(m)], 2)))
        tc.append(((-1) ** m, tens([D] * m, 2)))
        verifie(f"(M3'') C2^(x){m}, forme générale ({2 ** (m - 1) + 1} termes)", 2 * m, tc, tens([Cw(2)] * m, 2))
    # (M4) C3^(x)3 par inclusion-exclusion, 8 termes
    tc = []
    for S in range(8):
        tc.append(((-1) ** bin(S).count("1"), tens([D if (S >> b) & 1 else U for b in range(3)], 3)))
    verifie("(M4) C3^(x)3 = sum_S (-1)^|S| d^S (inclusion-exclusion)", 9, tc, tens([Cw(3)] * 3, 3))


if __name__ == "__main__":
    print("== 1. supports")
    supports()
    print("== 2. rôles")
    roles()
    print("== 3. phase cubique")
    phase_cubique()
    print("== 4. majorations")
    majorations()
