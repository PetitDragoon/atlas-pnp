#!/usr/bin/env python3
"""CYC-0088, exploration A : expérience R5 (bibliothèque standard seulement).

Pour de petits n, on construit des circuits qui coïncident avec
f_n(Z) = sum_x c_x Z_{1,x1} ... Z_{n,xn} sur le cube {0,1}^(2n), puis on
calcule ce que lit la branche d'étirement du manuscrit d'OpenAI
(Paper.tex, révision 3344da59) :

  * la composante homogène de degré n de [C] (l. 289-299) ;
  * ses cases « du motif », les coefficients des monômes Z_{1,x1}...Z_{n,xn},
    seules cases que lit la ligne F (l. 742-746) ;
  * l'évaluation de Kronecker de la composante de degré n (l. 517-521).

On compare avec la cible c, en caractéristique 0 (entiers) et sur F_2.
Les coefficients c_x du texte (comptes d'une machine universelle) ne sont pas
explicites : ce sont des paramètres (graine aléatoire, ou tous égaux à 1).

Usage : python3 -I r5_motif.py [--nmax 4] [--graine 7] [--essais 200]
"""
import argparse
import itertools
import random

# ---------------------------------------------------------------- polynômes
# Un polynôme est un dict : tuple d'exposants (longueur 2n) -> coefficient.
# Variable d'indice 2*i + b  <->  Z_{i+1, b}   (i = 0..n-1, b = 0/1).


def red(P, p):
    if p == 0:
        return {m: a for m, a in P.items() if a != 0}
    return {m: a % p for m, a in P.items() if a % p}


def add(P, Q, p, s=1):
    R = dict(P)
    for m, a in Q.items():
        R[m] = R.get(m, 0) + s * a
    return red(R, p)


def mul(P, Q, p):
    R = {}
    for m1, a1 in P.items():
        for m2, a2 in Q.items():
            m = tuple(u + v for u, v in zip(m1, m2))
            R[m] = R.get(m, 0) + a1 * a2
    return red(R, p)


def var(j, N):
    e = [0] * N
    e[j] = 1
    return {tuple(e): 1}


def const(a, N, p):
    return red({(0,) * N: a}, p)


def hom(P, k):
    return {m: a for m, a in P.items() if sum(m) == k}


def degre(P):
    return max((sum(m) for m in P), default=-1)


def evalue(P, pt, p):
    s = 0
    for m, a in P.items():
        t = a
        for u, e in zip(pt, m):
            if e:
                t *= u ** e
        s += t
    return s % p if p else s


# ---------------------------------------------------------------- circuits
# Un circuit est une liste de portes ; on calcule son polynôme formel [C]
# porte par porte, et ses valeurs sur un point par évaluation directe.


class Circuit:
    def __init__(self, N, p):
        self.N, self.p, self.portes = N, p, []

    def _ajoute(self, porte):
        self.portes.append(porte)
        return len(self.portes) - 1

    def v(self, j):
        return self._ajoute(("var", j))

    def k(self, a):
        return self._ajoute(("const", a))

    def plus(self, i, j):
        return self._ajoute(("+", i, j))

    def moins(self, i, j):
        return self._ajoute(("-", i, j))

    def fois(self, i, j):
        return self._ajoute(("*", i, j))

    def taille(self):  # portes arithmétiques seulement
        return sum(1 for g in self.portes if g[0] in "+-*")

    def polynome(self):
        val = []
        for g in self.portes:
            if g[0] == "var":
                val.append(var(g[1], self.N))
            elif g[0] == "const":
                val.append(const(g[1], self.N, self.p))
            elif g[0] == "+":
                val.append(add(val[g[1]], val[g[2]], self.p))
            elif g[0] == "-":
                val.append(add(val[g[1]], val[g[2]], self.p, -1))
            else:
                val.append(mul(val[g[1]], val[g[2]], self.p))
        return val[-1]

    def valeur(self, pt):
        val = []
        p = self.p
        for g in self.portes:
            if g[0] == "var":
                x = pt[g[1]]
            elif g[0] == "const":
                x = g[1]
            elif g[0] == "+":
                x = val[g[1]] + val[g[2]]
            elif g[0] == "-":
                x = val[g[1]] - val[g[2]]
            else:
                x = val[g[1]] * val[g[2]]
            val.append(x % p if p else x)
        return val[-1]

    def copie(self):
        D = Circuit(self.N, self.p)
        D.portes = list(self.portes)
        return D


