"""CYC-0079 · Miroir en Python de la proposition Lean figée, pour les petites arités.

Le script relit la cible telle qu'elle est écrite : R r c vaut vrai quand r = c, ou quand r = 4 et c ∈ {2, 3} ;
Poly n f : pour tout M : Fin n → Fin 5, les valeurs de f sur les quatre colonnes i ↦ R (M i) c ne sont pas
toutes égales ; normalisation f(faux partout) = faux ; conclusion : il existe i, j tels que x i = x j = vrai
entraîne f x = vrai. Il énumère toutes les fonctions f aux arités 0 à 4 et vérifie l'implication.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0079/cible_miroir.py
"""
import itertools

R = [[(r == c) or (r == 4 and c in (2, 3)) for c in range(4)] for r in range(5)]


def colonnes(M):
    """Les quatre colonnes, chacune codée par l'entier dont le bit i est R (M i) c."""
    return [sum(1 << i for i, r in enumerate(M) if R[r][c]) for c in range(4)]


def miroir(n):
    N = 1 << n
    masques = {sum(1 << x for x in set(colonnes(M))) for M in itertools.product(range(5), repeat=n)}
    cones = [sum(1 << x for x in range(N) if x >> i & 1 and x >> j & 1) for i in range(n) for j in range(n)]
    hypotheses = conclusion = 0
    for table in range(1 << N):                    # bit x de table = f(x)
        if table & 1: continue                     # normalisation
        if any((table & m) in (0, m) for m in masques): continue   # un quadruplet de colonnes monochrome
        hypotheses += 1
        conclusion += any((table & c) == c for c in cones)
    return hypotheses, conclusion


if __name__ == "__main__":
    print("Table R de la cible :", ["".join("1" if b else "0" for b in ligne) for ligne in R])
    for n in range(5):
        h, c = miroir(n)
        print(f"n = {n} : {h} fonctions satisfont Poly et la normalisation ; la conclusion vaut pour {c} d'entre elles")
