"""CYC-0073 · La réduction de #3-SAT au comptage sur le cercle, éprouvée sur de petites formules.

Construction (littérature du cycle) : pour une 3-CNF sur x_1..x_v, le cercle porte les groupes
x_1, u_1, v_1, x_2, u_2, v_2, ... Chaque occurrence d'une variable reçoit sa propre position ; deux
copies successives d'une même variable sont à ℓ pas l'une de l'autre, deux groupes voisins à un pas.
Les clauses de la formule lisent une copie par littéral ; la clause (¬u ∨ ¬u ∨ ¬u) sur les trois copies
de u_i et la clause (v ∨ v ∨ v) sur celles de v_i forcent u_i = 0 et v_i = 1 quand les copies coïncident.
Toutes les fenêtres de trois positions consécutives du cercle doivent contenir les deux valeurs.

Z(ℓ) est le nombre de mots du cercle, calculé ici exactement par programmation dynamique, en entiers.
Affirmation éprouvée : Z(ℓ) = Σ c_μ μ^ℓ, les μ étant des produits de s valeurs propres de la matrice
de transfert (s = nombre d'écarts internes), et Z(0) = Σ c_μ est le nombre de modèles de la formule.
Les produits possibles sont ±φ^e·ω^j avec |e| ≤ s ; ils sont les racines du polynôme entier
    P(X) = (X^6 − 1) · Π_{e=1..s} (X^12 − L_{6e}·X^6 + 1),   L_k nombre de Lucas,
de terme constant −1. La récurrence Σ p_i Z(i) = 0 donne donc Z(0) = Σ_{i≥1} p_i Z(i), en entiers exacts.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0073/interpolation.py
"""
import itertools, sys


def lucas(k):
    a, b = 2, 1
    for _ in range(k): a, b = b, a + b
    return a


def polynome(s):
    p = [-1, 0, 0, 0, 0, 0, 1]                                    # X^6 − 1, coefficients du degré 0 au degré 6
    for e in range(1, s + 1):
        q = [1, 0, 0, 0, 0, 0, -lucas(6 * e), 0, 0, 0, 0, 0, 1]   # X^12 − L_{6e} X^6 + 1
        r = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q):
                    if b: r[i + j] += a * b
        p = r
    return p


def cercle(formule, v, ell):
    """Positions et clauses du cercle pour l'écart ell ≥ 1. formule : liste de clauses [(variable, signe)]*3."""
    occurrences = {("x", i): [] for i in range(v)}
    for c, clause in enumerate(formule):
        for k, (i, signe) in enumerate(clause): occurrences[("x", i)].append((c, signe))
    clauses = [[] for _ in formule]; position = 0; ecarts_internes = 0
    for i in range(v):
        for nom in ("x", "u", "v"):
            if nom == "x": copies = occurrences[("x", i)]
            else:
                clauses.append([]); copies = [(len(clauses) - 1, 0 if nom == "u" else 1)] * 3
            assert copies, "chaque variable doit avoir au moins une occurrence"
            for k, (c, signe) in enumerate(copies):
                if k: position += ell; ecarts_internes += 1
                clauses[c].append((position, signe))
            position += 1
    return position, clauses, ecarts_internes


def compter(n, clauses):
    """Nombre de mots de n bits : fenêtres « pas tous égaux » sur le cercle et toutes les clauses satisfaites."""
    lit = {}
    for c, clause in enumerate(clauses):
        for pos, signe in clause: lit[pos] = (c, signe)
    plein = (1 << len(clauses)) - 1; total = 0
    for b0, b1 in itertools.product((0, 1), repeat=2):
        f = 0
        for pos, b in ((0, b0), (1, b1)):
            if pos in lit and lit[pos][1] == b: f |= 1 << lit[pos][0]
        etats = {(b0, b1, f): 1}
        for pos in range(2, n):
            nouveaux = {}; cs = lit.get(pos)
            for (a, b, f), nb in etats.items():
                for c in (0, 1):
                    if a == b == c: continue
                    g = f | (1 << cs[0]) if cs and cs[1] == c else f
                    cle = (b, c, g); nouveaux[cle] = nouveaux.get(cle, 0) + nb
            etats = nouveaux
        for (a, b, f), nb in etats.items():
            if f == plein and not (a == b == b0) and not (b == b0 == b1): total += nb
    return total


def modeles(formule, v):
    return sum(all(any(x[i] == s for i, s in clause) for clause in formule) for x in itertools.product((0, 1), repeat=v))


FORMULES = {
    "x ∨ x ∨ x": (1, [[(0, 1)] * 3]),
    "x ∨ ¬x ∨ x": (1, [[(0, 1), (0, 0), (0, 1)]]),
    "x₁ ∨ x₂ ∨ x₂": (2, [[(0, 1), (1, 1), (1, 1)]]),
    "x₁ ∨ ¬x₂ ∨ ¬x₂": (2, [[(0, 1), (1, 0), (1, 0)]]),
    "(x ∨ x ∨ x) ∧ (¬x ∨ ¬x ∨ ¬x), insatisfaisable": (1, [[(0, 1)] * 3, [(0, 0)] * 3]),
}


def main(noms):
    for nom in noms:
        v, formule = FORMULES[nom]
        n1, clauses1, s = cercle(formule, v, 1); p = polynome(s); degre = len(p) - 1
        assert p[0] == -1
        z = {}
        for ell in range(1, degre + 1):
            n, clauses, _ = cercle(formule, v, ell); z[ell] = compter(n, clauses)
        z0 = sum(p[i] * z[i] for i in range(1, degre + 1))
        print(f"{nom}\n   écarts internes s = {s}, degré de la récurrence = {degre}, cercle de {n1} à {n} positions")
        print(f"   Z(1), Z(2), Z(3) = {z[1]}, {z[2]}, {z[3]} ; Z(0) par la récurrence = {z0} ; modèles de la formule = {modeles(formule, v)}"
              f" ; accord : {z0 == modeles(formule, v)}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or list(FORMULES))