def circuit_syntaxique(n, c, p):
    """Circuit naïf de f_n : somme des c_x Z_{1,x1}...Z_{n,xn} (taille ~ n 2^n)."""
    C = Circuit(2 * n, p)
    total = None
    for x in itertools.product((0, 1), repeat=n):
        g = C.v(2 * 0 + x[0])
        for i in range(1, n):
            g = C.fois(g, C.v(2 * i + x[i]))
        g = C.fois(C.k(c[x]), g)
        total = g if total is None else C.plus(total, g)
    return C


def carre_en_entree(C, j):
    """Témoin T1 : remplacer l'entrée Z_j par la porte Z_j * Z_j (une porte)."""
    D = Circuit(C.N, C.p)
    D.portes = []
    pos = {}
    w = D.v(j)
    sq = D.fois(w, w)
    for idx, g in enumerate(C.portes):
        if g[0] == "var" and g[1] == j:
            pos[idx] = sq
        elif g[0] in ("var", "const"):
            pos[idx] = D._ajoute(g)
        else:
            pos[idx] = D._ajoute((g[0], pos[g[1]], pos[g[2]]))
    return D


def ajoute_terme_ideal(C, j, Q_vars):
    """Témoin T2 (forme de l'énoncé) : C + (Z_j^2 - Z_j) * prod(Q_vars)."""
    D = C.copie()
    sortie = len(D.portes) - 1
    w = D.v(j)
    t = D.moins(D.fois(w, w), w)
    for q in Q_vars:
        t = D.fois(t, D.v(q))
    D.plus(sortie, t)
    return D


def ajoute_ideal_formes(C, j, formes):
    """C + (Z_j^2 - Z_j) * prod des formes affines données (listes de coeffs)."""
    D = C.copie()
    sortie = len(D.portes) - 1
    w = D.v(j)
    t = D.moins(D.fois(w, w), w)
    for coeffs in formes:
        acc = D.k(coeffs[-1])
        for q, a in enumerate(coeffs[:-1]):
            if a:
                acc = D.plus(acc, D.fois(D.k(a), D.v(q)))
        t = D.fois(t, acc)
    D.plus(sortie, t)
    return D


# ---------------------------------------------------------------- lectures


def motif(n):
    for x in itertools.product((0, 1), repeat=n):
        e = [0] * (2 * n)
        for i, b in enumerate(x):
            e[2 * i + b] = 1
        yield x, tuple(e)


def cube(N):
    return itertools.product((0, 1), repeat=N)


def est_fonctionnel(C, n, c, p):
    for pt in cube(2 * n):
        cible = sum(c[x] * all(pt[2 * i + x[i]] for i in range(n))
                    for x in itertools.product((0, 1), repeat=n))
        if p:
            cible %= p
        if C.valeur(pt) != cible:
            return False
    return True


def lecture_motif(P, n, p):
    """Cases du motif de hom_n([C]) : ce que lit F (l. 742-746)."""
    H = hom(P, n)
    return {x: H.get(e, 0) for x, e in motif(n)}


def somme_de_support(C, n, p):
    """Lu sur les seules valeurs du cube (sorte V), par Möbius sur la face de x :
    somme des coefficients des monômes de support exactement {Z_{i,x_i}}."""
    out = {}
    for x, _ in motif(n):
        s = 0
        for S in itertools.product((0, 1), repeat=n):
            pt = [0] * (2 * n)
            for i in range(n):
                if S[i]:
                    pt[2 * i + x[i]] = 1
            s += (-1) ** (n - sum(S)) * C.valeur(pt)
        out[x] = s % p if p else s
    return out


def somme_de_support_formelle(P, n, p):
    out = {}
    for x, e in motif(n):
        supp = {j for j in range(2 * n) if e[j]}
        s = sum(a for m, a in P.items() if {j for j in range(2 * n) if m[j]} == supp)
        out[x] = s % p if p else s
    return out


def kronecker(H, n, a, p):
    """sum_nu a^{e(nu)} y_nu = H(a^{(n+1)^0}, ..., a^{(n+1)^{2n-1}}) (l. 520)."""
    pt = [a ** ((n + 1) ** j) for j in range(2 * n)]
    return evalue(H, pt, p)


def pliage_par_blocs(C, n, p):
    """Réparation coûteuse : C'' = sum_x C(e_x) Z_{1,x1}...Z_{n,xn}.
    2^n évaluations de C et une somme de 2^n produits : taille ~ 2^n (|C| + n)."""
    c_lu = {}
    for x, e in motif(n):
        c_lu[x] = C.valeur(e)
    D = circuit_syntaxique(n, c_lu, p)
    return D, 2 ** n * (C.taille() + n + 1)


# ---------------------------------------------------------------- expérience


