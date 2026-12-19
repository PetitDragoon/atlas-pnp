"""CYC-0096 · expérience : contrôles des vérificateurs et du minorant de la confrontation.

1. Contrôles négatifs des vérificateurs (ils doivent REJETER) :
   - certificat de W sur Q avec un coefficient modifié ;
   - témoin dual de W sur Q avec une valeur modifiée ;
   - témoin dual de W sur Q contrôlé un cran trop haut (deg m <= 2d au lieu de 2d - 1).
2. Témoin « moitié-moitié » de la confrontation, construit ici par sa formule et contrôlé par
   verif_dual.c sur tous les monômes de degré <= 2d - 1, pour les sept témoins et les corps de
   caractéristique impaire : L(1) = 1, L(P^0_a) = L(P^1_a) = T_a / 2, L(P^0_b P^1_a) = T_a T_b / 2.
   Sur F2 la formule n'a pas de sens (division par 2) : rien à contrôler.
"""

import json
import os
from fractions import Fraction
from itertools import product

import verif

ICI = os.path.dirname(os.path.abspath(__file__))
SORT = os.path.join(ICI, "sorties")


def charger(nom):
    with open(os.path.join(SORT, nom)) as fh:
        return json.load(fh)


def negatifs():
    out = []
    c = charger("W_Q.cert.json")
    cert = c["certificat"]
    cle = sorted(cert)[0]
    cert[cle][0][0] = str(Fraction(cert[cle][0][0]) + 1)
    ok, deg, n = verif.verifier_certificat("W", 0, 2, 9, cert)
    out.append(("certificat de W sur Q, un coefficient + 1", "accepté" if ok else "rejeté"))
    dj = charger("W_Q.dual.json")
    L = dj["temoin"]
    # modifier une valeur non constante
    for item in L:
        if item[1]:
            item[0] = str(Fraction(item[0]) + 1)
            break
    ch = os.path.join(SORT, "_neg.txt")
    verif.ecrire_dual("W", 0, 2, 8, L, ch)
    ok, s = verif.lancer_dual(ch)
    out.append(("témoin de W sur Q, une valeur + 1", ("accepté" if ok else "rejeté") + " — " + s))
    dj = charger("W_Q.dual.json")
    verif.ecrire_dual("W", 0, 2, 9, dj["temoin"], ch)
    ok, s = verif.lancer_dual(ch)
    out.append(("témoin de W sur Q contrôlé au degré 9 (un cran trop haut)", ("accepté" if ok else "rejeté") + " — " + s))
    os.remove(ch)
    return out


def moitie(nom, p):
    fmt, T = verif.tenseur_v(nom)
    d = len(fmt)
    al_all = list(product(*[range(n) for n in fmt]))
    def Pvars(al, i):
        return [[t, a, i] for t, a in enumerate(al)]
    demi = Fraction(1, 2)
    L = {(): Fraction(1)}
    entrees = []
    entrees.append([str(Fraction(1)), []])
    for al in al_all:
        ta = T.get(al, 0)
        if ta:
            entrees.append([str(ta * demi), Pvars(al, 0)])
            entrees.append([str(ta * demi), Pvars(al, 1)])
    for be in al_all:
        for al in al_all:
            v = T.get(al, 0) * T.get(be, 0)
            if v:
                entrees.append([str(v * demi), Pvars(be, 0) + Pvars(al, 1)])
    if p:
        inv2 = pow(2, p - 2, p)
        conv = []
        for v, vars_ in entrees:
            fr = Fraction(v)
            conv.append([str(fr.numerator * pow(fr.denominator, p - 2, p) % p), vars_])
        entrees = conv
    ch = os.path.join(SORT, "_moitie.txt")
    verif.ecrire_dual(nom, p, 2, 3 * d - 1, entrees, ch)
    ok, s = verif.lancer_dual(ch)
    os.remove(ch)
    return ok, s


def main():
    print("== contrôles négatifs des vérificateurs")
    for a, b in negatifs():
        print(" -", a, ":", b)
    print("== témoin moitié-moitié, contrôlé sur tous les monômes de degré <= 2d - 1")
    for nom in ("I3", "W", "Wc", "S", "U3", "W4", "W5"):
        for p in (0, 3, 5, 7, 1000003):
            ok, s = moitie(nom, p)
            print(f" - {nom} sur {'Q' if p == 0 else 'F%d' % p} : {'valide' if ok else 'INVALIDE'} ({s.split(': ')[0].split('monomes=')[1]})", flush=True)


if __name__ == "__main__":
    main()
