# Relance : python3 -I -B e9_necessite.py > sortie_e9.txt
# E9 : nécessité des ingrédients.  Trois retraits :
#  (1) sans masque : f~ = somme_{f(a)=1} u_a ;
#  (2) sans carrés : f^ = H + somme_{f(a)=1} u_a (Z_max, et les témoins finis) ;
#  (3) addition non idempotente : Z (entiers), F2, et N tronqué à 2 (1+1 = 2) pour comparaison.
# Pour chaque variante : D(z) = {a : valeur de delta_a != valeur de f nulle}, toutes les f pour
# n <= 3 aux points explicites, max |D| exhaustif (n = 1, 2) et jeux exacts (q = 1, 2).
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from fractions import Fraction
from commun import temoins, SA
import jeux


class InstVals(jeux.Instance):
    """Instance de jeu définie directement par les vecteurs de valeurs (f nulle, delta_0, ...)."""
    def __init__(self, N, vecteurs):
        self.N = N
        parts = set(); Ds = set()
        for vals in vecteurs:
            lab = {}
            parts.add(tuple(lab.setdefault(v, len(lab)) for v in vals))
            Ds.add(frozenset(a for a in range(N) if vals[1 + a] != vals[0]))
        self.parts = sorted(parts)
        self.Dsets = sorted(Ds, key=lambda d: (len(d), sorted(d)))
        self.tout = (1 << (N + 1)) - 1


def gen(add, mul, zero, one, n, z):
    """u_a, H (couples ordonnés) avec des opérations quelconques."""
    us = []
    for a in product((0, 1), repeat=n):
        v = one
        for i in range(n):
            v = mul(v, z[2 * i + a[i]])
        us.append(v)
    H = zero
    for a in range(len(us)):
        for b in range(len(us)):
            if a != b:
                H = add(H, mul(us[a], us[b]))
    return us, H


def variante(nom, add, mul, zero, one, n, z, f):
    us, H = gen(add, mul, zero, one, n, z)
    if nom == "masque":
        v = H
        for a, u in enumerate(us):
            if f[a]: v = add(v, mul(u, u))
    elif nom == "sans masque":
        v = zero
        for a, u in enumerate(us):
            if f[a]: v = add(v, u)
    elif nom == "sans carrés":
        v = H
        for a, u in enumerate(us):
            if f[a]: v = add(v, u)
    return v


def vecteur(nom, add, mul, zero, one, n, z):
    N = 2 ** n
    f0 = (0,) * N
    return [variante(nom, add, mul, zero, one, n, z, f0)] + \
        [variante(nom, add, mul, zero, one, n, z, tuple(1 if b == a else 0 for b in range(N))) for a in range(N)]


t0 = time.time()
print("== (1) sans masque et (2) sans carrés, six témoins ==")
for S in temoins():
    add = lambda x, y, S=S: S.A[x][y]; mul = lambda x, y, S=S: S.M[x][y]
    for nom in ("masque", "sans masque", "sans carrés"):
        ligne = "%-7s %-12s" % (S.nom, nom)
        for n in (1, 2):
            N = 2 ** n
            vecs = [vecteur(nom, add, mul, S.z, S.u, n, z) for z in product(range(S.k), repeat=2 * n)]
            inst = InstVals(N, vecs)
            mx = max(len(d) for d in inst.Dsets)
            d1, _ = inst.valeur("dec", 1); d2, _ = inst.valeur("dec", 2)
            r1, _ = inst.valeur("res", 1)
            ligne += " | n=%d max|D|=%d dec q=1,2 : %s, %s ; res q=1 : %s" % (n, mx, d1, d2, r1)
        print(ligne)
    # point « tous les rails à 1 », sans masque, toutes les f, n <= 3
    for n in (1, 2, 3):
        N = 2 ** n
        z = (S.u,) * (2 * n)
        ok = all((variante("sans masque", add, mul, S.z, S.u, n, z, f) != S.z) == any(f)
                 for f in product((0, 1), repeat=N))
        vals = {}
        for f in product((0, 1), repeat=N):
            vals.setdefault(variante("sans masque", add, mul, S.z, S.u, n, z, f), []).append(f)
        print("   %s sans masque, rails à 1, n=%d : valeur != 0 ssi f != 0 pour les %d f : %s ; valeurs distinctes : %d"
              % (S.nom, n, 2 ** N, ok, len(vals)))

