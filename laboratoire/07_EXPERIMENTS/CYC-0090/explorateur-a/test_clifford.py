"""Test adverse par invariance de Clifford.

Un unitaire de Clifford sur le bit z envoie terme élémentaire sur terme
élémentaire, donc R(C_2 (x) phi) = R(C_2 (x) U phi).  Le groupe de Clifford
à un bit agit sur phi = (1, alpha) par le groupe octaédral (24 éléments)
engendré par alpha -> i alpha, 1/alpha, (1-alpha)/(1+alpha).
Le certificateur, appliqué à chaque vecteur de l'orbite, doit rendre le
même rang : 4 sur l'orbite de alpha = 4/3, 3 sur l'orbite de alpha = 2.
Les vecteurs sont mis à l'échelle dans Z[i]."""
from fractions import Fraction
from math import lcm
from certif import Certifier
from contractions4 import tensor, C2


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def orbit(alpha):
    INF = "inf"
    def act(a, w):
        if a == INF:
            return {"S": INF, "X": (Fraction(0), Fraction(0)), "H": (Fraction(-1), Fraction(0))}[w]
        if w == "S":
            return (-a[1], a[0])
        if w == "X":
            return INF if a == (0, 0) else ginv(a)
        den = (1 + a[0], a[1])
        return INF if den == (0, 0) else gmul((1 - a[0], -a[1]), ginv(den))
    orb = {alpha}
    front = [alpha]
    while front:
        new = []
        for a in front:
            for w in "SXH":
                b = act(a, w)
                if b not in orb:
                    orb.add(b)
                    new.append(b)
        front = new
    return orb


def vec(alpha):
    if alpha == "inf":
        return [(0, 0), (1, 0)]
    d = lcm(alpha[0].denominator, alpha[1].denominator)
    return [(d, 0), (int(alpha[0] * d), int(alpha[1] * d))]


if __name__ == "__main__":
    cert = Certifier(3)
    allg = list(range(len(cert.states)))
    for a0, attendu in [((Fraction(4, 3), Fraction(0)), 4), ((Fraction(2), Fraction(0)), 3)]:
        orb = orbit(a0)
        res = {}
        for a in orb:
            psi = tensor(C2, vec(a))
            if cert.rank_le2(psi)[1]:
                r = 2
            else:
                nm, ex = cert.rank_le3(psi, allg, max_exact=1)
                r = 3 if ex else 4
            res[r] = res.get(r, 0) + 1
        print(f"orbite de alpha = {a0[0]} : {len(orb)} valeurs ; rangs obtenus {res} ; attendu : tous {attendu}")
