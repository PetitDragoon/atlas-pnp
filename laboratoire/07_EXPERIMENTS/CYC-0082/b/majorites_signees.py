"""O3/O4 · Majorités signées (CYC-0082, explorateur B).
L(a, b)(x, y) = 1 si |x| - |y| >= (a - b + 1)/2, avec x ∈ {0,1}^a (coordonnées croissantes) et
y ∈ {0,1}^b (décroissantes), a > b, a + b impair. Pliée et idempotente. Bloc-symétrique de blocs (a, b) :
on teste la condition de symétrie sur les vecteurs de lignes (blocs.violations) et, pour a + b <= 11,
par le parcours complet de noyau.est_symetrie.
    python3 -B majorites_signees.py 41
"""
import sys
import blocs as B, noyau as N

def table(a, b):
    th = (a - b + 1) // 2
    return [[int(k1 - k2 >= th) for k2 in range(b + 1)] for k1 in range(a + 1)]

if __name__ == "__main__":
    nmax = int(sys.argv[1])
    oui = []
    for n in range(3, nmax + 1, 2):
        for b in range(0, (n - 1) // 2 + 1):
            a = n - b
            g = table(a, b)
            if b == 0:
                ok = not B.violations([row[0] for row in g], a, 0, B.V(a), maxi=1)
            else:
                ok = not B.violations(g, a, b, B.V(a), maxi=1)
            if n <= 11:
                assert ok == N.est_symetrie(B.deplie(g if b else [r[0] for r in g], a, b), n)
            if ok:
                oui.append((a, b))
                print(f"   L({a}, {b}) : symétrie", flush=True)
    print("majorités signées L(a, b) qui sont des symétries (a croissantes, b décroissantes), a + b <=", nmax, ":")
    print("  ", oui)
