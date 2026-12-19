"""Programme Y : contrôle indépendant de l'unicité aux petites arités (n = 3, 5, 7).

Énumère toutes les fonctions pliées, idempotentes et cycliques (sans la CNF :
orbites recalculées sur les chaînes de caractères) et teste chacune avec la
recherche par lignes de verifier_temoin.py.
Usage : python3 -B unicite.py n
"""
import itertools
import sys

from verifier_temoin import chercher_matrice

n = int(sys.argv[1])
mots = ["".join(m) for m in itertools.product("01", repeat=n)]
orbite = {m: min(m[r:] + m[:r] for r in range(n)) for m in mots}
neg = {m: "".join("1" if c == "0" else "0" for c in m) for m in mots}
paires = sorted({min(orbite[m], orbite[neg[m]]) for m in mots} - {"0" * n})
symetries = []
for choix in itertools.product((0, 1), repeat=len(paires)):
    val = dict(zip(paires, choix))
    val["0" * n] = 0
    f = []
    for m in mots:
        o, c = orbite[m], orbite[neg[m]]
        f.append(val[o] if o in val else 1 - val[c])
    if chercher_matrice(n, f) is None:
        symetries.append("".join(map(str, f)))
print(f"n={n} : {2 ** len(paires)} fonctions pliées, idempotentes et cycliques ; {len(symetries)} symétrie(s)")
for s in symetries:
    maj = all(int(s[x]) == (bin(x).count("1") > n // 2) for x in range(1 << n))
    print("  ", "majorité" if maj else "autre", s)
