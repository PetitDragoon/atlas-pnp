"""Certificat complet de R(3,2) = R_R(3,2) = 4.

1. Majoration : C_3 (x) C_3 = 1(x)1 - d(x)1 - 1(x)d + d(x)d (d = delta_0),
   contrôlée sur les 64 valeurs ; les quatre termes sont élémentaires réels
   (test direct de la définition, sous_espace_invariant.is_elementary).
2. Minoration : contraction de C_3 (x) C_3 par le terme élémentaire
   s(x3, y2, y3) = 1[x3 = 0] (support affine {x3 = 0}, phase 1).
   Résultat sur (x1, x2, y1) : Psi = C_2 (x) (3, 4), calculé exactement.
   Lemme de contraction : R(Psi) <= R(C_3 (x) C_3).
   Recherche exhaustive (certif.py) : Psi n'est combinaison d'aucun 1, 2
   ou 3 termes élémentaires à trois bits (les 1080 termes servent tous de
   g1 ; aucune symétrie employée).  Donc R(3,2) >= 4.
3. Témoin : le vecteur voisin C_2 (x) (1,2) (contraction de C_2 (x) C_2)
   a, lui, une écriture en 3 termes ; le même programme la trouve, ce qui
   montre que le certificat distingue les deux cas.
"""
import time
from certif import Certifier
from sous_espace_invariant import is_elementary

C3 = [0 if x == 0 else 1 for x in range(8)]
f = [C3[X & 7] * C3[X >> 3] for X in range(64)]          # x = bits 0-2, y = bits 3-5


def delta(X, n):
    return 1 if X == 0 else 0


terms = {
    "1(x)1": [1] * 64,
    "d(x)1": [1 if (X & 7) == 0 else 0 for X in range(64)],
    "1(x)d": [1 if (X >> 3) == 0 else 0 for X in range(64)],
    "d(x)d": [1 if X == 0 else 0 for X in range(64)],
}
coefs = {"1(x)1": 1, "d(x)1": -1, "1(x)d": -1, "d(x)d": 1}

ok = all(sum(coefs[k] * terms[k][X] for k in terms) == f[X] for X in range(64))
print(f"Majoration : C_3(x)C_3 = 1(x)1 - d(x)1 - 1(x)d + d(x)d sur les 64 points : {ok}")
for k, v in terms.items():
    print(f"   terme {k} élémentaire (réel) : {is_elementary([(a, 0) for a in v], 6)}")

# contraction : s(x3, y2, y3) = 1[x3 = 0] ; bits : x3 = 2, y2 = 4, y3 = 5
s = [1 if (t & 1) == 0 else 0 for t in range(8)]           # t = x3 + 2 y2 + 4 y3
print(f"Terme de contraction s = 1[x3=0] élémentaire : {is_elementary([(a, 0) for a in s], 3)}")
psi = []
for K in range(8):                                         # K = x1 + 2 x2 + 4 y1
    x1, x2, y1 = K & 1, (K >> 1) & 1, (K >> 2) & 1
    tot = 0
    for t in range(8):
        x3, y2, y3 = t & 1, (t >> 1) & 1, (t >> 2) & 1
        X = x1 | (x2 << 1) | (x3 << 2) | (y1 << 3) | (y2 << 4) | (y3 << 5)
        tot += s[t] * f[X]
    psi.append(tot)
C2 = [0, 1, 1, 1]
attendu = [C2[K & 3] * (3, 4)[K >> 2] for K in range(8)]
print(f"Contraction Psi = {psi} ; égale à C_2 (x) (3,4) : {psi == attendu}")

t0 = time.time()
cert = Certifier(3)
pg = [(a, 0) for a in psi]
r1 = cert.rank_le1(pg)
nm2, ex2 = cert.rank_le2(pg)
nm3, ex3 = cert.rank_le3(pg, list(range(len(cert.states))), max_exact=10)
print(f"Termes à trois bits énumérés : {len(cert.states)}")
print(f"Rang <= 1 : {bool(r1)} ; rang <= 2 : candidats mod P {nm2}, exacts {len(ex2)} ; "
      f"rang <= 3 : candidats mod P {nm3}, exacts {len(ex3)} ; durée {time.time()-t0:.1f} s")
if not r1 and not ex2 and not ex3:
    print("=> R(C_2 (x) (3,4)) >= 4, donc R(3,2) >= 4 ; avec la majoration, R(3,2) = R_R(3,2) = 4.")

temoin = [(C2[K & 3] * (1, 2)[K >> 2], 0) for K in range(8)]
nm, ex = cert.rank_le3(temoin, list(range(len(cert.states))), max_exact=1)
print(f"Témoin C_2 (x) (1,2) : écriture exacte en 3 termes trouvée : {ex}")
