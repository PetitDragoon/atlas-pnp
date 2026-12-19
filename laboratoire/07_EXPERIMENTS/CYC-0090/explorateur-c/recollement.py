"""Recollement exhaustif (explorateur C, CYC-0090).

Principe. Si f = c1 g1 + c2 g2 + c3 g3 sur F_2^6 et si la restriction de f à un
sous-espace affine E0 de dimension 4 est C_2 (x) C_2 (rang exactement 3), alors
les restrictions des g_j à E0 forment une écriture à 3 termes de C_2 (x) C_2,
donc (à une symétrie près, qui se relève à f) l'une des classes calculées par
classe_decomp.py. Les coefficients c_j sont alors fixés (termes indépendants).
On prolonge ensuite coordonnée par coordonnée : si g est élémentaire sur
E + {0, e} et non nulle sur E, sa moitié nouvelle est soit nulle, soit
   h'(y) = i^kappa * h(y + a) * (-1)^{lambda(y + a)}
(lemme de prolongement, démontré dans le rapport). On énumère toutes ces
moitiés et on garde les triplets qui donnent la bonne valeur de f sur la
moitié nouvelle (calcul exact en entiers de Gauss). Aucun cas n'est perdu.

Problèmes :
  c2c3   : C_2 (x) C_3 sur 5 bits (une étape)
  c3c3   : C_3 (x) C_3 sur 6 bits (deux étapes)
  c2c2c2 : C_2 (x) C_2 (x) C_2 sur 6 bits (deux étapes)
Option 'reel' : classes réelles et kappa dans {0, 2}.
"""
import sys
import json
from itertools import combinations
from stab import popc, IPOW

IP = [1, 1j, -1, -1j]


def gauss_det3(M):
    a, b, c = M
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def exact_coeffs(F, terms):
    """Renvoie (D, [n_j]) entiers de Gauss avec sum n_j g_j = D F exactement."""
    N = len(F)
    vals = [[0j if v < 0 else IP[v] for v in t] for t in terms]
    for rows in combinations(range(N), 3):
        M = [[vals[j][r] for j in range(3)] for r in rows]
        det = gauss_det3(M)
        if det == 0:
            continue
        nums = []
        for j in range(3):
            Mj = [row[:] for row in M]
            for i, r in enumerate(rows):
                Mj[i][j] = complex(F[r])
            nums.append(gauss_det3(Mj))
        cd = det.conjugate()
        D = int((det * cd).real)
        n = [x * cd for x in nums]
        for p in range(N):
            s = sum(n[j] * vals[j][p] for j in range(3))
            if s != D * F[p]:
                return None
        return D, n
    return None


def extensions(h, real=False):
    """Toutes les moitiés nouvelles possibles (tuples de codes, -1 = zéro)."""
    N = len(h)
    out = {tuple([-1] * N)}
    kap = (0, 2) if real else (0, 1, 2, 3)
    for a in range(N):
        for lam in range(N):
            base = []
            for y in range(N):
                v = h[y ^ a]
                if v < 0:
                    base.append(-1)
                else:
                    base.append((v + 2 * (popc(lam & (y ^ a)) & 1)) % 4)
            for k in kap:
                out.add(tuple(-1 if v < 0 else (v + k) % 4 for v in base))
    return sorted(out)


