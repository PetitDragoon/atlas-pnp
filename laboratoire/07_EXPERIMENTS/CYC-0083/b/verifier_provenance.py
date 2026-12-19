"""CYC-0083, explorateur B : contrôle de provenance d'une CNF de la famille à plages.

Indépendant de plages.cpp : on relit pour chaque variable le mot qu'elle désigne
(fichier .var : longueurs des plages, la première étant une plage de 1), on
reconstruit ce mot comme entier, on calcule son orbite par rotation (plus petit
entier de l'orbite, par force brute) et celle de son complément.  Pour chaque
matrice (fichier .mat, ligne k = clause k, colonnes 1..6 de A), on recalcule les
cinq lignes comme entiers et le littéral de f(ligne) :
  - ligne 0...0 : faux (idempotence) ; ligne 1...1 : vrai (la clause serait triviale, refusée) ;
  - sinon, la variable v dont le mot est dans l'orbite de la ligne (littéral +v)
    ou dans l'orbite du complément (littéral -v).
On exige que l'ensemble des littéraux recalculés soit exactement la clause de la CNF.
La variable 1 est fictive (clause « -1 ») et ne doit apparaître nulle part ailleurs.

Conséquence : une symétrie pliée, idempotente et cyclique f donne, par v := f(mot de v),
une affectation qui satisfait toutes les clauses contrôlées.
Usage : python3 -B verifier_provenance.py n formule.cnf matrices.mat variables.var
"""
import sys

A = ["00111", "01011", "01100", "01101", "10001", "10010"]


def main():
    n = int(sys.argv[1])
    M = (1 << n) - 1

    def orbite(x):
        m = x
        for _ in range(n - 1):
            x = ((x << 1) | (x >> (n - 1))) & M
            m = min(m, x)
        return m

    mot = {}
    for l in open(sys.argv[4]):
        w = list(map(int, l.split()))
        v, lens = w[0], w[1:]
        assert sum(lens) == n and len(lens) % 2 == 0 and all(x >= 1 for x in lens), v
        x, pos, bit = 0, 0, 1
        for L in lens:
            if bit:
                for j in range(L):
                    x |= 1 << (pos + j)
            pos += L
            bit ^= 1
        mot[v] = x
    assert 1 not in mot
    par_orbite = {}
    for v, x in mot.items():
        o, oc = orbite(x), orbite(M ^ x)
        assert o != oc
        assert o not in par_orbite and oc not in par_orbite, "deux variables pour une même paire"
        par_orbite[o] = v
        par_orbite[oc] = -v

    lignes = open(sys.argv[2]).read().split('\n')
    entete = lignes[0].split()
    assert entete[:2] == ['p', 'cnf']
    clauses = [list(map(int, l.split())) for l in lignes[1:] if l.strip()]
    assert len(clauses) == int(entete[3])
    mats = [l.strip() for l in open(sys.argv[3]) if l.strip()]
    assert len(mats) == len(clauses)
    nb = 0
    for cl, mat in zip(clauses, mats):
        assert cl[-1] == 0
        cl = cl[:-1]
        if mat == 'idempotence':
            assert cl == [-1]
            continue
        assert all(abs(x) != 1 for x in cl)
        assert len(mat) == n and set(mat) <= set('123456')
        lits = set()
        for r in range(5):
            x = 0
            for j, ch in enumerate(mat):
                if A[int(ch) - 1][r] == '1':
                    x |= 1 << j
            if x == 0:
                continue
            assert x != M, "ligne pleine : clause triviale"
            lits.add(par_orbite[orbite(x)])
        assert lits == set(cl), (mat, sorted(lits), cl)
        nb += 1
    print(f"PROVENANCE VERIFIEE : n = {n}, {nb} matrices, {len(mot)} variables relues")


main()
