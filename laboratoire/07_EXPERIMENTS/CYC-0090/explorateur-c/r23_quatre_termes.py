"""R(2,3) avec 4 termes : cas (i) (explorateur C, CYC-0090).

Cas (i) : dans une écriture f = sum_{j=1..4} c_j g_j de C_2^{(x)3}, l'un des
termes est nul sur une des neuf copies de C_2 (x) C_2 (deux blocs libres,
le troisième fixé à une valeur non nulle). Par symétrie (GL(2,2)^3 et
permutations des blocs), c'est la copie z = (1,0) et le terme 4. Les trois
autres termes y forment une écriture à 3 termes, donc l'une des classes de
classes_2_2.json. On prolonge alors comme dans recollement.py ; le terme 4,
nul jusque-là, prend une moitié nouvelle quelconque, déterminée (avec son
coefficient) par le résidu, qui doit être un multiple d'un terme élémentaire.

Ordre des coordonnées locales : bits 0,1 = x ; bits 2,3 = y ;
ordre A : bit 4 = s (z = (1+s, 0)), bit 5 = t (z2 = t).
Usage : python3 -B r23_quatre_termes.py [reel]
"""
import sys
import json
from recollement import extensions, exact_coeffs, is_stab

IP = [1, 1j, -1, -1j]


def cval(v):
    return 0j if v < 0 else IP[v]


def as_term(r, real):
    """Si r (entiers de Gauss) = n * terme élémentaire, renvoie (n, codes)."""
    f = next((i for i, x in enumerate(r) if x != 0), None)
    if f is None:
        return None
    n = r[f]
    codes = []
    for x in r:
        if x == 0:
            codes.append(-1)
            continue
        q = x / n
        e = None
        for k in range(4):
            if abs(q - IP[k]) < 1e-12:
                e = k
        if e is None:
            return None
        if real and e % 2:
            return None
        codes.append(e)
    codes = tuple(codes)
    if not is_stab(codes):
        return None
    return n, codes


def search(t1, t2, real, prescaled=False, verbose=True):
    """t1 : cible sur la moitié bit 4 = 1 (16 points) ; t2 : cible sur la
    moitié bit 5 = 1 (32 points). Si prescaled, les cibles sont déjà
    multipliées par D (contrôle positif)."""
    data = json.load(open("classes_2_2.json"))
    F2 = [1 if (p & 3) and (p >> 2) & 3 else 0 for p in range(16)]

    def full(p):
        x, y = p & 3, (p >> 2) & 3
        z = (1 ^ ((p >> 4) & 1)) | (((p >> 5) & 1) << 1)
        return 1 if x and y and z else 0

    partZ, partN = [], []
    for cl in data["classes"]:
        terms = [tuple(t) for t in cl]
        if real and any(v % 2 for t in terms for v in t if v >= 0):
            continue
        D, n = exact_coeffs(F2, terms)
        if real and any(x.imag != 0 for x in n):
            continue
        L = [extensions(t, real) for t in terms]
        for h1 in L[0]:
            v1 = [n[0] * cval(v) for v in h1]
            for h2 in L[1]:
                v12 = [v1[p] + n[1] * cval(h2[p]) for p in range(16)]
                for h3 in L[2]:
                    r = [(t1[p] if prescaled else D * t1[p]) - v12[p] - n[2] * cval(h3[p]) for p in range(16)]
                    newt = [terms[0] + h1, terms[1] + h2, terms[2] + h3]
                    if all(x == 0 for x in r):
                        partZ.append((D, n, newt))
                        continue
                    at = as_term(r, real)
                    if at is not None:
                        n4, c4 = at
                        partN.append((D, n + [n4], newt + [tuple([-1] * 16) + c4]))
    if verbose:
        print("réel" if real else "complexe")
    if verbose:
        print("étape 1 : terme 4 encore nul :", len(partZ), "; terme 4 non nul :", len(partN), flush=True)
    sols = []
    # terme 4 nul sur E1 : sa moitié nouvelle est libre
    for D, n, terms in partZ:
        L = [extensions(t, real) for t in terms]
        T = [x if prescaled else D * x for x in t2]
        for h1 in L[0]:
            v1 = [T[p] - n[0] * cval(h1[p]) for p in range(32)]
            for h2 in L[1]:
                v12 = [v1[p] - n[1] * cval(h2[p]) for p in range(32)]
                for h3 in L[2]:
                    r = [v12[p] - n[2] * cval(h3[p]) for p in range(32)]
                    if all(x == 0 for x in r):
                        sols.append(("rang3", terms, h1, h2, h3))
                        continue
                    at = as_term(r, real)
                    if at is not None:
                        sols.append((D, n + [at[0]], [terms[0] + h1, terms[1] + h2, terms[2] + h3,
                                                     tuple([-1] * 32) + at[1]]))
    if verbose:
        print("après étape 2 (branche nulle) :", len(sols), flush=True)
    # terme 4 non nul sur E1 : rencontre au milieu
    cnt = 0
    for D, n, terms in partN:
        L = [extensions(t, real) for t in terms]
        T = [x if prescaled else D * x for x in t2]
        left = {}
        for h3 in L[2]:
            v3 = [n[2] * cval(v) for v in h3]
            for h4 in L[3]:
                key = tuple(v3[p] + n[3] * cval(h4[p]) for p in range(32))
                left.setdefault(key, []).append((h3, h4))
        for h1 in L[0]:
            v1 = [T[p] - n[0] * cval(h1[p]) for p in range(32)]
            for h2 in L[1]:
                key = tuple(v1[p] - n[1] * cval(h2[p]) for p in range(32))
                for h3, h4 in left.get(key, ()):
                    sols.append((D, n, [terms[0] + h1, terms[1] + h2, terms[2] + h3, terms[3] + h4]))
        cnt += 1
    return sols


def main():
    """Options : 'reel' ; 'diag' pour la copie diagonale E0 = {z = y}
    (coordonnées locales : z = y + (s1, s2), s1 = bit 4, s2 = bit 5)."""
    real = "reel" in sys.argv[1:]
    diag = "diag" in sys.argv[1:]

    def full(p):
        x, y = p & 3, (p >> 2) & 3
        s = ((p >> 4) & 1) | (((p >> 5) & 1) << 1)
        z = (y ^ s) if diag else (1 ^ ((p >> 4) & 1)) | (((p >> 5) & 1) << 1)
        return 1 if x and y and z else 0

    t1 = [full(16 + p) for p in range(16)]
    t2 = [full(32 + p) for p in range(32)]
    assert all(full(p) == (1 if (p & 3) and (p >> 2) & 3 else 0) for p in range(16))
    print("copie", "diagonale z = y" if diag else "z = (1,0)")
    sols = search(t1, t2, real)
    print("après étape 2 (toutes branches) :", len(sols))
    good = 0
    for s in sols:
        if s[0] == "rang3":
            print("ATTENTION : écriture à 3 termes", s)
            continue
        D, n, terms = s
        ok = all(is_stab(t) for t in terms)
        ok = ok and all(sum(n[j] * cval(terms[j][p]) for j in range(4)) == D * full(p) for p in range(64))
        good += ok
    print("solutions vérifiées :", good)
    for s in sols[:3]:
        print(s)


if __name__ == "__main__":
    main()
