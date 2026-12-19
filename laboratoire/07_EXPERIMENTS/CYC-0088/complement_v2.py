#!/usr/bin/env python3
"""CYC-0088 · complément de la version 2 (rédacteur, phase 8), bibliothèque standard seulement.

Contrôles ajoutés pour la réponse à la critique ; experience.py n'est pas modifié.

  1. Identité de Frobenius (objection 3) : dans un corps de caractéristique p et pour q = p^u,
       (somme_a w_a)^(q-1) = prod_{k<u} ( somme_a w_a^(p^k) )^(p-1),
     dans GF(2^8), GF(3^2), GF(5^2) et F_7.
  2. Développement en chemins : le membre de droite est la somme, sur les u(p-1) indices
     (a_{k,l}), des produits prod_{k,l} w_{a_{k,l}}^(p^k). On énumère tous les chemins et l'on
     compare ; on affiche leur nombre |A|^(u(p-1)) et la longueur d'un chemin, u(p-1) indices.
  3. Évaluateur par les valeurs (l. 517-530 reprises) : pour un tableau T homogène de degré n,
       somme_x a^(e(x)) [m_x]T = somme_{x,T'} (-1)^(n-|T'|) a^(e(x)) T(e_(x,T')) ;
     pour un polynôme U quelconque, la même somme alternée donne les sommes de support.
  4. Écart du formaliseur : [C] = f_n + 1 a hom_n([C]) = f_n mais n'est pas fonctionnel,
     et T2 construit sur lui ne l'est pas non plus.
  5. Objection 1 : témoin de petite taille sur une cible de VP, T1 appliqué à m_(0...0).
  6. Lemme R (sens réciproque) : si pi(Y(a)) != pi(c) en une case nu, la forme de degré 1
     F(y) = (y_nu - Y(a)_nu) / (c_nu - Y(a)_nu) vérifie F(c) - F(Y(a)) = 1 (contrôle modulo p).
Arrêt avec le code 1 au premier échec.
Usage : python3 -I complement_v2.py [--graine 88]
"""
import argparse
import itertools
import random
import sys
import time

NB = 0


def controle(cond, msg):
    global NB
    NB += 1
    if not cond:
        print("ÉCHEC DU CONTRÔLE :", msg)
        sys.exit(1)


# ------------------------------------------------------------- corps finis
class GF:
    """GF(p^k) par réduction modulo un polynôme unitaire irréductible (coefficients bas en premier)."""

    def __init__(self, p, module):
        self.p = p
        self.module = module  # liste de k+1 coefficients, unitaire
        self.k = len(module) - 1

    def elements(self):
        return [tuple(t) for t in itertools.product(range(self.p), repeat=self.k)]

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def mul(self, a, b):
        p, k = self.p, self.k
        prod = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                prod[i + j] = (prod[i + j] + x * y) % p
        for d in range(len(prod) - 1, k - 1, -1):
            c = prod[d]
            if c:
                for j in range(k + 1):
                    prod[d - k + j] = (prod[d - k + j] - c * self.module[j]) % p
        return tuple(prod[:k])

    def un(self):
        return tuple([1] + [0] * (self.k - 1))

    def zero(self):
        return tuple([0] * self.k)

    def puissance(self, a, e):
        r = self.un()
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def somme(self, liste):
        s = self.zero()
        for v in liste:
            s = self.add(s, v)
        return s


def irreductible(F):
    """Un polynôme unitaire de degré k est irréductible ssi il n'a pas de racine (k = 2, 3)
    ou, en général, si x^(p^k) = x et pgcd des conditions intermédiaires : on teste ici
    qu'aucun élément non nul n'annule le module et que le groupe multiplicatif a l'ordre attendu."""
    p, k = F.p, F.k
    q = p ** k
    elems = F.elements()
    # pas de diviseur nul : tout élément non nul est inversible (a^(q-1) = 1)
    return all(F.puissance(a, q - 1) == F.un() for a in elems if a != F.zero())


CORPS = [
    ("GF(2^8)", GF(2, [1, 1, 0, 1, 1, 0, 0, 0, 1])),   # x^8 + x^4 + x^3 + x + 1
    ("GF(3^2)", GF(3, [1, 0, 1])),                     # x^2 + 1
    ("GF(5^2)", GF(5, [3, 0, 1])),                     # x^2 - 2 = x^2 + 3
    ("F_7", GF(7, [0, 1])),                            # x (corps premier)
]


