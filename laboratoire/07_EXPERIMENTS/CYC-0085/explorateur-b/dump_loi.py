"""CYC-0085, explorateur B : loi complète du profil (degrés 2 et 3) sous
l'uniforme de E_j à n = 4, écrite dans loi_profil_n4.csv (j, profil, effectif,
|E_j|). Le profil est l'entier dont le bit i est le coefficient du i-ème monôme
de degré 2 ou 3, monômes rangés par masque croissant (Profil.mons)."""
from commun import charger, Profil
C, J = charger(4)
P = Profil(4)
with open("loi_profil_n4.csv", "w") as fh:
    fh.write("# monomes (masques) : " + " ".join(str(x) for x in P.mons) + "\n")
    fh.write("j,profil,effectif,taille_Ej\n")
    for j in range(J + 1):
        cnt = {}
        for f, c in C.items():
            if c <= j:
                s = P.pi(f)
                cnt[s] = cnt.get(s, 0) + 1
        T = sum(cnt.values())
        for s in range(1 << P.nbits):
            fh.write(f"{j},{s},{cnt.get(s, 0)},{T}\n")
print("ok")
