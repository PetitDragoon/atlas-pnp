"""CYC-0090, contradicteur, contrôle 4 : retraits d'hypothèses sur 2 + 2 bits.

(a) Termes restreints aux indicatrices de sous-espaces affines (sans phase), coefficients complexes :
    écritures à <= 3 termes de C2 (x) C2 (les 307 indicatrices), toutes trouvées par collisions.
(b) C_k remplacé par a - delta : classification, par la méthode du contrôle 2 (représentants d'orbites
    sous G d'ordre 72, qui fixe aussi (a - d) (x) (a - d)), des écritures à 2 et 3 termes de
    (a - d) (x) (a - d) sur V2 x V2, pour quelques valeurs de a (cible multipliée par q^2 si a = p/q).
"""
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

from outils_c import termes_param, mod, ecritures_courtes, exact, resout, P2, I2
from c2_classification_orbites import PERMS, agit, norm, cle_tri, N

_T = _TM = _FM = None


def init(fm):
    global _T, _TM, _FM
    _T = termes_param(4)
    _TM = [mod(t) for t in _T]
    _FM = fm


def travail(indices):
    r1, deux, trois = ecritures_courtes(_FM, _TM, premiers=indices)
    return len(r1), [sorted(x) for x in deux], [sorted(x) for x in trois]


def partie_a():
    T = termes_param(4)
    ind = [t for t in T if all(e in (None, 0) for e in t)]
    TM = [mod(t) for t in ind]
    F = [1 if (z & 3) and (z >> 2) else 0 for z in range(N)]
    r1, deux, trois = ecritures_courtes([x % P2 for x in F], TM)
    print(f"(a) indicatrices affines : {len(ind)} ; C2 (x) C2 : rang 1 : {len(r1)} ; 2 termes : {len(deux)} ;"
          f" 3 termes : {len(trois)}  => rang en indicatrices > 3 : {not (r1 or deux or trois)}"
          f" (et <= 4 par inclusion-exclusion)")


def classe(nom, cible, nproc):
    """cible : liste de (re, im) entiers sur 16 points, invariante par G."""
    t0 = time.time()
    T = termes_param(4)
    index = {t: i for i, t in enumerate(T)}
    for p in PERMS:
        assert all(cible[p[z]] == cible[z] for z in range(N))
    norme2 = sum(a * a + b * b for a, b in cible)
    assert norme2 * 16 ** 3 < P2, "borne de Hadamard"
    reps, vu = [], set()
    for t in T:
        if t in vu:
            continue
        orb = {norm(agit(p, t)) for p in PERMS}
        vu |= orb
        reps.append(index[min(orb, key=cle_tri)])
    fm = [(a + b * I2) % P2 for a, b in cible]
    blocs = [reps[k::40] for k in range(40)]
    r1t, deux, trois = 0, set(), set()
    with Pool(nproc, initializer=init, initargs=(fm,)) as pool:
        for n1, d, tr in pool.imap_unordered(travail, blocs):
            r1t += n1
            deux |= {frozenset(x) for x in d}
            trois |= {frozenset(x) for x in tr}
    ce = [(Fraction(a), Fraction(b)) for a, b in cible]
    ecr = set()
    for tr in trois:
        js = sorted(tr)
        c = resout(ce, [exact(T[j]) for j in js])
        assert isinstance(c, list)
        ecr.add(frozenset((j, c[k]) for k, j in enumerate(js)))

    def image(p, w):
        out = []
        for j, c in w:
            v = agit(p, T[j])
            z0 = next(z for z in range(N) if v[z] is not None)
            u = [(1, 0), (0, 1), (-1, 0), (0, -1)][v[z0]]
            out.append((index[norm(v)], (c[0] * u[0] - c[1] * u[1], c[0] * u[1] + c[1] * u[0])))
        return frozenset(out)
    ferme = {image(p, w) for w in ecr for p in PERMS}
    print(f"(b) {nom} : rang 1 : {r1t > 0} ; écritures à 2 termes : {len(deux)} ;"
          f" écritures à 3 termes (après fermeture par G) : {len(ferme) if not deux else 'liste non complète'} ; {time.time()-t0:.0f} s")
    if not deux:
        for w in sorted(ferme, key=lambda w: sorted(w)):
            print("     " + " ; ".join(f"({c[0]}{'+' + str(c[1]) + 'i' if c[1] else ''}) x {T[j]}" for j, c in sorted(w)))
    sys.stdout.flush()


def cible_a(p, q, im=None):
    """q (p/q - d) sur V2, tensorisé : valeurs entières de Gauss."""
    if im is None:
        amd = [(p - q, 0), (p, 0), (p, 0), (p, 0)]
    else:
        amd = [(im[0] - 1, im[1]), im, im, im]
    out = []
    for z in range(N):
        x, y = amd[z & 3], amd[z >> 2]
        out.append((x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]))
    return out


if __name__ == "__main__":
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    partie_a()
    classe("a = 1 (témoin : K1, K2 attendus)", cible_a(1, 1), nproc)
    for nom, args in [("a = 2", (2, 1)), ("a = -1", (-1, 1)), ("a = 1/3", (1, 3)), ("a = 3", (3, 1)),
                      ("a = i", (None, None, (0, 1)))]:
        classe(nom, cible_a(*args), nproc)
