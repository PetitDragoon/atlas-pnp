# CYC-0091 explorateur C : prix, en degre, de l'information d'enroulement sur un cycle impair.
# Sur les 3-colorations propres de C_g (g impair), S = somme des pas (+-1), w = S/3 impair.
# Pour une fonction phi de la coloration, deg_p(phi) = plus petit D tel qu'un polynome de degre <= D
# en les x_{v,a} coincide avec phi sur toutes les colorations propres (calcul de rang sur F_p).
# Fonctions etudiees :
#   cote  = [w = 1 mod 4]     (information 2-adique : c'est le cote de la bipartition des colonnes)
#   inv   = 1/S              (definie si S n'est jamais nul mod p)
#   w mod p (si p != 3 : w = S/3 dans F_p, degre 2 trivialement) ; pour p = 3 : w mod 3.
import itertools, sys

def colorations(g):
    for c in itertools.product(range(3), repeat=g):
        if all(c[i] != c[(i + 1) % g] for i in range(g)):
            yield c

def S_de(c):
    g = len(c)
    return sum(1 if (c[(i + 1) % g] - c[i]) % 3 == 1 else -1 for i in range(g))

def monomes(g, D):
    # monomes multilineaires propres en x_{v,a} (a in 0..2), au plus une couleur par sommet
    out = []
    for t in range(D + 1):
        for S in itertools.combinations(range(g), t):
            for cols in itertools.product(range(3), repeat=t):
                out.append(tuple(zip(S, cols)))
    return out

def degre_fonction(g, phi, p, Dmax=None):
    C = list(colorations(g))
    vals = [phi(c) for c in C]
    if any(v is None for v in vals): return None
    vals = [v % p for v in vals]
    Dmax = Dmax or g
    for D in range(0, Dmax + 1):
        mons = monomes(g, D)
        # colonnes = colorations ; lignes = monomes evalues ; on teste vals dans l'espace engendre
        piv = {}
        def red(row):
            row = dict(row)
            while row:
                l = max(row)
                if l not in piv: return row
                pr = piv[l]; f = row[l] * pow(pr[l], p - 2, p) % p
                for c_, x in pr.items():
                    y = (row.get(c_, 0) - f * x) % p
                    if y: row[c_] = y
                    else: row.pop(c_)
            return row
        for m in mons:
            row = {}
            for j, c in enumerate(C):
                if all(c[v] == a for (v, a) in m): row[j] = 1
            r = red(row)
            if r: piv[max(r)] = r
        cible = {j: v for j, v in enumerate(vals) if v}
        if not red(cible):
            return D
    return '>' + str(Dmax)

if __name__ == '__main__':
    gmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    for g in range(3, gmax + 1, 2):
        ligne = [f"g={g}"]
        for p in (2, 3, 5, 7, 1000003):
            def cote(c):
                w = S_de(c) // 3
                return 1 if w % 4 == 1 else 0
            def inv(c):
                s = S_de(c) % p
                return None if s == 0 else pow(s, p - 2, p)
            def wmod3(c):
                return (S_de(c) // 3) % 3
            dc = degre_fonction(g, cote, p)
            di = degre_fonction(g, inv, p) if p > 3 else '-'
            dw = degre_fonction(g, wmod3, p) if p == 3 else '-'
            ligne.append(f"p={p if p < 100 else 'grand'}: cote {dc}, 1/S {di}" + (f", w mod 3 {dw}" if p == 3 else ''))
        print(' | '.join(ligne), flush=True)
