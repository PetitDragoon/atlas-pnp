"""CYC-0090, rédaction : classification exhaustive des écritures à 2 et 3 termes de F = C_2 (x) C_2.

Sans aucune symétrie. Réduction employée, et pourquoi elle ne perd rien :
toute écriture F = c1 g1 + c2 g2 + c3 g3 contient un terme non nul au point p0 = (x, y) = ((1,0), (1,0)),
puisque F(p0) = 1 != 0. On prend donc g1 parmi les termes non nuls en p0 (25 245 termes),
et g2, g3 parmi les 36 720 termes.

Test (lemme « des collisions », démontré dans la démonstration) :
- si F = c1 g1 + c2 g2 + c3 g3 est une écriture à 3 termes et que F n'a pas d'écriture à 2 termes,
  alors les images de g2 et g3 dans C^16 / vect(F, g1) sont non nulles et proportionnelles (clé1 égale),
  et non proportionnelles dans C^16 / vect(g1) (clé2 différente) ;
- réciproquement, si j et j' ont même clé1 (non nulle) et des clés2 différentes, alors F est dans vect(g1, j, j').
Toutes les clés sont calculées modulo P ; la borne de Hadamard (mineurs d'ordre <= 4 de colonnes de normes
3, 4, 4, 4 : |m|^2 <= 192^2 < P) rend ces décisions exactes. Chaque écriture est revérifiée en exact.

Coordonnées : x = (bit0, bit1), y = (bit2, bit3).
"""
import sys
import time
from multiprocessing import Pool

from termes import termes, vers_mod
from rang import fabrique_cle, terme_vers_G, resoudre_exact, G

N = 16


def F_val(z):
    x = z & 3
    y = (z >> 2) & 3
    return 1 if (x != 0 and y != 0) else 0


F = [F_val(z) for z in range(N)]
P0 = 1 | (1 << 2)  # x = (1,0), y = (1,0)

_T = None
_TM = None


def init():
    global _T, _TM
    _T = termes(4)
    _TM = [vers_mod(t) for t in _T]


def traite(indices):
    paires = []       # écritures à 2 termes : (g1, j)
    triplets = set()  # écritures à 3 termes : frozenset d'indices
    for i1 in indices:
        g1 = _TM[i1]
        cle1 = fabrique_cle([F, g1])
        cle2 = fabrique_cle([g1])
        classes = {}
        for j, t in enumerate(_TM):
            k = cle1(t)
            if k is None:
                if cle2(t) is not None:   # t dans vect(F, g1) mais pas dans vect(g1) : F dans vect(g1, t)
                    paires.append((i1, j))
                continue
            classes.setdefault(k, []).append(j)
        for k, membres in classes.items():
            if len(membres) < 2:
                continue
            sous = {}
            for j in membres:
                sous.setdefault(cle2(_TM[j]), []).append(j)
            if len(sous) < 2:
                continue
            groupes = list(sous.values())
            for a in range(len(groupes)):
                for b in range(a + 1, len(groupes)):
                    for j in groupes[a]:
                        for jp in groupes[b]:
                            triplets.add(frozenset((i1, j, jp)))
    return paires, triplets


def _traite_et_sauve(args):
    k, indices = args
    import json, os
    p, tr = traite(indices)
    chemin = os.path.join(DOSSIER_BLOCS, f"bloc_{k:03d}.json")
    with open(chemin + ".tmp", "w") as fh:
        json.dump({"indices": indices, "paires": p, "triplets": sorted(sorted(x) for x in tr)}, fh)
    os.replace(chemin + ".tmp", chemin)
    return k


DOSSIER_BLOCS = "classif_blocs"
NB_BLOCS = 200


def main():
    import json, os
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t0 = time.time()
    init()
    T, TM = _T, _TM
    S = [i for i, t in enumerate(T) if t[P0] is not None]
    print(f"termes sur 4 bits : {len(T)} ; termes non nuls en p0 : {len(S)}")
    print(f"F = C2 (x) C2, valeurs : {F}")
    os.makedirs(DOSSIER_BLOCS, exist_ok=True)
    blocs = [S[k::NB_BLOCS] for k in range(NB_BLOCS)]
    a_faire = [(k, b) for k, b in enumerate(blocs)
               if not os.path.exists(os.path.join(DOSSIER_BLOCS, f"bloc_{k:03d}.json"))]
    print(f"blocs : {NB_BLOCS} ; déjà faits (reprise) : {NB_BLOCS - len(a_faire)}", flush=True)
    if a_faire:
        with Pool(nproc, initializer=init) as pool:
            for n_fait, k in enumerate(pool.imap_unordered(_traite_et_sauve, a_faire), 1):
                if n_fait % 20 == 0:
                    print(f"  {n_fait}/{len(a_faire)} blocs, {time.time() - t0:.0f} s", flush=True)
    paires, triplets, couverts = [], set(), []
    for k in range(NB_BLOCS):
        with open(os.path.join(DOSSIER_BLOCS, f"bloc_{k:03d}.json")) as fh:
            d = json.load(fh)
        assert d["indices"] == blocs[k]
        couverts += d["indices"]
        paires += [tuple(x) for x in d["paires"]]
        triplets |= {frozenset(x) for x in d["triplets"]}
    print(f"premiers termes traités : {len(couverts)} ; égal à S : {sorted(couverts) == S}")
    print(f"écritures à 2 termes (paires g1, j) : {len(paires)}")
    print(f"triplets candidats à 3 termes : {len(triplets)}")
    FG = [G(v) for v in F]
    ecritures = []
    for tr in sorted(sorted(x) for x in triplets):
        vecs = [terme_vers_G(T[j]) for j in tr]
        c = resoudre_exact(FG, vecs)
        assert c is not None and c != "lie", (tr, c)
        assert all(not x.iszero() for x in c)
        # écriture comme ensemble de fonctions c_j g_j
        fonctions = frozenset(tuple(cj * v for v in vec) for cj, vec in zip(c, vecs))
        ecritures.append((tr, c, fonctions))
    distinctes = {e[2] for e in ecritures}
    print(f"écritures à 3 termes vérifiées en exact : {len(ecritures)} triplets, {len(distinctes)} écritures distinctes")
    for tr, c, fon in ecritures:
        print(f"--- triplet {tr}")
        for cj, j in zip(c, tr):
            print(f"   coefficient {cj}   terme {T[j]}")
    # comparaison avec K1 et K2
    d = [1, 0, 0, 0]
    v = [-1, 1, 1, 1]
    un = [1, 1, 1, 1]

    def prod(a, b, s):
        return tuple(G(s) * G(a[z & 3] * b[(z >> 2) & 3]) for z in range(N))
    K1 = frozenset([prod(d, d, -1), prod(un, un, Fraction_half()), prod(v, v, Fraction_half())])
    K2 = frozenset([prod(d, d, 1), prod(v, un, Fraction_half()), prod(un, v, Fraction_half())])
    print(f"ensemble des écritures = {{K1, K2}} : {distinctes == {K1, K2}}")
    print(f"durée totale {time.time() - t0:.0f} s")


def Fraction_half():
    from fractions import Fraction
    return Fraction(1, 2)


if __name__ == "__main__":
    main()
