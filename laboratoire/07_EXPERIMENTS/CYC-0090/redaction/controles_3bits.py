"""CYC-0090, rédaction : lemme de contraction, contractions utilisées, certificats « rang > 3 » à trois bits.

Sans aucune symétrie : chaque terme sert de premier terme g1.
Sorties : sortie_controles_3bits.txt.
"""
import random
import time

from termes import termes, vers_mod, vers_gauss, P
from rang import fabrique_cle, terme_vers_G, resoudre_exact, G
from elementaire import est_multiple_de_terme

random.seed(20261207)

# ---------------------------------------------------------------- 0. le test d'élémentarité contre l'énumération
def controle_test_elementaire():
    for n in range(1, 5):
        T = termes(n)
        Tset = set(T)
        TR = set(termes(n, reel=True))
        assert all(est_multiple_de_terme(vers_gauss(t)) for t in T)
        # multiples par un scalaire
        assert all(est_multiple_de_terme([(2 * a - 3 * b, 3 * a + 2 * b) for a, b in vers_gauss(t)]) for t in T[:200])
        # vecteurs aléatoires à valeurs dans {0, +-1, +-i} : accepté ssi le normalisé est dans T
        acc = rej = 0
        for _ in range(20000 if n == 4 else 5000):
            e = [random.choice([None, 0, 1, 2, 3]) for _ in range(2 ** n)]
            if all(x is None for x in e):
                continue
            nz = next(x for x in e if x is not None)
            norm = tuple(None if x is None else (x - nz) % 4 for x in e)
            attendu = norm in Tset
            obtenu = est_multiple_de_terme(vers_gauss(e))
            assert attendu == obtenu, (n, e)
            acc += obtenu
            rej += not obtenu
        # version réelle
        assert all(est_multiple_de_terme(vers_gauss(t), reel=True) == (t in TR) for t in T)
        print(f"test d'élémentarité, n={n} : accepte les {len(T)} termes ; aléatoires : {acc} acceptés, {rej} rejetés,"
              f" tous conformes à l'énumération ; version réelle conforme sur les {len(T)} termes")


# ---------------------------------------------------------------- 1. lemme de contraction, exhaustif pour n+1 -> n
W6 = [((1, 0), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (1, 0)), ((1, 0), (-1, 0)), ((1, 0), (0, 1)), ((1, 0), (0, -1))]


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def controle_lemme_contraction():
    for n in range(1, 4):
        Tn = set(termes(n))
        Tn_r = set(termes(n, reel=True))
        nb = nuls = 0
        for t in termes(n + 1):
            vg = vers_gauss(t)
            reel_t = all(e in (None, 0, 2) for e in t)
            for pos in range(n + 1):
                for w0, w1 in W6:
                    h = []
                    for z in range(2 ** n):
                        bas = z & ((1 << pos) - 1)
                        haut = (z >> pos) << (pos + 1)
                        z0 = haut | bas
                        z1 = z0 | (1 << pos)
                        a = gmul(w0, vg[z0])
                        b = gmul(w1, vg[z1])
                        h.append((a[0] + b[0], a[1] + b[1]))
                    nb += 1
                    if all(x == (0, 0) for x in h):
                        nuls += 1
                        continue
                    assert est_multiple_de_terme(h), (n, t, pos, w0, w1)
                    if reel_t and w1[1] == 0:
                        assert est_multiple_de_terme(h, reel=True)
        print(f"lemme de contraction F_2^{n + 1} -> F_2^{n} : {nb} contractions (tout terme, toute variable, 6 vecteurs),"
              f" {nuls} nulles, toutes les autres multiples d'un terme (réel si terme et vecteur réels)")


# ---------------------------------------------------------------- 2. les contractions
def C(k, z):
    return 0 if z == 0 else 1


def contraction_C3C3():
    """C3 (x) C3 sur 6 bits (x = bits 0-2, y = bits 3-5) ; s = 1[x3 = 0] ; somme sur y2, y3.
    Résultat sur (x1, x2, y1) = bits (0, 1, 2)."""
    out = [0] * 8
    for z in range(64):
        x = z & 7
        y = z >> 3
        if (x >> 2) & 1:      # x3 = 1 : s = 0
            continue
        u = (x & 3) | ((y & 1) << 2)
        out[u] += C(3, x) * C(3, y)
    return out


def contraction_C2C3():
    """C2 (x) C3 sur 5 bits (x = bits 0-1, y = bits 2-4) ; somme sur y2, y3."""
    out = [0] * 8
    for z in range(32):
        x = z & 3
        y = z >> 2
        out[x | ((y & 1) << 2)] += C(2, x) * C(3, y)
    return out


def contraction_C2_3():
    """C2^{(x)3} sur 6 bits, blocs (0,1), (2,3), (4,5) ; somme sur la seconde variable de chaque bloc."""
    out = [0] * 8
    for z in range(64):
        blocs = [(z >> (2 * b)) & 3 for b in range(3)]
        u = sum((blocs[b] & 1) << b for b in range(3))
        out[u] += C(2, blocs[0]) * C(2, blocs[1]) * C(2, blocs[2])
    return out


def contraction_C3_3():
    """C3^{(x)3} sur 9 bits, blocs (0,1,2), (3,4,5), (6,7,8) ;
    s = 1[x3 = 0] 1[y3 = 0] ; somme sur x2, y2, z2, z3. Résultat sur (x1, y1, z1)."""
    out = [0] * 8
    for z in range(512):
        x, y, w = z & 7, (z >> 3) & 7, z >> 6
        if (x >> 2) & 1 or (y >> 2) & 1:
            continue
        out[(x & 1) | ((y & 1) << 1) | ((w & 1) << 2)] += C(3, x) * C(3, y) * C(3, w)
    return out