def is_stab(vec):
    """Test indépendant : support affine et phase i^l (-1)^q."""
    pts = [p for p, v in enumerate(vec) if v >= 0]
    if not pts:
        return False
    x0 = pts[0]
    S = set(p ^ x0 for p in pts)
    # base de S
    basis = []
    span = {0}
    for v in sorted(S):
        if v not in span:
            basis.append(v)
            span = span | {s ^ v for s in span}
    if span != S:
        return False
    d = len(basis)
    e = []
    for t in range(2 ** d):
        x = x0
        for i in range(d):
            if (t >> i) & 1:
                x ^= basis[i]
        e.append((vec[x] - vec[x0]) % 4)
    # partie impaire linéaire
    lam = 0
    for i in range(d):
        if e[1 << i] % 2:
            lam |= 1 << i
    for t in range(2 ** d):
        if e[t] % 2 != popc(lam & t) % 2:
            return False
    # reste : e - l (entier) doit être 2*q, q de degré <= 2
    qv = []
    for t in range(2 ** d):
        r = (e[t] - (popc(lam & t) & 1)) % 4
        if r % 2:
            return False
        qv.append(r // 2)
    # transformée de Möbius
    a = qv[:]
    for i in range(d):
        for t in range(2 ** d):
            if (t >> i) & 1:
                a[t] ^= a[t ^ (1 << i)]
    return all(a[t] == 0 for t in range(2 ** d) if popc(t) > 2)


def cval(v):
    return 0j if v < 0 else IP[v]


def step(sols, target, real):
    """sols : liste de (D, n, terms). Prolonge d'une coordonnée."""
    out = []
    for D, n, terms in sols:
        Lc = [extensions(t, real) for t in terms]
        T = [D * x for x in target]
        N = len(target)
        d3 = {}
        for h3 in Lc[2]:
            key = tuple(n[2] * cval(v) for v in h3)
            d3.setdefault(key, []).append(h3)
        for h1 in Lc[0]:
            v1 = [n[0] * cval(v) for v in h1]
            for h2 in Lc[1]:
                key = tuple(T[p] - v1[p] - n[1] * cval(h2[p]) for p in range(N))
                for h3 in d3.get(key, ()):
                    out.append((D, n, [terms[0] + h1, terms[1] + h2, terms[2] + h3]))
    return out


def main():
    prob = sys.argv[1]
    real = len(sys.argv) > 2 and sys.argv[2] == "reel"
    data = json.load(open("classes_2_2.json"))
    F2 = [1 if (p & 3) and (p >> 2) & 3 else 0 for p in range(16)]
    sols = []
    nclass = 0
    # Les classes sont calculées à l'échange des deux blocs près ; cet échange
    # ne se relève pas toujours (C_2 x C_3) : on ajoute donc l'image échangée.
    def swap(t):
        out = [-1] * 16
        for p in range(16):
            out[((p & 3) << 2) | (p >> 2)] = t[p]
        f0 = next(v for v in out if v >= 0)
        return tuple((v - f0) % 4 if v >= 0 else -1 for v in out)
    starts = []
    for cl in data["classes"]:
        for c in (cl, [swap(t) for t in cl]):
            key = tuple(sorted(tuple(t) for t in c))
            if key not in starts:
                starts.append(key)
    for cl in starts:
        terms = [tuple(t) for t in cl]
        ec = exact_coeffs(F2, terms)
        assert ec is not None
        D, n = ec
        if real:
            if any(v % 2 for t in terms for v in t if v >= 0):
                continue
            if any(x.imag != 0 for x in n):
                continue
        nclass += 1
        sols.append((D, n, terms))
    print("problème", prob, "réel" if real else "complexe", "classes de départ", nclass)
    if prob in ("c2c3", "c3c3"):
        # bit 4 = y3 ; moitié y3 = 1 : cible C_2(x)
        t1 = [1 if (p & 3) else 0 for p in range(16)]
        targets = [t1]
        if prob == "c3c3":
            # bit 5 = x3 ; moitié x3 = 1 : cible C_3(y), y = bits 2,3,4
            t2 = [1 if (p >> 2) & 7 else 0 for p in range(32)]
            targets.append(t2)
        full = lambda p: (1 if ((p & 3) | (((p >> 5) & 1) << 2)) else 0) * (1 if (p >> 2) & 7 else 0)
    elif prob == "c2c2c2":
        # bit 4 = s1 (z1 = 1 + s1), bit 5 = s2 = z2
        t1 = [0] * 16
        t2 = [1 if (p & 3) and ((p >> 2) & 3) else 0 for p in range(32)]
        targets = [t1, t2]

        def full(p):
            x, y = p & 3, (p >> 2) & 3
            z = (1 ^ ((p >> 4) & 1)) | (((p >> 5) & 1) << 1)
            return 1 if x and y and z else 0
    else:
        raise SystemExit("problème inconnu")
    for lvl, tg in enumerate(targets):
        sols = step(sols, tg, real)
        print("après l'étape", lvl + 1, ":", len(sols), "écritures partielles", flush=True)
    # vérification indépendante des solutions finales
    good = 0
    for D, n, terms in sols:
        Np = len(terms[0])
        ok = all(is_stab(t) for t in terms)
        ok = ok and all(sum(n[j] * cval(terms[j][p]) for j in range(3)) == D * full(p) for p in range(Np))
        good += ok
    print("solutions finales vérifiées :", good)
    for D, n, terms in sols[:5]:
        print("D", D, "n", n)
        for t in terms:
            print("  ", "".join(".+i-j"[v + 1] for v in t))


if __name__ == "__main__":
    main()
