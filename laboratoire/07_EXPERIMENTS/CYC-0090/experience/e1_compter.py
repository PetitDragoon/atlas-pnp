# -*- coding: utf-8 -*-
"""E1 : compter les termes élémentaires à un scalaire près sur F_2^n, n = 1..4,
par énumération littérale de la définition (tous A, tous l, tous q de degré <= 2).
Écrit aussi la liste des termes dans sorties/termes-n{n}.txt (une ligne par terme :
'.' hors de A, sinon l'exposant de i, point 0 en tête)."""
import hashlib
import sys
import time

from termes import enumerer_termes, ecrire_termes, fichier_termes, sous_espaces_affines

ATTENDU = {1: (6, 4), 2: (60, 24), 3: (1080, 240), 4: (36720, 4320)}

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for n in range(1, nmax + 1):
        t0 = time.time()
        termes, reels, st = enumerer_termes(n)
        dt = time.time() - t0
        ecrire_termes(n, termes)
        h = hashlib.sha256(open(fichier_termes(n), "rb").read()).hexdigest()
        tailles = {}
        for A in sous_espaces_affines(n):
            tailles[len(A)] = tailles.get(len(A), 0) + 1
        supp = {}
        for t in termes:
            s = sum(1 for e in t if e >= 0)
            supp[s] = supp.get(s, 0) + 1
        print("n=%d : %d sous-espaces affines %s, %d formes l, %d polynomes q (%d monomes), "
              "%d triplets (A,l,q) evalues" % (n, st["nb_A"], dict(sorted(tailles.items())),
                                               st["nb_l"], st["nb_q"], st["nb_monomes"], st["triplets"]))
        print("      termes a un scalaire pres : %d (attendu %d) ; reels (l=0) : %d (attendu %d)"
              % (len(termes), ATTENDU[n][0], len(reels), ATTENDU[n][1]))
        print("      repartition par taille de support : %s" % dict(sorted(supp.items())))
        print("      verdict : %s ; temps %.1f s ; sha256(termes-n%d.txt) = %s"
              % ("CONFORME" if (len(termes), len(reels)) == ATTENDU[n] else "ECART", dt, n, h))
        sys.stdout.flush()
