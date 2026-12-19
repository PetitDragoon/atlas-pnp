"""CYC-0090, contradicteur, contrôle 7 : pour S1 = (a v b v c)(c v d v e), rang des contractions à trois bits
n'employant que les poids réels (évaluation en 0 ou 1, somme, somme alternée), variables d'origine.
Sert à vérifier si le poids complexe (1, i) est nécessaire au certificat de la partie C de c3, dans ce lot.
"""
import sys
from itertools import combinations, product
from multiprocessing import Pool

from c3_cas_exterieurs import f_S1, contracte, canon, init3, rang_classe

REELS = ["ev0", "ev1", "som", "som-"]

if __name__ == "__main__":
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    fv = [(f_S1(z), 0) for z in range(32)]
    taches = {}
    for garde in combinations(range(5), 3):
        autres = [v for v in range(5) if v not in garde]
        for choix in product(REELS, repeat=2):
            g = contracte(fv, 5, garde, dict(zip(autres, choix)))
            taches.setdefault(canon(g), (garde, choix))
    liste = list(taches)
    with Pool(nproc, initializer=init3) as pool:
        rangs = pool.map(rang_classe, liste)
    compte = {}
    for r in rangs:
        compte[str(r)] = compte.get(str(r), 0) + 1
    print(f"S1, poids réels seuls : {len(liste)} contractions distinctes ; rangs : {compte}")
    for g, r in zip(liste, rangs):
        if r == ">=4":
            print(f"   rang >= 4 : {taches[g]} -> {g}")
