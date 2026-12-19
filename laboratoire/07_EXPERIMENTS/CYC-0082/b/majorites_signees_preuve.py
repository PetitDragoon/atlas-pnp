"""O3/O4 · Liste complète des majorités signées symétries (CYC-0082, explorateur B).
Pour a + b > 27 (a > b, a + b impair), on exhibe une matrice violante explicite : bloc croissant de a
colonnes de comptes c proches de a·(1,1,3,0,2,2)/9, bloc décroissant de m colonnes 01101 et b-m colonnes
10010. Violation : R_j - S_j <= theta - 1 pour tout j, theta = (a-b+1)/2. Pour a > 81 le lemme LTF du
rapport suffit ; on vérifie ici toutes les paires avec a <= 200 (et le lemme couvre le reste).
    python3 -B majorites_signees_preuve.py
"""
import itertools
import noyau as N

QS = (1, 1, 3, 0, 2, 2)

def lignes(c):
    return [sum(c[k] * N.A[k][j] for k in range(6)) for j in range(5)]

def viole(a, b):
    th = (a - b + 1) // 2
    base = [a * q // 9 for q in QS]
    for off in itertools.product(range(0, 3), repeat=5):
        c = [base[k] + off[k] for k in range(5)]
        c.append(a - sum(c))
        if c[5] < 0:
            continue
        R = lignes(c)
        for m in range(b + 1):
            S = (b - m, m, m, b - m, m)     # m x 01101, (b-m) x 10010
            if all(R[j] - S[j] <= th - 1 for j in range(5)):
                return c, m
    return None

if __name__ == "__main__":
    echecs = []
    for n in range(29, 401, 2):
        for b in range(0, (n - 1) // 2 + 1):
            a = n - b
            if a > 200:
                continue
            if viole(a, b) is None:
                echecs.append((a, b))
    print("paires (a, b), 29 <= a + b, a <= 200, sans matrice violante explicite :", echecs if echecs else "aucune")