print("== (2) sans carrés dans Z_max ==")
NEG = float("-inf")
addz = max
mulz = lambda x, y: NEG if NEG in (x, y) else x + y
for n in (1, 2, 3):
    N = 2 ** n; K = 2 ** (n + 1)
    z = []
    for i in range(n):
        z += [-K, -K + 2 ** i]
    z = tuple(z)
    vals = {}
    for f in product((0, 1), repeat=N):
        vals.setdefault(variante("sans carrés", addz, mulz, NEG, 0, n, z, f), []).append(f)
    v = vecteur("sans carrés", addz, mulz, NEG, 0, n, z)
    vm = vecteur("masque", addz, mulz, NEG, 0, n, z)
    D2 = [a for a in range(N) if v[1 + a] != v[0]]
    Dm = [a for a in range(N) if vm[1 + a] != vm[0]]
    inst = InstVals(N, [v])
    print("  n=%d point %s : |D sans carrés| = %d, valeurs des delta_a distinctes et != H : %s ; "
          "décision q=1 : %s ; restitution q=1 : %s ; |D avec carrés| au même point = %d ; "
          "nombre de valeurs prises sur les %d f : %d" % (
              n, z, len(D2), len(set(v)) == N + 1, inst.valeur("dec", 1)[0], inst.valeur("res", 1)[0],
              len(Dm), 2 ** N, len(vals)))
    zm1 = (-1,) * (2 * n)
    v1 = vecteur("sans carrés", addz, mulz, NEG, 0, n, zm1)
    print("        rails tous à -1 : |D sans carrés| = %d" % sum(1 for a in range(N) if v1[1 + a] != v1[0]))
# boîte {-inf,-2..2} : max |D| avec et sans carrés, n = 1, 2
box = [NEG, -2, -1, 0, 1, 2]
for n in (1, 2):
    for nom in ("masque", "sans carrés"):
        mx = 0
        for z in product(box, repeat=2 * n):
            v = vecteur(nom, addz, mulz, NEG, 0, n, z)
            mx = max(mx, sum(1 for a in range(2 ** n) if v[1 + a] != v[0]))
        print("  boîte {-inf,-2..2}, n=%d, %-11s : max |D| = %d" % (n, nom, mx))

print("== (3) addition non idempotente ==")
# Z : Z_{i,0} = 1, Z_{i,1} = 2^(2^(i-1)) : u_a^2 = 4^{int(a)}, f^ - H = somme f(a) 4^{int(a)}
for n in (1, 2, 3):
    N = 2 ** n
    z = []
    for i in range(n):
        z += [1, 2 ** (2 ** i)]
    vals = {}
    for f in product((0, 1), repeat=N):
        vals.setdefault(variante("masque", lambda x, y: x + y, lambda x, y: x * y, 0, 1, n, z, f), []).append(f)
    print("  Z, n=%d, point %s : f -> f^(z) injective sur les %d f : %s" % (n, tuple(z), 2 ** N, len(vals) == 2 ** N))
# F2 : tous les rails à 1 : f^ = H + |f| mod 2
for n in (1, 2, 3):
    N = 2 ** n
    ok = True
    for f in product((0, 1), repeat=N):
        v = variante("masque", lambda x, y: (x + y) % 2, lambda x, y: x * y, 0, 1, n, (1,) * (2 * n), f)
        H = (N * (N - 1)) % 2
        ok &= v == (H + sum(f)) % 2
    print("  F2, n=%d, rails à 1 : f^ = H + |f| mod 2 pour les %d f : %s (sépare f nulle de chaque delta_a)" % (n, 2 ** N, ok))
for nomS, add, mul, el in (("F2", lambda x, y: (x + y) % 2, lambda x, y: x * y, [0, 1]),
                           ("F3", lambda x, y: (x + y) % 3, lambda x, y: x * y % 3, [0, 1, 2]),
                           ("N tronqué à 2", lambda x, y: min(x + y, 2), lambda x, y: min(x * y, 2), [0, 1, 2])):
    ligne = "  %-14s" % nomS
    for n in (1, 2):
        N = 2 ** n
        vecs = [vecteur("masque", add, mul, 0, 1, n, z) for z in product(el, repeat=2 * n)]
        inst = InstVals(N, vecs)
        mx = max(len(d) for d in inst.Dsets)
        ds = [inst.valeur("dec", q)[0] for q in (1, 2)]
        ligne += " | n=%d max|D|=%d dec q=1,2 : %s, %s" % (n, mx, ds[0], ds[1])
    print(ligne)
print("durée %.1f s" % (time.time() - t0))
