"""Programme X (C2-cyclique) : contrôle indépendant du fichier CNF d'une absence.

Reconstruit chaque clause à partir de sa matrice explicite, avec un codage des orbites réécrit ici
(sans le code C++ du CEGAR), et vérifie que le fichier CNF est exactement la liste de ces clauses.

Pourquoi l'insatisfiabilité du CNF implique l'absence. Soit f une symétrie pliée, idempotente et cyclique
d'arité n impaire. Posons, pour chaque variable v (une paire d'orbites {O, ¬O}, O de plus petit représentant),
v = f(x) pour x dans O. La cyclicité rend f constante sur O, le pliage donne f = ¬v sur ¬O, l'idempotence
fixe f(0) = 0 et f(1…1) = 1 : donc f(x) est la valeur du littéral lit(x) pour tout x ≠ 0, 1…1.
Pour une matrice M dont les colonnes sont dans A, la propriété de symétrie dit qu'une ligne r de M vérifie
f(r) = 1 ; comme f(0) = 0, r ≠ 0, et lit(r) est vrai : la clause de M, disjonction des lit(r) sur les lignes
r ≠ 0, est satisfaite. Toute symétrie de ce type satisfait donc le CNF ; s'il est insatisfiable, il n'y en a pas.

    python3 -B verifier_cnf.py N fichier.cnf fichier.matrices
"""
import sys

A = ("00111", "01011", "01100", "01101", "10001", "10010")


def main(n, chemin_cnf, chemin_mat):
    assert n % 2 == 1 and n >= 3
    plein = (1 << n) - 1

    def representant(x):
        # plus petite valeur parmi les n décalages circulaires de l'écriture binaire de x
        s = format(x, f"0{n}b")
        return min(int(s[k:] + s[:k], 2) for k in range(n))

    # numérotation : x croissant, x représentant de son orbite et x < représentant(¬x)
    numero = {}
    for x in range(1, plein):
        if representant(x) == x and x < representant(plein ^ x):
            numero[x] = len(numero) + 1
    nv = len(numero)

    def litteral(y):
        if y == 0: return "F"
        if y == plein: return "V"
        r, rc = representant(y), representant(plein ^ y)
        assert r != rc
        return numero[r] if r < rc else -numero[rc]

    with open(chemin_cnf) as fh:
        tete = fh.readline().split()
        assert tete[:2] == ["p", "cnf"], tete
        nv_fichier, m = int(tete[2]), int(tete[3])
        cnf = []
        for ligne in fh:
            t = list(map(int, ligne.split()))
            assert t and t[-1] == 0
            cnf.append(t[:-1])
    assert nv_fichier == nv, (nv_fichier, nv)
    assert len(cnf) == m
    with open(chemin_mat) as fh:
        mats = [l.strip() for l in fh if l.strip()]
    assert len(mats) == m, (len(mats), m)
    for k, (mot, cl) in enumerate(zip(mats, cnf)):
        assert len(mot) == n and set(mot) <= set("012345"), k
        cols = [A[int(c)] for c in mot]
        # ligne j : coordonnée i = lettre j de la colonne i
        rangs = [sum(int(cols[i][j]) << i for i in range(n)) for j in range(5)]
        c = set()
        for r in rangs:
            l = litteral(r)
            assert l != "V", f"matrice {k} : ligne 1…1 (clause tautologique)"
            if l == "F": continue
            assert -l not in c, f"matrice {k} : clause tautologique"
            c.add(l)
        assert c, f"matrice {k} : clause vide"
        assert sorted(c) == sorted(cl) and len(set(cl)) == len(cl), f"clause {k + 1} différente"
    print(f"arité {n} : {m} clauses reconstruites depuis leurs matrices, {nv} variables : conforme")


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3])
