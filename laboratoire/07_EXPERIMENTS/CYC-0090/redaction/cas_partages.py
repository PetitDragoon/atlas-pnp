"""CYC-0090, rédaction (réponse à la critique, objection O2) : paires de clauses qui partagent des variables.

1. Identités à trois termes relevées par le contradicteur, vérifiées sur toutes les valeurs en rationnels exacts,
   chaque terme testé élémentaire (réel) par elementaire.py.
2. Minoration R >= 3 pour chacune : une contraction à trois bits (corollaire 1.5, poids parmi les six formes
   (1,0), (0,1), (1,1), (1,-1), (1,i), (1,-i)) dont on certifie qu'elle n'a aucune écriture à 1 ou 2 termes
   (lemme 1.8 (c), sans symétrie, 1 080 termes ; décisions modulo P exactes par le lemme 1.7, borne vérifiée).
3. Inclusion-exclusion : nombre de termes non nuls du développement de (1 - d1)(1 - d2) pour chaque paire.
Sortie : sortie_cas_partages.txt.
"""
from fractions import Fraction
from itertools import product

from termes import termes, vers_mod, P, I_MOD
from rang import fabrique_cle
from elementaire import est_multiple_de_terme

NOMS = "abcde"


def lit(z, v):
    return (z >> NOMS.index(v)) & 1


def clause(z, litteraux):
    """litteraux : liste de (variable, signe) ; signe +1 : x, -1 : non x."""
    return 1 if any((lit(z, v) == 1) == (s == 1) for v, s in litteraux) else 0


def ind(z, conditions):
    """Indicatrice de {variable = valeur pour chaque condition} : sous-espace affine."""
    return 1 if all(lit(z, v) == val for v, val in conditions) else 0


CAS = [
    ("S1op (a v b v c)(~c v d v e)", 5, [[("a", 1), ("b", 1), ("c", 1)], [("c", -1), ("d", 1), ("e", 1)]],
     [(1, []), (-1, [("a", 0), ("b", 0), ("c", 0)]), (-1, [("c", 1), ("d", 0), ("e", 0)])]),
    ("S2 (a v b v c)(c v d)", 4, [[("a", 1), ("b", 1), ("c", 1)], [("c", 1), ("d", 1)]],
     [(1, []), (-1, [("c", 0), ("d", 0)]), (-1, [("a", 0), ("b", 0), ("c", 0), ("d", 1)])]),
    ("S2op (a v b v c)(~c v d)", 4, [[("a", 1), ("b", 1), ("c", 1)], [("c", -1), ("d", 1)]],
     [(1, []), (-1, [("a", 0), ("b", 0), ("c", 0)]), (-1, [("c", 1), ("d", 0)])]),
    ("S3 (a v b v c)(b v c v d)", 4, [[("a", 1), ("b", 1), ("c", 1)], [("b", 1), ("c", 1), ("d", 1)]],
     [(1, []), (-1, [("b", 0), ("c", 0)]), (1, [("a", 1), ("b", 0), ("c", 0), ("d", 1)])]),
]

W6 = [(1, 0), (0, 1), (1, 1), (1, -1), (1, "i"), (1, "-i")]


def poids(w):
    return {1: 1, 0: 0, -1: -1, "i": complex(0, 1), "-i": complex(0, -1)}[w]


def contracte(vals, n, gardees, poids_autres):
    """vals : liste de 2^n entiers ; gardees : 3 variables gardées (indices) ; poids_autres : dict var -> (w0, w1).
    Renvoie la fonction sur 3 bits, à valeurs entiers de Gauss (complex à parties entières, exactes ici)."""
    out = [0] * 8
    for z in range(2 ** n):
        u = sum(((z >> g) & 1) << k for k, g in enumerate(gardees))
        c = 1
        for v, (w0, w1) in poids_autres.items():
            c *= poids(w1) if (z >> v) & 1 else poids(w0)
        out[u] += c * vals[z]
    return out


def vers_mod_gauss(vec):
    r = []
    for x in vec:
        x = complex(x)
        re, im = int(x.real), int(x.imag)
        assert complex(re, im) == x
        r.append((re + im * I_MOD) % P)
    return r


def rang_au_moins_3(cible_mod, TM):
    for t in TM:
        if fabrique_cle([t])(cible_mod) is None:
            return False  # rang 1
    for g1 in TM:
        cle1 = fabrique_cle([cible_mod, g1])
        cle2 = fabrique_cle([g1])
        for t in TM:
            if cle1(t) is None and cle2(t) is not None:
                return False  # écriture à 2 termes
    return True


def main():
    T3 = termes(3)
    TM = [vers_mod(t) for t in T3]
    for nom, n, clauses, ident in CAS:
        N = 2 ** n
        f = [clause(z, clauses[0]) * clause(z, clauses[1]) for z in range(N)]
        s = [sum(c * ind(z, cond) for c, cond in ident) for z in range(N)]
        elem = all(est_multiple_de_terme([(Fraction(ind(z, cond)), 0) for z in range(N)], reel=True) for _, cond in ident)
        # inclusion-exclusion : (1 - d1)(1 - d2) = 1 - d1 - d2 + d1 d2 ; d1 d2 nul si les zéros sont disjoints
        zeros1 = [1 - clause(z, clauses[0]) for z in range(N)]
        zeros2 = [1 - clause(z, clauses[1]) for z in range(N)]
        nb_ie = 3 + (1 if any(a and b for a, b in zip(zeros1, zeros2)) else 0)
        print(f"{nom} : identité à {len(ident)} termes sur les {N} points : {f == s} ; termes élémentaires réels : {elem} ;"
              f" inclusion-exclusion : {nb_ie} termes non nuls")
        # minoration : chercher une contraction à 3 bits de rang >= 3
        trouve = None
        for gardees in __import__("itertools").combinations(range(n), 3):
            autres = [v for v in range(n) if v not in gardees]
            for ws in product(W6, repeat=len(autres)):
                g = contracte(f, n, gardees, dict(zip(autres, ws)))
                if all(x == 0 for x in g):
                    continue
                norme2 = sum(abs(complex(x)) ** 2 for x in g)
                assert norme2 * 8 ** 2 < P  # borne de Hadamard pour les mineurs d'ordre <= 3
                if rang_au_moins_3(vers_mod_gauss(g), TM):
                    trouve = (tuple(NOMS[v] for v in gardees), {NOMS[v]: w for v, w in zip(autres, ws)}, g)
                    break
            if trouve:
                break
        if trouve:
            gv, w, g = trouve
            print(f"   contraction de rang >= 3 : variables gardées {gv}, poids {w}, valeurs {[str(x) for x in g]}"
                  f" => R >= 3, donc R = 3")
        else:
            print("   aucune contraction à trois bits de rang >= 3 trouvée")


if __name__ == "__main__":
    main()
