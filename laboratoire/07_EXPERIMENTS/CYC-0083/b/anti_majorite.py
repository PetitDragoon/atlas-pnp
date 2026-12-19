"""¬MAJ_n (f(x) = 1 ssi |x| < n/2) : pliée, cyclique, non idempotente.  Symétrie ssi aucune
matrice n'a ses cinq lignes de poids > n/2.  Le poids d'une ligne ne dépend que des effectifs
(s1..s6) des colonnes : on parcourt toutes les compositions de n en 6 parts."""
import itertools, sys
A = ["00111", "01011", "01100", "01101", "10001", "10010"]
def compositions(n, k):
    for c in itertools.combinations(range(n + k - 1), k - 1):
        prev, out = -1, []
        for x in c: out.append(x - prev - 1); prev = x
        out.append(n + k - 2 - prev); yield out
for n in range(3, int(sys.argv[1]) + 1, 2):
    mauvais = [s for s in compositions(n, 6)
               if all(2 * sum(s[k] for k in range(6) if A[k][r] == '1') > n for r in range(5))]
    print(n, "¬MAJ symétrie" if not mauvais else f"échec {mauvais[0]}")
