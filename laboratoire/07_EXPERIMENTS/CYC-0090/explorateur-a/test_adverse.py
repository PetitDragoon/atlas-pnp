"""Tests adverses du certificateur : il doit retrouver le rang de vecteurs
construits exprès avec 2 ou 3 termes (coefficients de Z[i] tirés au hasard,
graine fixe), et ne pas annoncer de rang <= 3 pour un vecteur générique.

* trois bits : 6 vecteurs de rang <= 3 (groupe trivial : les 1080 termes
  servent de g1) ;
* quatre bits : 6 vecteurs de rang <= 2 ;
* quatre bits : un vecteur de rang <= 3 dont un terme est mis en tête de la
  liste des représentants (contrôle du chemin « candidat -> exact ») ;
* trois bits : 3 vecteurs aléatoires à coefficients entiers (rang >= 4 attendu).
"""
import random
from stab import to_gauss
from certif import Certifier

random.seed(20261207)


def combo(cert, idxs, coefs):
    N = cert.N
    out = [(0, 0)] * N
    for j, (a, b) in zip(idxs, coefs):
        g = to_gauss(cert.states[j])
        out = [(o[0] + a * x - b * y, o[1] + a * y + b * x) for o, (x, y) in zip(out, g)]
    return out


def rc():
    while True:
        a, b = random.randint(-3, 3), random.randint(-3, 3)
        if (a, b) != (0, 0):
            return (a, b)


if __name__ == "__main__":
    c3 = Certifier(3)
    for t in range(6):
        idxs = random.sample(range(len(c3.states)), 3)
        psi = combo(c3, idxs, [rc() for _ in range(3)])
        if c3.rank_le1(psi):
            r = 1
        elif c3.rank_le2(psi)[1]:
            r = 2
        else:
            nm, ex = c3.rank_le3(psi, list(range(len(c3.states))), max_exact=1)
            r = 3 if ex else ">=4"
        print(f"3 bits, test {t} : termes {idxs} -> rang trouvé {r} (attendu <= 3)")
    c4 = Certifier(4)
    for t in range(6):
        idxs = random.sample(range(len(c4.states)), 2)
        psi = combo(c4, idxs, [rc() for _ in range(2)])
        nm, ex = c4.rank_le2(psi)
        print(f"4 bits, test {t} : termes {idxs} -> écritures exactes en 2 termes : {len(ex)} (attendu >= 1)")
    idxs = random.sample(range(len(c4.states)), 3)
    psi = combo(c4, idxs, [rc() for _ in range(3)])
    nm, ex = c4.rank_le3(psi, [idxs[1]], max_exact=3)
    print(f"4 bits, rang 3 construit {idxs}, g1 = {idxs[1]} : exacts {ex} (attendu : le triplet)")
    for t in range(3):
        psi = [(random.randint(-5, 5), random.randint(-5, 5)) for _ in range(8)]
        r1 = bool(c3.rank_le1(psi))
        r2 = bool(c3.rank_le2(psi)[1])
        nm, ex = c3.rank_le3(psi, list(range(len(c3.states))), max_exact=1)
        print(f"3 bits, vecteur aléatoire {t} : rang<=1 {r1}, rang<=2 {r2}, rang<=3 {bool(ex)} (attendu : False partout)")
