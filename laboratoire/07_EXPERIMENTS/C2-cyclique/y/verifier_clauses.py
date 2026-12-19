"""Programme Y : contrôle indépendant de la provenance des clauses d'une CNF.

Pour une CNF et son fichier de matrices (ligne k = matrice qui engendre la
clause k ; ligne 1 = idempotence), on recalcule ici, sans le code C++ :
- la numérotation des variables : une par paire d'orbites {O, ¬O} de mots de
  longueur n sous la rotation, numérotées par leur représentant croissant
  (représentant = plus petit entier des deux orbites, bit j = coordonnée j+1) ;
- pour chaque matrice (colonnes dans A), les cinq lignes et la clause
  f(r1) ∨ … ∨ f(r5), où f(x) est le littéral positif si l'orbite de x contient
  le représentant, négatif sinon ; f(0…0) est le littéral faux, retiré.
On exige que la clause de la CNF soit exactement cet ensemble de littéraux, et
que la clause 1 soit « -1 » (f(0…0) = 0).

Conséquence : toute symétrie pliée, idempotente et cyclique donne une
affectation qui satisfait toutes les clauses ; si la CNF est insatisfiable
(preuve LRAT contrôlée à part), aucune telle symétrie n'existe.

Usage : python3 -B verifier_clauses.py n formule.cnf matrices.txt
"""
import sys

A = ["00111", "01011", "01100", "01101", "10001", "10010"]


def main():
    n = int(sys.argv[1])
    N = 1 << n
    M = N - 1

    def orbite_min(x):
        m = x
        for _ in range(n - 1):
            x = (x >> 1) | ((x & 1) << (n - 1))
            if x < m:
                m = x
        return m

    # représentants : on ne garde que les mots minimaux dans leur orbite
    minimal = bytearray(N)
    for x in range(N):
        if orbite_min(x) == x:
            minimal[x] = 1
    reps = []
    for x in range(N):
        if minimal[x]:
            c = orbite_min(M ^ x)
            assert c != x, "orbite autocomplémentaire"
            if x < c:
                reps.append(x)
    numero = {r: i + 1 for i, r in enumerate(reps)}

    def litteral(x):
        if x == 0:
            return None  # f(0…0) = 0 : littéral faux
        assert x != M, "ligne constante 1 : clause vraie, jamais engendrée"
        a, b = orbite_min(x), orbite_min(M ^ x)
        if a < b:
            return numero[a]
        return -numero[b]

    with open(sys.argv[2]) as f:
        entete = f.readline().split()
        assert entete[:2] == ["p", "cnf"]
        assert int(entete[2]) == len(reps), "nombre de variables"
        clauses = [list(map(int, l.split())) for l in f]
    assert len(clauses) == int(entete[3])
    with open(sys.argv[3]) as g:
        matrices = [l.strip() for l in g]
    assert len(matrices) == len(clauses)
    assert clauses[0] == [-1, 0] and reps[0] == 0
    for k in range(1, len(clauses)):
        cl = clauses[k]
        assert cl[-1] == 0
        mat = matrices[k]
        assert len(mat) == n and set(mat) <= set("123456"), f"matrice {k + 1}"
        lits = set()
        for i in range(5):
            x = sum(int(A[int(ch) - 1][i]) << j for j, ch in enumerate(mat))
            l = litteral(x)
            if l is not None:
                lits.add(l)
        assert not any(-l in lits for l in lits), f"clause {k + 1} tautologique"
        assert lits == set(cl[:-1]) and len(cl) - 1 == len(lits), f"clause {k + 1} non conforme"
    print(f"CLAUSES CONFORMES : n={n}, {len(reps)} variables, {len(clauses)} clauses")


main()
