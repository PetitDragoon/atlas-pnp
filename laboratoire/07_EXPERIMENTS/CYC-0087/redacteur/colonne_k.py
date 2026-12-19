"""CYC-0087, rédacteur : transfert de colonne en colonne (théorème 2 (a)), certificats entiers explicites.

Fenêtre Gamma_m (cycle impair de longueur 2r+3) : P_0 = z, P_{r+1-i} = u_i, P_{r+2+i} = v_i, P_{2r+3} = z,
  u_i = (m, i) si i pair, (m+1, i) si i impair ; v_i = l'autre sommet du niveau i.
Marche de classe d'une colonne : z, puis les sommets de la colonne dans l'ordre de Gamma_m, puis z ;
  un pas entre positions voisines compte rho, un pas qui saute une position compte -2 rho.
(Ch)  rho(a,b) + rho(b,c) + 2 rho(a,c) = 2 E2(a,b,c) - E1(a,b) - E1(b,c) + 2 (X_a S_c + S_a)   [sur Z]
Lemme T : W(Gamma_m) = K_m + sum Ch (sens direct), -W(Gamma_m) = K_{m+1} + sum Ch (sens inverse),
  donc K_m + K_{m+1} = - sum Ch_direct - sum Ch_inverse, combinaison entière de degré <= 3.
Usage : python3 -B colonne_k.py rmax
"""
import sys
import itertools
from outils import var, mono, padd, pscal, deg, rho, Graphe, somme_termes, poly_terme
from certificat_lean import termes_E1, termes_E2, neg


def termes_XS(a, c):
    """X_a S_c + S_a = X_a X_c - 1."""
    return [(1, [(a, al)], (0, c, 0, 0, 0)) for al in range(3)] + [(1, [], (0, a, 0, 0, 0))]


def termes_Ch(a, b, c):
    T = [(2 * x, m, e) for (x, m, e) in termes_E2(a, b, c)]
    T += neg(termes_E1(a, b)) + neg(termes_E1(b, c))
    T += [(2 * x, m, e) for (x, m, e) in termes_XS(a, c)]
    return T


def fenetre(G, m):
    r = G.r
    u = [G.som(m, i) if i % 2 == 0 else G.som(m + 1, i) for i in range(r + 1)]
    v = [G.som(m + 1, i) if i % 2 == 0 else G.som(m, i) for i in range(r + 1)]
    P = [G.z] + [u[r - j] for j in range(r + 1)] + v + [G.z]
    assert len(P) == 2 * r + 4
    for j in range(len(P) - 1):
        assert G.adj(P[j], P[j + 1])
    return P


def marche_classe(P, classe):
    """Renvoie (K, triplets) : K = poids de la marche de classe, triplets (a,b,c) des pas sautés."""
    idx = [0] + [j for j in range(1, len(P) - 1) if P[j] in classe] + [len(P) - 1]
    K = {}
    trip = []
    for a, b in zip(idx, idx[1:]):
        if b - a == 1:
            K = padd(K, rho(P[a], P[b]))
        else:
            assert b - a == 2 and P[a + 1] not in classe
            K = padd(K, rho(P[a], P[b]), -2)
            trip.append((P[a], P[a + 1], P[b]))
    return K, trip


def colonne(G, m):
    return {G.som(m, i) for i in range(G.r + 1)}


def K_de(G, m):
    """K_m lu dans sa propre fenêtre Gamma_m (sens direct)."""
    return marche_classe(fenetre(G, m), colonne(G, m))[0]


def certificat_transfert(G, m):
    """Termes entiers T tels que somme(T) = K_m + K_{m+1}."""
    P = fenetre(G, m)
    _, trip_d = marche_classe(P, colonne(G, m))
    _, trip_i = marche_classe(P[::-1], colonne(G, m + 1))
    T = []
    for (a, b, c) in trip_d + trip_i:
        T += neg(termes_Ch(a, b, c))
    return T


def certificat_K0(G):
    """Termes (coefficients Fraction) dont la somme vaut K_0 = 1/2 sum_m (-1)^m (K_m + K_{m+1})."""
    from fractions import Fraction
    T = []
    for m in range(G.n):
        sg = Fraction((-1) ** m, 2)
        T += [(sg * x, mm, e) for (x, mm, e) in certificat_transfert(G, m)]
    return T


def valeurs_K(r):
    """Valeurs de K sur les états (c_z ; c_0..c_r), c_r != c_z, lues dans G_{1,r}, colonne 0."""
    G = Graphe(3, r)
    K = K_de(G, 0)
    vals = set()
    for cz in range(3):
        for cs in itertools.product(range(3), repeat=r + 1):
            if cs[r] == cz:
                continue
            pt = {var(G.z, cz)} | {var(G.som(0, i), cs[i]) for i in range(r + 1)}
            vals.add(sum(c for mm, c in K.items() if all(x in pt for x in mm)))
    return sorted(vals)


def main():
    rmax = int(sys.argv[1])
    sys.path.insert(0, '../B')
    import colonne as colB   # programme de B, importé en lecture seule (python3 -B : aucun .pyc écrit)
    tout = True
    u, v, w = 0, 1, 2
    ch = padd(padd(rho(u, v), rho(v, w)), rho(u, w), 2)
    okch = somme_termes(termes_Ch(u, v, w)) == ch
    print(f"(Ch) exacte sur Z : {okch} ; degré max {max(deg(poly_terme(t)) for t in termes_Ch(u, v, w))}")
    tout &= okch
    for r in range(1, rmax + 1):
        for n in (3, 5, 7):
            G = Graphe(n, r)
            okT = all(somme_termes(certificat_transfert(G, m)) == padd(K_de(G, m), K_de(G, m + 1))
                      for m in range(n))
            # K_{m+1} lu à rebours dans Gamma_m = K_{m+1} lu dans Gamma_{m+1}
            okR = all(marche_classe(fenetre(G, m)[::-1], colonne(G, m + 1))[0] == K_de(G, m + 1)
                      for m in range(n))
            # même polynôme que celui de B (poly_K), à l'étiquetage près
            KB = colB.poly_K(r, lambda i, c: var(G.som(0, i), c), lambda c: var(G.z, c))
            KB = {tuple(sorted(mm)): c for mm, c in KB.items()}
            okB = KB == K_de(G, 0)
            somme = {}
            for (x, mm, e) in certificat_K0(G):
                somme = padd(somme, poly_terme((x, mm, e)))
            ok0 = somme == K_de(G, 0)
            dmax = max(deg(poly_terme(t)) for t in certificat_transfert(G, 0))
            tout &= okT and okR and okB and ok0
            print(f"r={r} n={n} : K_m+K_(m+1) = combinaison entière (tous m) {okT} ; lecture à rebours {okR} ; "
                  f"K = poly_K de B {okB} ; K_0 = 1/2 somme alternée {ok0} ; degré max {dmax}", flush=True)
        vals = valeurs_K(r)
        okv = all(x % 3 == 0 and x % 2 == 1 and abs(x) <= 2 * r + 3 for x in vals)
        tout &= okv
        print(f"r={r} : valeurs de K sur les états = {vals} ; multiples impairs de 3, |K| <= 2r+3 : {okv}")
    print("TOUT VRAI" if tout else "ÉCHEC")


if __name__ == "__main__":
    main()
