"""CYC-0090, contradicteur, contrôle 2 : classification des écritures à 2 et 3 termes de F = C2 (x) C2,
refaite par une autre réduction que celle du rédacteur.

Réduction : le groupe G (ordre 72) engendré par (x, y) -> (Mx, Ny), M, N dans GL(2,2), et l'échange
des blocs. G fixe F et envoie termes sur termes (lemme 1.2 (a)). Toute écriture W contient au moins un
terme g ; un sigma de G envoie g sur le représentant de son orbite, et sigma(W) est une écriture qui
contient ce représentant. On prend donc g1 parmi les représentants d'orbites de TOUS les termes
(et non parmi les termes non nuls en un point), on collecte les écritures, puis on referme par G.
Clés modulo P2 = 998 244 353 (autre premier), revérification exacte dans Q(i).
Coordonnées : x = bits 0-1, y = bits 2-3.
"""
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

from outils_c import termes_param, mod, ecritures_courtes, exact, resout, P2

N = 16
F = [1 if (z & 3) and (z >> 2) else 0 for z in range(N)]
GL = []
for a in range(1, 4):
    for b in range(1, 4):
        if a != b:  # images de e1 et e2, distinctes et non nulles : base de F_2^2
            GL.append((a, b))


def appl(Mab, x):
    a, b = Mab
    return (a if x & 1 else 0) ^ (b if x & 2 else 0)


PERMS = []
for M in GL:
    for Nn in GL:
        for ech in (0, 1):
            p = []
            for z in range(N):
                x, y = z & 3, z >> 2
                x2, y2 = appl(M, x), appl(Nn, y)
                if ech:
                    x2, y2 = y2, x2
                p.append(x2 | (y2 << 2))
            PERMS.append(p)
assert len(PERMS) == 72 and len({tuple(p) for p in PERMS}) == 72


def agit(p, vals):
    """(sigma . t)(p(z)) = t(z)."""
    out = [None] * N
    for z in range(N):
        out[p[z]] = vals[z]
    return out


def cle_tri(t):
    return tuple(-1 if e is None else e for e in t)


def norm(vals):
    z0 = next(z for z in range(N) if vals[z] is not None)
    e0 = vals[z0]
    return tuple(None if e is None else (e - e0) % 4 for e in vals)


_T = _TM = _FM = None


def init():
    global _T, _TM, _FM
    _T = termes_param(4)
    _TM = [mod(t) for t in _T]
    _FM = [x % P2 for x in F]


def travail(indices):
    r1, deux, trois = ecritures_courtes(_FM, _TM, premiers=indices)
    return len(r1), [sorted(x) for x in deux], [sorted(x) for x in trois]


def main():
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    t0 = time.time()
    init()
    T = _T
    index = {t: i for i, t in enumerate(T)}
    assert all(F[p[z]] == F[z] for p in PERMS for z in range(N))
    # orbites
    reps, vu = [], set()
    for t in T:
        if t in vu:
            continue
        orb = {norm(agit(p, t)) for p in PERMS}
        assert orb <= set(index)
        vu |= orb
        reps.append(index[min(orb, key=cle_tri)])
    print(f"termes : {len(T)} ; orbites sous G (ordre 72) : {len(reps)} ; couverture : {len(vu) == len(T)}", flush=True)
    blocs = [reps[k::60] for k in range(60)]
    deux, trois = set(), set()
    with Pool(nproc, initializer=init) as pool:
        for k, (n1, d, tr) in enumerate(pool.imap_unordered(travail, blocs), 1):
            assert n1 == 0
            deux |= {frozenset(x) for x in d}
            trois |= {frozenset(x) for x in tr}
            if k % 10 == 0:
                print(f"  {k}/60 blocs, {time.time()-t0:.0f} s", flush=True)
    print(f"rang 1 : 0 ; écritures à 2 termes : {len(deux)} ; triplets trouvés (représentant en g1) : {len(trois)}")
    Fe = [(Fraction(x), Fraction(0)) for x in F]
    ecr = set()
    for tr in trois:
        js = sorted(tr)
        c = resout(Fe, [exact(T[j]) for j in js])
        assert isinstance(c, list) and all(x != (0, 0) for x in c)
        ecr.add(frozenset((j, c[k]) for k, j in enumerate(js)))
    # fermeture par G : une écriture = ensemble de (indice du terme normalisé, coefficient)
    def image(p, w):
        out = []
        for j, c in w:
            v = agit(p, T[j])
            z0 = next(z for z in range(N) if v[z] is not None)
            e0 = v[z0]
            # sigma(c g) = c * i^{e0} * terme normalisé
            u = [(1, 0), (0, 1), (-1, 0), (0, -1)][e0]
            c2 = (c[0] * u[0] - c[1] * u[1], c[0] * u[1] + c[1] * u[0])
            out.append((index[norm(v)], c2))
        return frozenset(out)
    ferme = set()
    for w in ecr:
        for p in PERMS:
            ferme.add(image(p, w))
    print(f"écritures distinctes trouvées : {len(ecr)} ; après fermeture par G : {len(ferme)}")
    for w in sorted(ferme, key=lambda w: sorted(w)):
        for j, c in sorted(w):
            print(f"   coeff {c[0]}{'+' + str(c[1]) + 'i' if c[1] else ''}  terme {T[j]}")
        print("   --")
    # comparaison avec K1, K2
    d = [0, None, None, None]
    un = [0, 0, 0, 0]
    v = [2, 0, 0, 0]  # v(0) = -1 : exposant 2

    def tens(a, b):
        vals = [None if (a[z & 3] is None or b[z >> 2] is None) else (a[z & 3] + b[z >> 2]) % 4 for z in range(N)]
        z0 = next(z for z in range(N) if vals[z] is not None)
        e0 = vals[z0]
        return index[norm(vals)], e0
    def ecr_de(liste):
        out = []
        for (a, b, coef) in liste:
            j, e0 = tens(a, b)
            u = [(1, 0), (0, 1), (-1, 0), (0, -1)][e0]
            out.append((j, (Fraction(coef) * u[0], Fraction(coef) * u[1])))
        return frozenset(out)
    K1 = ecr_de([(d, d, -1), (un, un, Fraction(1, 2)), (v, v, Fraction(1, 2))])
    K2 = ecr_de([(d, d, 1), (v, un, Fraction(1, 2)), (un, v, Fraction(1, 2))])
    print(f"ensemble des écritures = {{K1, K2}} : {ferme == {K1, K2}} ; durée {time.time()-t0:.0f} s")


if __name__ == "__main__":
    main()