def contraction_C2C2_somme():
    """C2 (x) C2 sur 4 bits, somme sur y2 : C2 (x) (1, 2), témoin positif de rang 3."""
    out = [0] * 8
    for z in range(16):
        x, y = z & 3, z >> 2
        out[x | ((y & 1) << 2)] += C(2, x) * C(2, y)
    return out


# ---------------------------------------------------------------- 3. test « rang <= 3 » exhaustif
def ecritures_3(cible, T, TM):
    """Toutes les écritures de cible par <= 3 termes (sans symétrie). Renvoie (r1, paires, triplets)."""
    r1 = [j for j, t in enumerate(TM) if fabrique_cle([t])(cible) is None]
    paires = set()
    triplets = set()
    for i1, g1 in enumerate(TM):
        cle1 = fabrique_cle([cible, g1])
        cle2 = fabrique_cle([g1])
        classes = {}
        for j, t in enumerate(TM):
            k = cle1(t)
            if k is None:
                if cle2(t) is not None:
                    paires.add(frozenset((i1, j)))
                continue
            classes.setdefault(k, []).append(j)
        for membres in classes.values():
            if len(membres) < 2:
                continue
            sous = {}
            for j in membres:
                sous.setdefault(cle2(TM[j]), []).append(j)
            if len(sous) >= 2:
                g = list(sous.values())
                for a in range(len(g)):
                    for b in range(a + 1, len(g)):
                        for j in g[a]:
                            for jp in g[b]:
                                triplets.add(frozenset((i1, j, jp)))
    return r1, paires, triplets


def certifie(nom, cible, T, TM, attendu_rang_ge4=True):
    t0 = time.time()
    r1, paires, triplets = ecritures_3(cible, T, TM)
    # contrôle exact des écritures trouvées
    cG = [G(v) for v in cible]
    ok3 = 0
    for tr in triplets:
        c = resoudre_exact(cG, [terme_vers_G(T[j]) for j in sorted(tr)])
        assert c is not None
        ok3 += 1
    print(f"{nom} : cible {cible} ; rang 1 : {len(r1)} ; écritures à 2 termes : {len(paires)} ;"
          f" écritures à 3 termes (vérifiées en exact) : {ok3} ; {time.time() - t0:.1f} s")
    if attendu_rang_ge4:
        print(f"   => rang > 3 : {not r1 and not paires and not triplets}")
    return r1, paires, triplets


def main():
    controle_test_elementaire()
    controle_lemme_contraction()
    T = termes(3)
    TM = [vers_mod(t) for t in T]
    print(f"termes à trois bits : {len(T)}")
    psiA = contraction_C3C3()
    psiA2 = contraction_C2C3()
    attendu = [C(2, u & 3) * (3 if (u >> 2) == 0 else 4) for u in range(8)]
    print(f"contraction de C3 (x) C3 par 1[x3=0], somme sur y2, y3 : {psiA} ; égale à C2 (x) (3,4) : {psiA == attendu} ;"
          f" égale à la contraction de C2 (x) C3 : {psiA == psiA2}")
    phi3 = contraction_C2_3()
    att = [1] * 8
    for u in range(8):
        for b in range(3):
            att[u] *= 2 if (u >> b) & 1 else 1
    print(f"contraction de C2^(x)3 (somme de la seconde variable de chaque bloc) : {phi3} ; égale à (1,2)^(x)3 : {phi3 == att}")
    psi33 = contraction_C3_3()
    att33 = [(2 if u & 1 else 1) * (2 if (u >> 1) & 1 else 1) * (4 if (u >> 2) & 1 else 3) for u in range(8)]
    print(f"contraction de C3^(x)3 (1[x3=0] 1[y3=0], somme sur x2, y2, z2, z3) : {psi33} ;"
          f" égale à (1,2) (x) (1,2) (x) (3,4) : {psi33 == att33}")
    print()
    certifie("C2 (x) (3,4)", psiA, T, TM)
    certifie("(1,2)^(x)3", phi3, T, TM)
    certifie("(1,2) (x) (1,2) (x) (3,4)", psi33, T, TM)
    print("témoins positifs :")
    certifie("C2 (x) (1,2) [contraction de C2 (x) C2, rang 3 attendu]", contraction_C2C2_somme(), T, TM, False)
    certifie("C2 (x) (3,-1) [rang 3 attendu d'après A]", [C(2, u & 3) * (3 if (u >> 2) == 0 else -1) for u in range(8)], T, TM, False)
    # écritures plantées : 6 sommes aléatoires de 3 termes à coefficients entiers de Gauss
    for k in range(6):
        js = random.sample(range(len(T)), 3)
        cs = [(random.randint(1, 3), random.randint(-2, 2)) for _ in range(3)]
        vec = [0] * 8
        for j, (a, b) in zip(js, cs):
            for z, e in enumerate(T[j]):
                if e is not None:
                    vec[z] = (vec[z] + (a + b * __import__('termes').I_MOD) * __import__('termes').UNITE_MOD[e]) % P
        # on passe directement le vecteur modulo P ; on ne revérifie pas en exact ici
        r1, paires, triplets = ecritures_3(vec, T, TM)
        trouve = frozenset(js) in triplets or any(frozenset(p) <= frozenset(js) for p in paires) or bool(r1)
        print(f"   écriture plantée {k} (termes {sorted(js)}) retrouvée : {trouve}")


if __name__ == "__main__":
    main()
