"""Affiche les certificats de degré 2d sur F_2 (I3, W) et la relèvement entier du certificat de I3.
Notation : V^(t)_{a,i} s'écrit X{t+1}[a+1,i+1] ; indices de f à partir de 1 comme dans l'énoncé.
Usage : python3 -B affiche_car2.py
"""
from commun import TEMOINS, f, pmul, padd, pscal, Q
from car2 import construction_reduite

def nomvar(v):
    t, a, i = v
    return f"X{t+1}[{a+1},{i+1}]"

def texte(P):
    termes = []
    for m, c in sorted(P.items()):
        s = "*".join(nomvar(v) for v in m) or "1"
        termes.append(s if c == 1 else f"{c}*{s}")
    return " + ".join(termes) if termes else "0"

for nom in ["I3", "W"]:
    T, dims = TEMOINS[nom]()
    g = construction_reduite(T, dims, 2)
    print(f"== {nom} sur F_2 : 1 = somme g_J f_J ==")
    for J, P in sorted(g.items()):
        if P:
            print(f"  g_{tuple(a+1 for a in J)} = {texte(P)}")

# Certificat de I3 écrit à la main (rapport, section Dérivation), relevé sur Z :
# x_a = Q_{1,(a,a)}, y_a = Q_{2,(a,a)} ; pour a != b :
#   E(a,b) = [x_a f_bb - Q_{1,(b,a)} f_ab] - [y_b f_aa - Q_{2,(a,b)} f_ba] = y_b - x_a.
# Sur Z : -f_11 + E(1,2)... on vérifie  f_11 - E(2,1) + E(3,1) - E(3,2) + E(1,2) ... plus simplement on calcule
# P = f_11 + E(1,2) - E(3,2) + E(3,1) et on constate P = -1 + 2*y_1 sur Z, donc P = 1 sur F_2.
T, dims = TEMOINS["I3"]()
def E(a, b):
    return padd(padd(pmul({Q(0, (a, a)): 1}, f(T, dims, (b, b))), pmul({Q(0, (b, a)): 1}, f(T, dims, (a, b))), 0, -1),
                padd(pmul({Q(1, (b, b)): 1}, f(T, dims, (a, a))), pmul({Q(1, (a, b)): 1}, f(T, dims, (b, a))), 0, -1), 0, -1)
for (a, b) in [(0, 1), (2, 1), (2, 0)]:
    print(f"E({a+1},{b+1}) développé sur Z = {texte(E(a, b))}")
P = padd(padd(padd(f(T, dims, (0, 0)), E(0, 1)), E(2, 1), 0, -1), E(2, 0))
print("f_11 + E(1,2) - E(3,2) + E(3,1) sur Z =", texte(P))
