# Sondage de la direction (route blocs, 6 décembre 2026). Bibliothèque standard, entiers exacts.
from itertools import product, combinations
from fractions import Fraction

# --- 1. Symétries de la clause positive ternaire OR3 = {0,1}^3 \ {000}
OR3 = [t for t in product((0,1), repeat=3) if any(t)]
def preserve(f, ar, rel):
    k = len(rel[0])
    for rows in product(rel, repeat=ar):
        img = tuple(f(tuple(r[c] for r in rows)) for c in range(k))
        if img not in set(rel):
            return False, rows
    return True, None
maj = lambda a: int(sum(a) >= 2)          # majorité ternaire
th42 = lambda a: int(sum(a) >= 2)         # « au moins deux sur quatre », quasi-unanimité d'arité 4
print("majorite(3) preserve OR3 :", preserve(maj, 3, OR3))
print("seuil 2 sur 4 preserve OR3 :", preserve(th42, 4, OR3)[0])
# quasi-unanimité : f(y,x,x,x)=...=x
print("seuil 2 sur 4 est une quasi-unanimite :", all(th42(tuple(y if i==j else x for i in range(4)))==x for x in (0,1) for y in (0,1) for j in range(4)))
# projections binaires de OR3 : toutes pleines
print("projections binaires de OR3 pleines :", all(len({(t[i],t[j]) for t in OR3})==4 for i,j in combinations(range(3),2)))
# OR3 est déterminée par ses projections ternaires (trivial) mais pas binaires : 000 passe les trois projections binaires
print("000 accepte par les trois projections binaires :", all((0,0) in {(t[i],t[j]) for t in OR3} for i,j in combinations(range(3),2)))

# --- 2. Rang « affine » de deux clauses binaires disjointes sur F_2^4
n = 4
pts = list(range(1<<n))
def span_affine():
    S = set()
    # tous les sous-espaces affines : engendrés par translation de sous-espaces vectoriels
    vec = set()
    for d in range(n+1):
        for basis in combinations(range(1,1<<n), d):
            sp = {0}
            for b in basis:
                sp |= {x^b for x in sp}
            if len(sp) == 1<<d:
                vec.add(frozenset(sp))
    for V in vec:
        for a in pts:
            S.add(frozenset(x^a for x in V))
    return sorted(S, key=lambda s:(len(s), sorted(s)))
AFF = span_affine()
print("sous-espaces affines de F_2^4 :", len(AFF))
# f = indicatrice de (x1 ou x2) et (x3 ou x4) ; bits : x1,x2 = bits 0,1 ; x3,x4 = bits 2,3
f = [int(((x&3)!=0) and ((x>>2)!=0)) for x in pts]
print("solutions :", sum(f))
masks = [sum(1<<x for x in A) for A in AFF]

def solvable(idx):
    # existe-t-il des coefficients rationnels c_j avec somme c_j 1_{A_j} = f ? élimination exacte
    rows = [[Fraction((masks[j]>>x)&1) for j in idx] + [Fraction(f[x])] for x in pts]
    m = len(idx); r = 0
    for c in range(m):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [v/pv for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [a - fac*b for a,b in zip(rows[i], rows[r])]
        r += 1
    return all(not (all(v == 0 for v in row[:-1]) and row[-1] != 0) for row in rows)

# pré-filtre rapide par motifs : f doit être fonction du motif d'appartenance
def motif_ok(idx):
    seen = {}
    for x in pts:
        key = tuple((masks[j]>>x)&1 for j in idx)
        if seen.setdefault(key, f[x]) != f[x]:
            return False
    return True

for r in (1,2,3):
    found = None; cnt = 0
    for idx in combinations(range(len(AFF)), r):
        if motif_ok(idx) and solvable(idx):
            cnt += 1
            if found is None: found = idx
    print(f"rang <= {r} :", cnt, "décompositions", ("exemple " + str([sorted(AFF[j]) for j in found])) if found else "")

# --- 3. Les deux îles ne se réunissent pas : 2-CNF et affine donnent « exactement un sur trois », puis toute clause ternaire
un_sur_trois = lambda x, y, z: x + y + z == 1
ok = all(un_sur_trois(x, y, z) == ((x ^ y ^ z) == 1 and not (x and y) and not (x and z) and not (y and z))
         for x, y, z in product((0, 1), repeat=3))
print("exactement-un-sur-trois = XOR3 et trois clauses binaires :", ok)
# OR3(x,y,z) <=> il existe a,b,c,d : R(non x, a, b) et R(b, y, c) et R(c, d, non z), R = exactement-un-sur-trois
ok = all(any(un_sur_trois(1 - x, a, b) and un_sur_trois(b, y, c) and un_sur_trois(c, d, 1 - z)
             for a, b, c, d in product((0, 1), repeat=4)) == bool(x or y or z)
         for x, y, z in product((0, 1), repeat=3))
print("OR3 definie par conjonction et projection a partir de exactement-un-sur-trois et de la negation :", ok)
