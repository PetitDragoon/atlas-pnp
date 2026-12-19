"""CYC-0090, contradicteur, contrôle 5 : la contraction de (a v b v c)(c v d v e) qui donne un rang >= 4.

Retrouve les contractions (variables gardées, formes) qui donnent le témoin de la partie C de c3, puis
recertifie « rang > 3 » du témoin avec le code du RÉDACTEUR (autre premier, autre énumération), importé
en lecture seule, pour que le certificat ne repose pas sur un seul programme.
"""
import sys
from itertools import combinations, product

from c3_cas_exterieurs import f_S1, contracte, POIDS, canon

sys.path.insert(0, "../redaction")
import termes as red
from controles_3bits import ecritures_3

TEMOIN = [(-1, 0), (-2, 0), (-2, 2), (-2, 2), (-1, 1), (-2, 2), (-2, 2), (-2, 2)]


def main():
    fv = [(f_S1(z), 0) for z in range(32)]
    c = canon(TEMOIN)
    noms = ["a", "b", "c", "d", "e"]
    trouves = []
    for garde in combinations(range(5), 3):
        autres = [v for v in range(5) if v not in garde]
        for choix in product(POIDS, repeat=2):
            g = contracte(fv, 5, garde, dict(zip(autres, choix)))
            if canon(g) == c:
                trouves.append((garde, dict(zip(autres, choix)), g))
    for garde, formes, g in trouves:
        print(f"gardées {[noms[v] for v in garde]} ; formes { {noms[v]: f for v, f in formes.items()} } ; contraction {g}")
    garde, formes, g = trouves[0]
    T = red.termes(3)
    TM = [red.vers_mod(t) for t in T]
    P = red.P
    gm = [(a + b * red.I_MOD) % P for a, b in g]
    norme2 = sum(a * a + b * b for a, b in g)
    print(f"norme^2 = {norme2} ; borne de Hadamard (ordre <= 4) : {norme2} * 8^3 = {norme2 * 512} < P = {P} : {norme2 * 512 < P}")
    # rang 1 : g proportionnel à un terme ?
    from rang import fabrique_cle
    r1 = [j for j, t in enumerate(TM) if fabrique_cle([t])(gm) is None]
    r1b, paires, triplets = ecritures_3(gm, T, TM)
    print(f"code du rédacteur : rang 1 : {len(r1)} ; écritures à 2 termes : {len(paires)} ; à 3 termes : {len(triplets)}"
          f" => rang > 3 : {not (r1 or paires or triplets)}")


if __name__ == "__main__":
    main()
