"""C2 · Coupe du graphe primal, lemme 8, théorème 7, configuration locale (proposition 9).

Contrôles exacts sur deux formules de la famille F(lambda0) :
 - Heawood (plan de Fano, n = 7) et double revêtement de Petersen (n = 10) ;
 - B^T B = 3I + A_P (A_P adjacence pondérée du graphe primal), et l'identité
   donnant les valeurs propres (Heawood : 2I + J ; Petersen : J + 2I - A) ;
 - inégalité de coupe w(S, S^c) >= gamma |S|(n-|S|)/n pour toute partie S,
   avec gamma = 9 - sigma2^2 (7 et 5) ;
 - lemme 8 : toute partie Y dont le retrait laisse des composantes de taille
   <= 2(n-|Y|)/3 vérifie |Y| >= gamma n/(54 + gamma) (énumération de toutes les Y) ;
 - proposition 9 : une configuration à un point, groupes de taille <= ceil(sqrt n),
   une ligne (somme) par groupe, aucune perte, vérifie (3) ; on la contrôle pour
   des affectations alpha tirées au hasard.
Constantes flottantes du théorème 7 pour lambda0 = 2 sqrt 2 + 0,01 (marquées).
Usage : python3 -B c2_coupe_et_point_unique.py
"""
import itertools
import math
import random
from fractions import Fraction as Fr
from outils import rang

random.seed(95002)
ok = True

fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
pet_aretes = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
pet_vois = {v: set() for v in range(10)}
for a, b in pet_aretes:
    pet_vois[a].add(b)
    pet_vois[b].add(a)
petersen = [tuple(sorted(pet_vois[w])) for w in range(10)]

formules = {"Heawood": (7, fano, 7), "Petersen double": (10, petersen, 5)}

for nom, (n, clauses, gamma) in formules.items():
    assert all(len(set(c)) == 3 for c in clauses)
    occ = [sum(1 for c in clauses if v in c) for v in range(n)]
    assert occ == [3] * n
    B = [[1 if v in c else 0 for v in range(n)] for c in clauses]
    BtB = [[sum(B[e][v] * B[e][w] for e in range(n)) for w in range(n)] for v in range(n)]
    AP = [[BtB[v][w] if v != w else 0 for w in range(n)] for v in range(n)]
    assert all(BtB[v][v] == 3 for v in range(n)) and all(sum(AP[v]) == 6 for v in range(n))
    if nom == "Heawood":
        ident = all(BtB[v][w] == (3 if v == w else 1) for v in range(n) for w in range(n))
    else:
        ident = all(BtB[v][w] == (1 if v != w else 1) + (2 if v == w else 0) - (1 if w in pet_vois[v] else 0)
                    for v in range(n) for w in range(n))
    # coupe
    coupe_ok = True
    for masque in range(1, 2 ** n - 1):
        S = [v for v in range(n) if masque >> v & 1]
        Sc = [v for v in range(n) if not masque >> v & 1]
        w = sum(AP[v][u] for v in S for u in Sc)
        if Fr(w) < Fr(gamma * len(S) * len(Sc), n):
            coupe_ok = False
    # lemme 8
    adj = {v: [u for u in range(n) if AP[v][u] > 0] for v in range(n)}
    c = Fr(gamma, 54 + gamma)
    lemme8 = True
    ymin = None
    for masque in range(0, 2 ** n):
        Y = {v for v in range(n) if masque >> v & 1}
        reste = [v for v in range(n) if v not in Y]
        vu, tailles = set(), []
        for v in reste:
            if v in vu:
                continue
            pile, t = [v], 0
            vu.add(v)
            while pile:
                x = pile.pop()
                t += 1
                for y in adj[x]:
                    if y not in Y and y not in vu:
                        vu.add(y)
                        pile.append(y)
            tailles.append(t)
        m = n - len(Y)
        if all(3 * t <= 2 * m for t in tailles):
            if ymin is None or len(Y) < ymin:
                ymin = len(Y)
            if Fr(len(Y)) < c * n:
                lemme8 = False
    # proposition 9 : configuration locale
    taille = math.isqrt(n - 1) + 1  # ceil(sqrt n)
    groupes = [list(range(i, min(n, i + taille))) for i in range(0, n, taille)]
    gde = {v: g for g, G in enumerate(groupes) for v in G}
    prop9 = True
    for essai in range(50):
        alpha = [random.randrange(len(groupes)) for _ in clauses]
        lignes_espaces = {}
        for e, cl in enumerate(clauses):
            for v in cl:
                if gde[v] == alpha[e]:
                    p = [Fr(1 if w == v else 0) for w in range(n)]
                else:
                    p = [Fr(1 if gde[w] == gde[v] else 0) for w in range(n)]
                if p[v] == 0:
                    prop9 = False
                for h, G in enumerate(groupes):
                    if h == alpha[e]:
                        continue
                    restr = [p[w] for w in G]
                    # doit être multiple de la somme du groupe
                    if any(restr) and len(set(restr)) != 1:
                        prop9 = False
                    lignes_espaces.setdefault(h, []).append(restr)
        rho = sum(min(1, rang(L)) for L in lignes_espaces.values())
        if rho > len(groupes) or max(len(G) for G in groupes) > taille:
            prop9 = False
    ok = ok and ident and coupe_ok and lemme8 and prop9
    print(f"{nom} : n={n}, identité B^T B : {ident} ; coupe pour toutes les parties (gamma={gamma}) : {coupe_ok} ; "
          f"lemme 8 (|Y| >= {float(c*n):.3f}) : {lemme8}, plus petite Y admissible : {ymin} ; "
          f"proposition 9 (s <= {taille}, rho <= {len(groupes)}, sans perte) : {prop9}")

# constantes du théorème 7 [flottant]
l0 = 2 * math.sqrt(2) + 0.01
g = 9 - l0 ** 2
c = g / (54 + g)
print(f"[flottant] lambda0 = 2 sqrt 2 + 0,01 : gamma = {g:.5f}, c = {c:.6f}, sqrt(c/2) = {math.sqrt(c/2):.5f}, "
      f"cn >= 2 dès n >= {math.ceil(2/c)}")
for nom, gg in [("Heawood", 7), ("Petersen double", 5)]:
    cc = gg / (54 + gg)
    print(f"[flottant] {nom} : c = {cc:.5f}, sqrt(c/2) = {math.sqrt(cc/2):.5f}")
print("C2 :", "SUCCES" if ok else "ECHEC")
