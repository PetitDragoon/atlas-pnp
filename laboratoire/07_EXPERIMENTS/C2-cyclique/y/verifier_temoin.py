"""Programme Y : vérification indépendante d'un témoin (cas nº 16, test cyclique).

Ce code n'utilise ni la CNF, ni le générateur, ni le solveur. Il lit une table
de vérité et contrôle directement les quatre propriétés de la question figée.

Format du témoin : une ligne de 2^n caractères '0'/'1'. Le caractère d'indice
k donne f(x1, …, xn) où k = x1·2^(n-1) + … + xn (x1 est le bit de poids fort).

Symétrie : on cherche une matrice 5 × n à colonnes dans A dont les cinq lignes
sont des zéros de f. Contrairement au générateur (qui parcourt les colonnes),
on parcourt ici les LIGNES : on choisit r1 parmi les zéros de f, puis r2 parmi
les zéros compatibles, etc. ; à chaque étape on garde, position par position,
l'ensemble des colonnes de A encore possibles.

Usage : python3 -B verifier_temoin.py temoin.txt
"""
import sys

A = ["00111", "01011", "01100", "01101", "10001", "10010"]


def lire(chemin):
    t = open(chemin).read().split()
    t = "".join(t)
    n = len(t).bit_length() - 1
    assert len(t) == 1 << n and set(t) <= {"0", "1"}, "table mal formée"
    return n, [int(ch) for ch in t]


def mot(k, n):
    return tuple((k >> (n - 1 - j)) & 1 for j in range(n))


def indice(x):
    k = 0
    for b in x:
        k = 2 * k + b
    return k


def proprietes_simples(n, f):
    N = 1 << n
    ok_pli = all(f[N - 1 - k] == 1 - f[k] for k in range(N))
    ok_idem = f[0] == 0 and f[N - 1] == 1
    ok_cyc = True
    for k in range(N):
        x = mot(k, n)
        if f[indice(x[1:] + x[:1])] != f[k]:
            ok_cyc = False
            break
    return ok_pli, ok_idem, ok_cyc


def chercher_matrice(n, f):
    """Renvoie une matrice mauvaise (liste de colonnes) ou None."""
    zeros = [mot(k, n) for k in range(1 << n) if f[k] == 0]
    zset = set(zeros)

    def etape(i, possibles, lignes):
        # possibles[j] : colonnes de A encore compatibles en position j
        if i == 5:
            return [next(iter(p)) for p in possibles]
        # bits autorisés pour la ligne i en chaque position
        autorises = [sorted({int(a[i]) for a in p}) for p in possibles]
        # énumération des mots compatibles, retenus s'ils sont des zéros de f
        mots = [()]
        for j in range(n):
            mots = [m + (b,) for m in mots for b in autorises[j]]
        for r in mots:
            if r not in zset:
                continue
            nouveaux = [frozenset(a for a in possibles[j] if int(a[i]) == r[j]) for j in range(n)]
            res = etape(i + 1, nouveaux, lignes + [r])
            if res is not None:
                return res
        return None

    return etape(0, [frozenset(A)] * n, [])


def main():
    n, f = lire(sys.argv[1])
    pli, idem, cyc = proprietes_simples(n, f)
    print(f"n={n} pliée={pli} idempotente={idem} cyclique={cyc}")
    m = chercher_matrice(n, f)
    if m is None:
        print("symétrie=oui (aucune matrice à colonnes dans A n'annule les cinq lignes)")
    else:
        lignes = ["".join(c[i] for c in m) for i in range(5)]
        print("symétrie=non ; matrice fautive (lignes) :", lignes,
              "valeurs :", [f[int(l, 2)] for l in lignes])
    sys.exit(0 if (pli and idem and cyc and m is None) else 1)


if __name__ == "__main__":
    main()