def une_taille(n, c, p, rng, essais, journal):
    nom = "F_2" if p == 2 else "car. 0"
    C = circuit_syntaxique(n, c, p)
    P = C.polynome()
    cible_motif = {x: (c[x] % p if p else c[x]) for x in c}
    assert est_fonctionnel(C, n, c, p)
    assert lecture_motif(P, n, p) == cible_motif
    a = 3  # point de Kronecker entier ; sur F_2 il faudrait une extension (l. 489-495)
    kron_c = kronecker(hom(P, n), n, a, p)

    temoins = [
        ("T1 carre en entree Z_{1,0}", carre_en_entree(C, 0)),
        ("T2 C+(Z10^2-Z10)Z20..Zn0", ajoute_terme_ideal(C, 0, [2 * i for i in range(1, n)])),
        ("T3 C+(Z10^2-Z10)Z20..Z(n-1)0 (deg n)",
         ajoute_terme_ideal(C, 0, [2 * i for i in range(1, n - 1)])),
    ]
    for nom_t, D in temoins:
        PD = D.polynome()
        fonc = est_fonctionnel(D, n, c, p)
        lm = lecture_motif(PD, n, p)
        diff = [x for x in lm if lm[x] != cible_motif[x]]
        sv = somme_de_support(D, n, p)
        sf = somme_de_support_formelle(PD, n, p)
        hom_diff = hom(PD, n) != hom(P, n)
        kr = kronecker(hom(PD, n), n, a, p)
        journal.append(
            f"{nom:6} n={n} {nom_t:38} taille={D.taille():4} deg={degre(PD):2} "
            f"fonctionnel={fonc} hom_n change={hom_diff} "
            f"cases du motif fausses={len(diff):2}/{2**n} "
            f"Kronecker change={(kr != kron_c) if p == 0 else 'n/a'} "
            f"sommes de support (valeurs)=cible:{sv == cible_motif} "
            f"(formelles)=valeurs:{sf == sv}")
        assert fonc and sv == cible_motif and sf == sv
        # Réparation par pliage : tient, mais au coût 2^n.
        R, cout = pliage_par_blocs(D, n, p)
        assert lecture_motif(R.polynome(), n, p) == cible_motif

    # Tests aléatoires du seuil de degré.
    viol_bas = 0
    viol_haut = 0
    N = 2 * n
    for _ in range(essais):
        for k_formes, cible_deg in ((n - 2, "<= n"), (n - 1, "= n+1")):
            if k_formes < 0:
                continue
            j = rng.randrange(N)
            formes = [[rng.randrange(-2, 3) for _ in range(N)] + [rng.randrange(-2, 3)]
                      for _ in range(k_formes)]
            D = ajoute_ideal_formes(C, j, formes)
            PD = D.polynome()
            assert est_fonctionnel(D, n, c, p) if n <= 3 else True
            ok = lecture_motif(PD, n, p) == cible_motif
            if cible_deg == "<= n":
                assert degre(PD) <= max(n, degre(P))
                viol_bas += (not ok)
            else:
                viol_haut += (not ok)
    journal.append(
        f"{nom:6} n={n} perturbations aléatoires (Z_j^2-Z_j)*prod formes affines : "
        f"degré <= n -> cases du motif fausses dans {viol_bas}/{essais} essais ; "
        f"degré n+1 -> fausses dans {viol_haut}/{essais} essais")
    return viol_bas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=4)
    ap.add_argument("--graine", type=int, default=7)
    ap.add_argument("--essais", type=int, default=200)
    ap.add_argument("--uns", action="store_true", help="c_x = 1 pour tout x")
    args = ap.parse_args()
    rng = random.Random(args.graine)
    journal = []
    total_bas = 0
    for p in (0, 2):
        for n in range(2, args.nmax + 1):
            c = {x: (1 if args.uns else rng.randrange(1, 9))
                 for x in itertools.product((0, 1), repeat=n)}
            total_bas += une_taille(n, c, p, rng, args.essais, journal)
    for ligne in journal:
        print(ligne)
    print()
    print("Budget du texte face à la réparation par pliage (log2 des tailles) :")
    for sigma in (0.5, 0.25, 0.1):
        for n in (10**3, 10**6, 10**9):
            print(f"  sigma={sigma:<5} n={n:>10}  log2 budget = n^sigma = {n**sigma:12.1f}"
                  f"   log2 pliage >= n = {n:>10}")
    print()
    print("Verdict du seuil de degré :",
          "aucune violation pour deg <= n" if total_bas == 0 else f"{total_bas} violations !")


if __name__ == "__main__":
    main()
