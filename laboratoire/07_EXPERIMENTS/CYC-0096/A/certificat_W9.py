"""Contrôle exact du certificat de degré 9 de W (tableau 9 de Xie 2026, lemme A.4),
réécrit dans les variables et la convention d'indices de l'énoncé CYC-0096.

Xie : S_{alpha i j} (tranches I2, J2), variables a_{r,alpha}, b_{r,i}, c_{r,j}.
Énoncé : W = e1e1e2 + e1e2e1 + e2e1e1 (indices 0/1 ici). S devient W en échangeant 0 <-> 1 dans le
troisième mode : a_{r,al} = V^(0)_{al,r}, b_{r,i} = V^(1)_{i,r}, c_{r,j} = V^(2)_{1-j,r}, F_{al,i,j} = f_{(al,i,1-j)}.
Le multiplicateur d'une ligne est kappa*A(p,q), A(p,q) = (p^(1) q^(2) + p^(2) q^(1))/2.
"""
from fractions import Fraction
from commun import padd, pmul, pscal, deg, f, tens_W
import sys

ROWS = [(-1,"1","1",(1,0,1)),(4,"1","a1b1c1",(0,0,1)),(-2,"1","a1b0c1",(0,1,1)),
(2,"1","a0a1b0b1c1^2",(1,0,1)),(-2,"1","a0a1b0^2c1^2",(0,1,0)),(2,"1","a0a1b0^2c1^2",(1,0,0)),
(-2,"1","a0a1b0^2c1^2",(1,1,1)),(2,"1","a0a1b0^2c0c1",(0,1,1)),(-2,"1","a0a1b0^2c0c1",(1,0,1)),
(4,"1","a0^2b0^2c1^2",(1,1,0)),(-4,"1","a0^2b0^2c0c1",(1,1,1)),(2,"a1b1c1","a1b0c1",(0,0,1)),
(4,"a1b1c1","a0b0c1",(0,0,0)),(-4,"a1b1c0","a0b0c1",(0,0,1)),(2,"a1b0c1","a1b0c1",(0,0,0)),
(-2,"a1b0c1","a1b0c1",(0,1,1)),(-2,"a1b0c1","a1b0c0",(0,0,1)),(-2,"a1b0c1","a0b1c1",(0,0,0)),
(2,"a1b0c1","a0b1c0",(0,0,1))]

def lire(txt):
    if txt == "1":
        return []
    out, i = [], 0
    while i < len(txt):
        L, k = txt[i], int(txt[i + 1]); i += 2; e = 1
        if i < len(txt) and txt[i] == "^":
            e = int(txt[i + 1]); i += 2
        out.append((L, k, e))
    return out

def var_enonce(L, k, r):
    if L == "a": return (0, k, r)
    if L == "b": return (1, k, r)
    return (2, 1 - k, r)          # c : échange 0 <-> 1

def mono(spec, r):
    m = []
    for L, k, e in spec:
        m += [var_enonce(L, k, r)] * e
    return tuple(sorted(m))

def main():
    T, dims = tens_W()
    total, dmax, entiers, equilibre = {}, 0, True, True
    for kappa, p, q, (al, i, j) in ROWS:
        pp, qq = lire(p), lire(q)
        A = {}
        for m in (tuple(sorted(mono(pp, 0) + mono(qq, 1))), tuple(sorted(mono(pp, 1) + mono(qq, 0)))):
            A[m] = A.get(m, 0) + Fraction(kappa, 2)
        A = {m: c for m, c in A.items() if c}
        entiers &= all(c.denominator == 1 for c in A.values())
        for m in A:   # équilibre : à chaque étiquette, même degré dans les trois modes
            for r in (0, 1):
                ds = [sum(1 for v in m if v[2] == r and v[0] == t) for t in range(3)]
                equilibre &= (len(set(ds)) == 1)
        J = (al, i, 1 - j)
        prod_ = pmul(A, f(T, dims, J))
        dmax = max(dmax, deg(prod_))
        total = padd(total, prod_)
    print("somme des 19 produits :", total)
    print("vaut exactement 1 :", total == {(): 1})
    print("multiplicateurs à coefficients entiers :", entiers)
    print("multiplicateurs équilibrés :", equilibre)
    print("degré maximal des produits g*f :", dmax)
    ok = total == {(): 1} and entiers and dmax == 9
    print("VERDICT :", "certificat de degré 9 sur Z, donc sur tout corps" if ok else "ÉCHEC")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
