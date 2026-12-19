"""Explorateur C - relaxation 'produit' des projections booleennes (T8).

U(t, y_1..y_n) = t OR (y_1 AND ... AND y_n) : fonction AC0 de taille n+1.
Son extension multilineaire est  U^ = t + (1-t) * prod y_j.
On substitue t := 1/2 (constante) et y_j := 1 - 2 x_j (affine en une seule
variable).  On verifie que le resultat vaut NON-PARITE(x) sur tout le cube,
alors qu'aucune projection booleenne de U (litteraux, constantes) ne calcule
la parite pour n >= 3 (une projection de U est un OU d'une constante et d'un
ET de litteraux).
Deuxieme verification : poids signes (1,-1) sur une jambe non affectee donnent
la difference #acceptants - #rejetants (puissance GapP).
Lancer : python3 -I s3_relaxation_produit.py
"""
from fractions import Fraction
import itertools

def U_hat(t, ys):
    p = Fraction(1)
    for y in ys:
        p *= y
    return t + (1 - t) * p

ok_all = True
for n in range(1, 13):
    ok = True
    for x in itertools.product((0, 1), repeat=n):
        val = U_hat(Fraction(1, 2), [1 - 2 * xi for xi in x])
        if val != 1 - sum(x) % 2:
            ok = False; break
    ok_all &= ok
    print(f"n={n:2d}  U^(1/2, 1-2x) == NON-PARITE sur le cube : {ok}")

# Projections booleennes de U : t -> constante ou litteral, y_j -> constante ou litteral.
# Pour n = 3 on enumere toutes les projections et on verifie qu'aucune ne donne la parite.
n = 3
lits = [('c', 0), ('c', 1)] + [('x', i, s) for i in range(n) for s in (0, 1)]
def ev(l, x):
    if l[0] == 'c':
        return l[1]
    return x[l[1]] ^ l[2]
par = [sum(x) % 2 for x in itertools.product((0, 1), repeat=n)]
npar = [1 - v for v in par]
found = False
for choice in itertools.product(lits, repeat=n + 1):
    tab = []
    for x in itertools.product((0, 1), repeat=n):
        t = ev(choice[0], x)
        a = all(ev(l, x) for l in choice[1:])
        tab.append(int(t or a))
    if tab == par or tab == npar:
        found = True; break
print(f"n=3 : une projection booleenne de U (t, y1..y3) calcule-t-elle la parite ? {found}")

# Poids signes : contraction d'une jambe libre avec le vecteur (1,-1).
# Exemple : V(x, w) = [w = x1 XOR x2] ; somme_w V(x,w) * (+1 si w=0, -1 si w=1)
# = (-1)^(x1 xor x2).  Avec deux jambes et un decalage on obtient une
# difference de comptages ; on verifie un cas GapP elementaire.
def gap_example(x):
    s = 0
    for w in (0, 1):
        V = int(w == (x[0] ^ x[1]))
        s += V * (1 if w == 0 else -1)
    return s
print("poids (1,-1) :", [gap_example(x) for x in itertools.product((0, 1), repeat=2)])