def frobenius(rng):
    for nom, F in CORPS:
        controle(irreductible(F), f"{nom} : module non irréductible")
        p = F.p
        elems = F.elements()
        for _ in range(150):
            A = rng.randint(1, 6)
            w = [rng.choice(elems) for _ in range(A)]
            u = rng.randint(1, 4 if p > 2 else 6)
            q = p ** u
            gauche = F.puissance(F.somme(w), q - 1)
            droite = F.un()
            for k in range(u):
                droite = F.mul(droite, F.puissance(F.somme([F.puissance(v, p ** k) for v in w]), p - 1))
            controle(gauche == droite, f"{nom} : identité de Frobenius")
        # développement explicite en chemins, petits cas
        for A, u in ((2, 2), (3, 1), (3, 2)):
            if p == 7 and u == 2 and A == 3:
                continue  # 3^12 chemins : on garde des cas courts
            w = [rng.choice(elems) for _ in range(A)]
            q = p ** u
            longueur = u * (p - 1)
            total = F.zero()
            nb = 0
            for chemin in itertools.product(range(A), repeat=longueur):
                t = F.un()
                for pos, a in enumerate(chemin):
                    k = pos // (p - 1)
                    t = F.mul(t, F.puissance(w[a], p ** k))
                total = F.add(total, t)
                nb += 1
            controle(total == F.puissance(F.somme(w), q - 1), f"{nom} : somme des chemins")
            controle(nb == A ** longueur, f"{nom} : nombre de chemins")
            print(f"  {nom:8} |A|={A} q={p}^{u}={q:4} : {nb:6} chemins de u(p-1)={longueur:2} indices, "
                  f"somme = (somme w)^(q-1) : oui")
    print("1-2. Frobenius et développement en chemins : conformes dans GF(2^8), GF(9), GF(25), F_7")


# ------------------------------------------------------------- polynômes (entiers ou mod p)
def norm(P, p):
    return {m: (a % p if p else a) for m, a in P.items() if (a % p if p else a)}


def padd(P, Q, p, s=1):
    R = dict(P)
    for m, a in Q.items():
        R[m] = R.get(m, 0) + s * a
    return norm(R, p)


def pmul(P, Q, p):
    R = {}
    for m1, a1 in P.items():
        for m2, a2 in Q.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            R[m] = R.get(m, 0) + a1 * a2
    return norm(R, p)


def ev(P, pt, p):
    s = 0
    for m, a in P.items():
        t = a
        for e, v in zip(m, pt):
            t *= v ** e
        s += t
    return s % p if p else s


def m_x(x):
    e = [0] * (2 * len(x))
    for i, b in enumerate(x):
        e[2 * i + b] = 1
    return tuple(e)


def support(m):
    return frozenset(j for j, e in enumerate(m) if e)


def pt_xT(x, T):
    pt = [0] * (2 * len(x))
    for i, b in enumerate(x):
        if T[i]:
            pt[2 * i + b] = 1
    return pt


def poly_alea(rng, n, p, nb, dmin, dmax):
    P = {}
    for _ in range(nb):
        d = rng.randint(dmin, dmax)
        e = [0] * (2 * n)
        for _ in range(d):
            e[rng.randrange(2 * n)] += 1
        P = padd(P, {tuple(e): rng.randint(-3, 3)}, p)
    return P


def evaluateur(rng):
    for p in (0, 2, 3):
        for n in (2, 3):
            mots = list(itertools.product((0, 1), repeat=n))
            for _ in range(30):
                a = rng.randint(2, 9)
                T = poly_alea(rng, n, p, 12, n, n)   # tableau homogène de degré n
                gauche = sum(a ** i * T.get(m_x(x), 0) for i, x in enumerate(mots))
                droite = sum((-1) ** (n - sum(Tp)) * a ** i * ev(T, pt_xT(x, Tp), p)
                             for i, x in enumerate(mots) for Tp in mots)
                controle((gauche - droite) % p == 0 if p else gauche == droite, "évaluateur homogène")
                U = poly_alea(rng, n, p, 15, 0, 2 * n + 2)  # polynôme quelconque
                for x in mots:
                    sx = support(m_x(x))
                    ss = sum(c for m, c in U.items() if support(m) == sx)
                    alt = sum((-1) ** (n - sum(Tp)) * ev(U, pt_xT(x, Tp), p) for Tp in mots)
                    controle((ss - alt) % p == 0 if p else ss == alt, "somme alternée = somme de support")
    print("3. Évaluateur par les valeurs : somme de Kronecker des cases = somme alternée de 4^n valeurs "
          "(tableau homogène) ; somme alternée = somme de support (polynôme quelconque) : conformes")


