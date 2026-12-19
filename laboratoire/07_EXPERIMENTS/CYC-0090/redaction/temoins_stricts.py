"""CYC-0090, rédaction (réponse à la critique, objection O5) : témoins positifs au critère strict.

Écritures plantées à coefficients entiers de Gauss (vecteurs exacts, lemme 1.7 applicable, borne vérifiée).
Critère strict : l'écriture plantée elle-même est retrouvée, pas seulement une écriture plus courte.
 (1) trois bits, trois termes : recherche complète (tout g1, sans symétrie) de controles_3bits.ecritures_3 ;
     retrouvée si l'ensemble exact des trois termes plantés figure parmi les triplets rendus.
 (2) quatre bits, trois termes : avec g1 = premier terme planté, les deux autres ont même clé1 non nulle
     et des clés2 différentes (lemme 1.8 (a)) ; c'est le test appliqué par classification_c2c2.py.
 (3) trois bits, quatre termes : avec {g1, g2} = deux termes plantés, les deux autres ont même clé1 non nulle
     et des clés2 différentes (lemme 1.8 (a), s = 2) ; c'est le test appliqué par r33_rang4.py.
Sortie : sortie_temoins_stricts.txt.
"""
import random

from termes import termes, vers_mod, vers_gauss, P, I_MOD
from rang import fabrique_cle, resoudre_exact, terme_vers_G, G
from controles_3bits import ecritures_3

random.seed(20261208)


def plante(T, k, n):
    js = sorted(random.sample(range(len(T)), k))
    cs = [(random.randint(1, 3), random.choice([-2, -1, 0, 1, 2])) for _ in range(k)]
    vec = [(0, 0)] * (2 ** n)
    for j, (a, b) in zip(js, cs):
        for z, (x, y) in enumerate(vers_gauss(T[j])):
            re, im = vec[z]
            vec[z] = (re + a * x - b * y, im + a * y + b * x)
    norme2 = sum(x * x + y * y for x, y in vec)
    return js, cs, vec, norme2


def mod(vec):
    return [(x + y * I_MOD) % P for x, y in vec]


def main():
    T3 = termes(3)
    TM3 = [vers_mod(t) for t in T3]
    print("(1) trois bits, trois termes, recherche complète")
    for k in range(6):
        js, cs, vec, n2 = plante(T3, 3, 3)
        assert n2 * 8 ** 3 < P
        r1, paires, triplets = ecritures_3(mod(vec), T3, TM3)
        ok = frozenset(js) in triplets
        c = resoudre_exact([G(x, y) for x, y in vec], [terme_vers_G(T3[j]) for j in js])
        print(f"   plantée {k} : termes {js}, coefficients {cs} ; écritures plus courtes : rang 1 {len(r1)}, paires {len(paires)} ;"
              f" triplet planté retrouvé : {ok} ; coefficients exacts recalculés {c}")
    T4 = termes(4)
    TM4 = [vers_mod(t) for t in T4]
    print("(2) quatre bits, trois termes, g1 = premier terme planté")
    for k in range(6):
        js, cs, vec, n2 = plante(T4, 3, 4)
        assert n2 * 16 ** 3 < P
        f = mod(vec)
        cle1 = fabrique_cle([f, TM4[js[0]]])
        cle2 = fabrique_cle([TM4[js[0]]])
        k1 = [cle1(TM4[j]) for j in js[1:]]
        k2 = [cle2(TM4[j]) for j in js[1:]]
        ok = k1[0] is not None and k1[0] == k1[1] and k2[0] != k2[1]
        print(f"   plantée {k} : termes {js} ; clé1 égale non nulle et clés2 différentes : {ok}")
    print("(3) trois bits, quatre termes, {g1, g2} = deux premiers termes plantés")
    for k in range(6):
        js, cs, vec, n2 = plante(T3, 4, 3)
        assert n2 * 8 ** 4 < P
        f = mod(vec)
        cle1 = fabrique_cle([f, TM3[js[0]], TM3[js[1]]])
        cle2 = fabrique_cle([TM3[js[0]], TM3[js[1]]])
        k1 = [cle1(TM3[j]) for j in js[2:]]
        k2 = [cle2(TM3[j]) for j in js[2:]]
        ok = k1[0] is not None and k1[0] == k1[1] and k2[0] != k2[1]
        print(f"   plantée {k} : termes {js} ; clé1 égale non nulle et clés2 différentes : {ok}")


if __name__ == "__main__":
    main()
