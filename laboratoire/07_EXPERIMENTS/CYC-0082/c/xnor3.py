"""Famille explicite X_k (arité 3 + k, k ≥ 1) de symétries non unates du cas nº 16 :
    X_k(x1, x2, x3, y) = 1 ⊕ x1 ⊕ x2 ⊕ x3   si y n'est pas constant,
                       = [|x| = 2]          si y = 0…0,
                       = [|x| ≠ 1]          si y = 1…1.
Preuve pour tout k ≥ 1 par une vérification finie : seule compte la partie T ⊆ A des mots employés
dans les colonnes de y (T non vide, |T| ≤ k). On vérifie toutes les parties T non vides et tous les
triplets de colonnes pour x. Contrôle supplémentaire par énumération directe des matrices pour k ≤ 5.

    python3 -B xnor3.py
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import *


def valeur(poids_x, classe):
    if classe == "M": return int(poids_x % 2 == 0)
    if classe == "Z": return int(poids_x == 2)
    return int(poids_x != 1)


def preuve_finie():
    for r in range(1, 7):
        for T in itertools.combinations(A, r):
            Z = [all(t[j] == 0 for t in T) for j in range(5)]
            O = [all(t[j] == 1 for t in T) for j in range(5)]
            classes = ["Z" if Z[j] else "O" if O[j] else "M" for j in range(5)]
            for c in itertools.product(A, repeat=3):
                if not any(valeur(c[0][j] + c[1][j] + c[2][j], classes[j]) for j in range(5)):
                    return False, T, c
    return True, None, None


def table_X(k):
    n = 3 + k; f = []
    for z in range(1 << n):
        x = [(z >> i) & 1 for i in range(3)]; y = z >> 3
        cl = "Z" if y == 0 else "O" if y == (1 << k) - 1 else "M"
        f.append(valeur(sum(x), cl))
    return f


def influences_exactes_X(k, p):
    """Formules fermées (déduites de la définition) : Pr[y non constant] = 1 - p^k - (1-p)^k."""
    q = 1 - p ** k - (1 - p) ** k
    return q


if __name__ == "__main__":
    ok, T, c = preuve_finie()
    print("Famille X_k : vérification finie sur les 63 parties T et les 216 triplets :", ok)
    for k in range(1, 7):
        n = 3 + k; f = table_X(k)
        direct = est_symetrie_rapide(f, n)[0] if n <= 8 else None
        inf = influences_p(f, n, 0.5); sh = influences_shapley(f, n)
        print(f"  k = {k} (arité {n}) : pliée {pliee(f, n)}, idempotente {idempotente(f, n)}, unate {unate(f, n)}, "
              f"énumération directe {direct} ; influences uniformes {[round(v, 4) for v in inf]} (totale {sum(inf):.4f}) ; "
              f"Shapley totale {sum(sh):.4f}, max {max(sh):.4f}")