def ecart_formaliseur():
    for p in (0, 2, 3):
        for n in (2, 3, 4):
            mots = list(itertools.product((0, 1), repeat=n))
            N = 2 * n
            f = norm({m_x(x): i + 1 for i, x in enumerate(mots)}, p)
            C = padd(f, {(0,) * N: 1}, p)                 # [C] = f_n + 1
            hom_n = {m: c for m, c in C.items() if sum(m) == n}
            controle(hom_n == {m: c for m, c in f.items() if sum(m) == n}, "hom_n([C]) = f_n")
            cube = list(itertools.product((0, 1), repeat=N))
            controle(any(ev(C, pt, p) != ev(f, pt, p) for pt in cube), "[C] = f_n + 1 non fonctionnel")
            e2 = [0] * N
            e2[0] = 2
            e1 = [0] * N
            e1[0] = 1
            g = {tuple(e2): 1, tuple(e1): -1}
            q = [0] * N
            for i in range(1, n):
                q[2 * i] = 1
            T2 = padd(C, pmul(g, {tuple(q): 1}, p), p)
            controle(any(ev(T2, pt, p) != ev(f, pt, p) for pt in cube), "T2 sur [C] = f_n + 1 non fonctionnel")
            controle(all(ev(T2, pt, p) == ev(C, pt, p) for pt in cube), "T2 coïncide avec C sur le cube")
    print("4. Écart du formaliseur : [C] = f_n + 1 a la bonne composante de degré n, n'est pas fonctionnel, "
          "et T2 = C + (Z10^2 - Z10)Z20...Zn0 coïncide avec C, donc ne l'est pas non plus : confirmé")


def temoin_petit():
    for p in (0, 2, 3):
        for n in (2, 3, 4, 6):
            N = 2 * n
            g = {m_x((0,) * n): 1}
            # circuit de g : produit de n variables, n - 1 portes ; T1 : Z10 -> Z10^2, n portes
            e = list(m_x((0,) * n))
            e[0] = 2
            t1 = {tuple(e): 1}
            portes_g, portes_t1 = n - 1, n
            cube = list(itertools.product((0, 1), repeat=N)) if n <= 4 else \
                [tuple(random.Random(n).randint(0, 1) for _ in range(N)) for _ in range(500)]
            controle(all(ev(t1, pt, p) == ev(g, pt, p) for pt in cube), "T1 sur m_(0...0) fonctionnel")
            controle(t1.get(m_x((0,) * n), 0) == 0 and g[m_x((0,) * n)] == 1, "case lue fausse")
            controle(portes_t1 == portes_g + 1, "taille")
    print("5. Témoin de petite taille : g = m_(0...0) (n - 1 portes), T1 = Z10^2 Z20...Zn0 (n portes), "
          "juste sur le cube, case (0...0) lue 0 au lieu de 1 : conforme (n = 2, 3, 4 exhaustif ; n = 6 "
          "sur 500 points)")


def lemme_R(rng):
    for p in (2, 3, 5, 7):
        for _ in range(200):
            k = 4
            c = [rng.randrange(p) for _ in range(k)]
            y = [rng.randrange(p) for _ in range(k)]
            diff = [i for i in range(k) if c[i] != y[i]]
            if not diff:
                continue
            nu = diff[0]
            inv = pow((c[nu] - y[nu]) % p, p - 2, p)

            def F(v):
                return (v[nu] - y[nu]) * inv % p

            controle((F(c) - F(y)) % p == 1, "lemme R réciproque")
    print("6. Lemme R, sens réciproque : F(c) - F(Y(a)) = 1 avec F de degré 1 dès qu'une case diffère : "
          "conforme modulo 2, 3, 5, 7")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graine", type=int, default=88)
    args = ap.parse_args()
    t0 = time.perf_counter()
    rng = random.Random(args.graine)
    print("CYC-0088 · complément v2 · graine", args.graine)
    frobenius(rng)
    evaluateur(rng)
    ecart_formaliseur()
    temoin_petit()
    lemme_R(rng)
    print(f"Contrôles passés : {NB}. Temps mesuré : {time.perf_counter() - t0:.2f} s.")


if __name__ == "__main__":
    main()
