"""Programme X (C2-cyclique) : contrôle d'un témoin, indépendant du CEGAR, et influences exactes.

Le témoin est une table de vérité (2^n caractères, le caractère d'indice x est f(x), bit i de x = coordonnée i).
Contrôles :
  - pliage, idempotence, cyclicité, directement sur la table ;
  - symétrie, par un SAT codé autrement que dans le CEGAR : variables = bits des lignes b(j, i) (et non choix
    de colonnes) ; chaque colonne (b(0,i), …, b(4,i)) doit être dans A (26 motifs interdits par des clauses) ;
    chaque ligne j évite chaque point y de f^{-1}(1). Résolu par kissat (le CEGAR utilise CaDiCaL).
    UNSAT = aucune matrice à colonnes dans A n'a ses cinq lignes dans f^{-1}(0) = f est une symétrie ;
  - pour n ≤ 9, en plus, énumération des 6^n matrices avec élagage par préfixe (aucun solveur).
Influences : Inf_i^(p)[f] = Pr_{x ~ mu_p}[f(x) != f(x xor e_i)], en fractions exactes, p = 1/2 et p = 4/9.

    python3 -B verifier_temoin.py fichier_temoin.txt
"""
import itertools, os, subprocess, sys, tempfile, time
from fractions import Fraction

A = ("00111", "01011", "01100", "01101", "10001", "10010")


def lire(chemin):
    s = open(chemin).read().strip()
    N = len(s); n = N.bit_length() - 1
    assert 1 << n == N and set(s) <= {"0", "1"}
    return n, [int(c) for c in s]


def proprietes(f, n):
    plein = (1 << n) - 1
    pliee = all(f[x] != f[plein ^ x] for x in range(1 << n))
    idem = f[0] == 0 and f[plein] == 1
    rot = lambda x: ((x << 1) | (x >> (n - 1))) & plein
    cyc = all(f[x] == f[rot(x)] for x in range(1 << n))
    return pliee, idem, cyc


def symetrie_sat(f, n):
    b = lambda j, i: 5 * i + j + 1
    cl = []
    motifs = {tuple(int(c) for c in w) for w in A}
    for i in range(n):
        for m in itertools.product((0, 1), repeat=5):
            if m not in motifs:
                cl.append([(-b(j, i) if m[j] else b(j, i)) for j in range(5)])
    for y in range(1 << n):
        if not f[y]: continue
        for j in range(5):
            cl.append([(-b(j, i) if (y >> i) & 1 else b(j, i)) for i in range(n)])
    fd, chemin = tempfile.mkstemp(suffix=".cnf")
    with os.fdopen(fd, "w") as fh:
        fh.write(f"p cnf {5 * n} {len(cl)}\n")
        for c in cl: fh.write(" ".join(map(str, c)) + " 0\n")
    r = subprocess.run(["kissat", "-q", chemin], capture_output=True, text=True)
    os.remove(chemin)
    assert r.returncode in (10, 20), r.stdout[-300:]
    return r.returncode == 20, len(cl)


def symetrie_enumeration(f, n):
    """Parcours en profondeur des colonnes, de la coordonnée n-1 à 0 ; on élague dès qu'un préfixe de ligne
    (bits de poids fort fixés) n'a plus aucun prolongement dans f^{-1}(0)."""
    # Z[k][p] : existe-t-il un zéro de f dont les k bits de poids fort valent p ?
    Z = {}
    for k in range(n + 1):
        Z[k] = [False] * (1 << k)
        for x in range(1 << n):
            if not f[x]: Z[k][x >> (n - k)] = True
    cols = [tuple(int(c) for c in w) for w in A]
    pile = [(0, (0, 0, 0, 0, 0))]
    while pile:
        k, rows = pile.pop()          # k colonnes fixées : coordonnées n-1 … n-k
        if not all(Z[k][r] for r in rows): continue
        if k == n: return False       # matrice dont les cinq lignes sont des zéros
        for a in cols:
            pile.append((k + 1, tuple((rows[j] << 1) | a[j] for j in range(5))))
    return True


def influences(f, n, p):
    q = 1 - p
    poids = [p ** k * q ** (n - k) for k in range(n + 1)]
    pop = [bin(x).count("1") for x in range(1 << n)]
    inf = []
    for i in range(n):
        e = 1 << i
        comptes = [0] * (n + 1)
        for x in range(1 << n):
            if f[x] != f[x ^ e]: comptes[pop[x]] += 1
        inf.append(sum(c * w for c, w in zip(comptes, poids)))
    return inf


def main(chemin):
    n, f = lire(chemin)
    t0 = time.time()
    pl, idem, cyc = proprietes(f, n)
    print(f"arité {n} : pliée {pl}, idempotente {idem}, cyclique {cyc}")
    ok, m = symetrie_sat(f, n)
    print(f"   symétrie (SAT par bits de lignes, kissat, {m} clauses) : {ok}")
    if n <= 9:
        print(f"   symétrie (énumération élaguée des 6^{n} matrices) : {symetrie_enumeration(f, n)}")
    maj = all(f[x] == int(2 * bin(x).count('1') > n) for x in range(1 << n))
    print(f"   égale à la majorité MAJ_{n} : {maj}")
    for nom, p in (("uniforme", Fraction(1, 2)), ("mu_4/9", Fraction(4, 9))):
        inf = influences(f, n, p)
        print(f"   {nom} : influence totale {sum(inf)} (≈ {float(sum(inf)):.6f}), "
              f"maximale {max(inf)} (≈ {float(max(inf)):.6f}), toutes égales : {len(set(inf)) == 1}")
    print(f"   durée {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1])
