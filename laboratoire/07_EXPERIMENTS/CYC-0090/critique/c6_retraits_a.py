"""CYC-0090, contradicteur, contrôle 6 : classification sur 2 + 2 bits de (a - d) (x) (a - d) pour les valeurs
de a où la contraction de la seconde preuve échoue (a = 3/4, 1/4 ; rang de la contraction 3 et 2, sortie c3),
et pour a = -1/2. Même méthode que c4 (représentants d'orbites, clés modulo P2, revérification exacte).
"""
import sys

from c4_retraits import classe, cible_a

if __name__ == "__main__":
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for nom, args in [("a = 3/4", (3, 4)), ("a = 1/4", (1, 4)), ("a = -1/2", (-1, 2))]:
        classe(nom, cible_a(*args), nproc)
