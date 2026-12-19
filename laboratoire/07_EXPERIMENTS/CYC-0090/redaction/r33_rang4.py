"""CYC-0090, rédaction : certificat « rang > 4 » de Psi = (1,2) (x) (1,2) (x) (3,4) sur trois bits.

Psi est une contraction de C3^{(x)3} (controles_3bits.py) ; donc R(3,3) >= R(Psi) >= 5 si le certificat passe.
Réécriture indépendante du certificat de l'explorateur A, sans symétrie.

Méthode. Le rang de Psi est > 3 (controles_3bits.py). Une écriture minimale à 4 termes g1..g4 a des termes
linéairement indépendants. Pour toute paire {g1, g2} de ses termes, les images de g3, g4 dans
C^8 / vect(Psi, g1, g2) sont non nulles et proportionnelles (clé1 égale), et non proportionnelles dans
C^8 / vect(g1, g2) (clé2 différente). Réciproquement, deux termes j, j' de même clé1 non nulle et de clés2
différentes donnent Psi dans vect(g1, g2, j, j'). On parcourt toutes les paires non ordonnées {g1, g2}
des 1 080 termes, et tous les termes j. Décisions modulo P exactes par la borne de Hadamard
(mineurs d'ordre <= 5, colonnes de normes 25, sqrt8 x 4 : |m|^2 <= 1600^2 < P).

Usage : python3 -B r33_rang4.py [nproc]           certificat complet
        python3 -B r33_rang4.py controle            témoins positifs
"""
import random
import sys
import time
from multiprocessing import Pool

from termes import termes, vers_mod, P, I_MOD, UNITE_MOD
from rang import fabrique_cle, rref_mod

PSI = [3, 6, 6, 12, 4, 8, 8, 16]
_TM = None


def init():
    global _TM
    _TM = [vers_mod(t) for t in termes(3)]


def cherche(cible, paires):
    """Renvoie (nb_pairs_liees, ecritures_3, ecritures_4) pour les paires {i1, i2} données."""
    liees = []
    e3 = []
    e4 = []
    TM = _TM
    for i1, i2 in paires:
        try:
            cle1 = fabrique_cle([cible, TM[i1], TM[i2]])
        except ValueError:
            liees.append((i1, i2))  # cible dans vect(g1, g2)
            continue
        cle2 = fabrique_cle([TM[i1], TM[i2]])
        classes = {}
        for j, t in enumerate(TM):
            k = cle1(t)
            if k is None:
                if cle2(t) is not None:
                    e3.append((i1, i2, j))
                continue
            classes.setdefault(k, []).append(j)
        for membres in classes.values():
            if len(membres) < 2:
                continue
            vus = {}
            for j in membres:
                vus.setdefault(cle2(TM[j]), j)
                if len(vus) >= 2:
                    a, b = list(vus.values())[:2]
                    e4.append((i1, i2, a, b))
                    break
    return liees, e3, e4


DOSSIER_BLOCS = "r33_blocs"
NB_BLOCS = 400


def _tache(args):
    import json, os
    k, cible, paires = args
    l, e3, e4 = cherche(cible, paires)
    chemin = os.path.join(DOSSIER_BLOCS, f"bloc_{k:03d}.json")
    with open(chemin + ".tmp", "w") as fh:
        json.dump({"nb_paires": len(paires), "premiere": paires[0], "liees": l, "e3": e3, "e4": e4}, fh)
    os.replace(chemin + ".tmp", chemin)
    return k


def certificat(nproc):
    import json, os
    t0 = time.time()
    init()
    n = len(_TM)
    toutes = [(a, b) for a in range(n) for b in range(a + 1, n)]
    print(f"termes à trois bits : {n} ; paires non ordonnées : {len(toutes)} ; cible Psi = {PSI}", flush=True)
    os.makedirs(DOSSIER_BLOCS, exist_ok=True)
    blocs = [toutes[k::NB_BLOCS] for k in range(NB_BLOCS)]
    a_faire = [(k, PSI, b) for k, b in enumerate(blocs)
               if not os.path.exists(os.path.join(DOSSIER_BLOCS, f"bloc_{k:03d}.json"))]
    print(f"blocs : {NB_BLOCS} ; déjà faits (reprise) : {NB_BLOCS - len(a_faire)}", flush=True)
    if a_faire:
        with Pool(nproc, initializer=init) as pool:
            for j, k in enumerate(pool.imap_unordered(_tache, a_faire), 1):
                if j % 40 == 0:
                    print(f"  {j}/{len(a_faire)} blocs ; {time.time() - t0:.0f} s", flush=True)
    L, E3, E4, total = [], [], [], 0
    for k in range(NB_BLOCS):
        with open(os.path.join(DOSSIER_BLOCS, f"bloc_{k:03d}.json")) as fh:
            d = json.load(fh)
        assert d["nb_paires"] == len(blocs[k]) and tuple(d["premiere"]) == blocs[k][0]
        total += d["nb_paires"]
        L += d["liees"]
        E3 += d["e3"]
        E4 += d["e4"]
    print(f"paires traitées : {total} (attendu {len(toutes)})")
    print(f"paires avec Psi dans vect(g1, g2) : {len(L)}")
    print(f"écritures à 3 termes : {len(E3)}")
    print(f"écritures à 4 termes : {len(E4)}")
    print(f"=> rang de Psi > 4 : {total == len(toutes) and not L and not E3 and not E4} ; durée {time.time() - t0:.0f} s")


def controle():
    random.seed(7)
    init()
    n = len(_TM)
    # (1) (1,2)^(x)3 a un rang 4 (rang > 3 certifié dans controles_3bits.py) : on doit trouver une écriture à 4 termes
    phi3 = [1, 2, 2, 4, 2, 4, 4, 8]
    t0 = time.time()
    trouve = None
    for a in range(n):
        l, e3, e4 = cherche(phi3, [(a, b) for b in range(a + 1, n)])
        if e4:
            trouve = e4[0]
            break
    print(f"témoin (1,2)^(x)3 : écriture à 4 termes trouvée {trouve} ({time.time() - t0:.0f} s)")
    if trouve:
        from rang import resoudre_exact, terme_vers_G, G
        T = termes(3)
        c = resoudre_exact([G(v) for v in phi3], [terme_vers_G(T[j]) for j in trouve])
        print(f"   coefficients exacts : {c}")
    # (2) écritures plantées à 4 termes : on parcourt les paires {g1, *} où g1 est le premier terme planté
    for k in range(5):
        js = sorted(random.sample(range(n), 4))
        vec = [0] * 8
        for j in js:
            a, b = random.randint(1, 3), random.randint(-2, 2)
            for z in range(8):
                if _TM[j][z]:
                    vec[z] = (vec[z] + (a + b * I_MOD) * _TM[j][z]) % P
        l, e3, e4 = cherche(vec, [(js[0], b) for b in range(n) if b != js[0]])
        print(f"   plantée {k} (termes {js}) : écritures à 4 termes trouvées avec g1 = {js[0]} : {len(e4)} ;"
              f" dont avec g2 parmi les termes plantés : {sum(1 for e in e4 if e[1] in js)}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "controle":
        controle()
    else:
        certificat(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
