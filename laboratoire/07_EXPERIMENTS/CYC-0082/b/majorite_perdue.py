"""O1 · La majorité d'arité impaire n >= 9 n'est jamais une symétrie (preuve par construction).
Un multiensemble c de n colonnes dont chaque ligne compte au plus (n-1)/2 uns rend les 5 lignes nulles
pour la majorité. Cas de base : n impair de 9 à 25 (recherche exhaustive) ; induction : ajouter
d = (2,2,6,0,4,4) (18 colonnes, 8 uns par ligne) fait passer de n à n + 18 en gardant la borne.
    python3 -B majorite_perdue.py
"""
import itertools
import noyau as N

def lignes(c):
    return [sum(c[a] * N.A[a][j] for a in range(6)) for j in range(5)]

def cherche(n):
    for c in itertools.product(range(n + 1), repeat=5):
        if sum(c) > n:
            continue
        c = c + (n - sum(c),)
        if max(lignes(c)) <= (n - 1) // 2:
            return c
    return None

if __name__ == "__main__":
    d = (2, 2, 6, 0, 4, 4)
    assert lignes(d) == [8] * 5 and sum(d) == 18
    for n in range(9, 26, 2):
        c = cherche(n)
        print(f"n = {n} : c = {c} (ordre 00111, 01011, 01100, 01101, 10001, 10010), lignes {lignes(c)} <= {(n - 1) // 2}")
    for n in range(3, 8, 2):
        print(f"n = {n} : {'aucun multiensemble' if cherche(n) is None else 'TROUVÉ'}")
