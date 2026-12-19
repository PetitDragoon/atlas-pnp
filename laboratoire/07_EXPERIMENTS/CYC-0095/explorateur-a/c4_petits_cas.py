"""C4 · Petits cas exacts (question 4).

Instances B(k, Q, R, motif) : variables v_1..v_k et z ; clauses unitaires (v_i) et (z).
En chaque point t = 1..Q : groupes S_0 = {v_1..v_k}, S_1 = {z} ; la clause (z) va au
groupe 1 ; la clause (v_i) va au groupe 1 si t est dans F_i (occurrence étrangère),
au groupe 0 sinon. Les instances A sont le cas F_i = X pour tout i.

Minimum cherché : m*(R) = min sur les déformations de degré <= R de max_t rho_t,
avec les espaces minimaux ; et s*(R) = min de somme_t rho_t.
 - Minorant (théorème 3, démontré) : pour toute partie Theta de X,
   somme_{t in Theta} rho_t >= somme_i (|F_i cap Theta| - R)_+ ;
   d'où m* >= max_Theta ceil(.../|Theta|) et s* >= somme_i (|F_i| - R)_+.
 - Majorant : témoin exact P_{v_i} = A_i(T) e_{v_i}, A_i = prod_{t in Z_i}(1 - T/t),
   Z_i inclus dans F_i, |Z_i| <= R, choisi par flot maximal ; rho_t recalculé par rang exact.
 - Pour les instances A, second témoin sans perte : N = U diag(A_i) U^{-1}, U entière.
 - Schéma par horaires sur les mêmes groupes (r = 2, a_{v_i} = 0^Q, a_z = 1^Q,
   d_{(v_i)} = indicatrice de F_i, d_{(z)} = 1^Q) : on énumère les M0 admissibles par
   leur support (une étiquette u n'a de ligne non nulle que si |E_{u,u}| <= R - 1) et
   l'on calcule rho_t exactement pour le meilleur choix décrit dans le rapport.
Usage : python3 -B c4_petits_cas.py
"""
import itertools
import random
from fractions import Fraction as Fr
from outils import prod_facteurs, peval, pscal, padd, pdeg, rang, inverse

random.seed(95004)


def flot_budget(F, Q, R, B):
    """Existe-t-il Z_i inclus dans F_i, |Z_i| <= R, avec #{i : t in Z_i} >= |{i : t in F_i}| - B pour tout t ?
    Flot maximal (Edmonds-Karp) source -> i (cap R) -> t (cap 1) -> puits (cap demande)."""
    k = len(F)
    dem = {t: max(0, sum(1 for i in range(k) if t in F[i]) - B) for t in range(1, Q + 1)}
    noeuds = ["s"] + [("i", i) for i in range(k)] + [("t", t) for t in range(1, Q + 1)] + ["p"]
    cap = {}

    def ajoute(a, b, c):
        cap[(a, b)] = cap.get((a, b), 0) + c
        cap.setdefault((b, a), 0)
    for i in range(k):
        ajoute("s", ("i", i), R)
        for t in F[i]:
            ajoute(("i", i), ("t", t), 1)
    for t in range(1, Q + 1):
        ajoute(("t", t), "p", dem[t])
    voisins = {}
    for (a, b) in cap:
        voisins.setdefault(a, []).append(b)
    total = 0
    while True:
        prec = {"s": None}
        file = ["s"]
        while file and "p" not in prec:
            x = file.pop(0)
            for y in voisins.get(x, []):
                if y not in prec and cap[(x, y)] > 0:
                    prec[y] = x
                    file.append(y)
        if "p" not in prec:
            break
        y = "p"
        while prec[y] is not None:
            x = prec[y]
            cap[(x, y)] -= 1
            cap[(y, x)] += 1
            y = x
        total += 1
    besoin = sum(dem.values())
    if total < besoin:
        return None
    Z = [[t for t in F[i] if cap[(("t", t), ("i", i))] > 0] for i in range(k)]
    # on complète chaque Z_i jusqu'à min(R, |F_i|) racines : rho_t ne peut que baisser
    for i in range(k):
        for t in sorted(F[i]):
            if len(Z[i]) >= R:
                break
            if t not in Z[i]:
                Z[i].append(t)
    return Z


def minorant(F, Q, R):
    best_max, best_theta = 0, None
    for m in range(1, 2 ** Q):
        Th = {t for t in range(1, Q + 1) if m >> (t - 1) & 1}
        tot = sum(max(0, len(F[i] & Th) - R) for i in range(len(F)))
        v = -(-tot // len(Th))
        if v > best_max:
            best_max, best_theta = v, Th
    somme = sum(max(0, len(F[i]) - R) for i in range(len(F)))
    return best_max, best_theta, somme


def rho_temoin(F, Q, Z):
    """rho_t exact pour P_{v_i} = A_i e_{v_i}, espaces minimaux."""
    k = len(F)
    A = [prod_facteurs(Z[i]) for i in range(k)]
    rhos = []
    for t in range(1, Q + 1):
        lignes = []
        for i in range(k):
            if t in F[i]:
                ligne = [Fr(0)] * k
                ligne[i] = peval(A[i], t)
                lignes.append(ligne)
        rhos.append(rang(lignes) if lignes else 0)
    return rhos, A


def schema_horaires(F, Q, R):
    """rho_t du schéma par horaires sur ces groupes.
    Étiquettes u_i = (0^Q, 1_{F_i}) ; u_z = (1^Q, 1^Q). E_{u_i, w} = F_i si a_w = 0^Q,
    = complément de F_i si w = u_z. Une ligne u_i de M0 peut être non nulle seulement si
    une de ses entrées est admissible : M0[u_i, u_j] demande |F_i| <= R-1 ; M0[u_i, u_z]
    demande Q - |F_i| <= R - 1, mais u_z n'occupe que la coordonnée de z, hors du groupe 0.
    Le coefficient propre de (v_i) vaut 1 - sigma_i + sigma_i phi_{u_i,u_i}(T), constant égal
    à 1 - sigma_i en tout point de F_i ; le meilleur choix est sigma_i = 1 (perte en tout
    point de F_i) quand |F_i| <= R - 1, et la ligne e_{v_i} sinon (on le recalcule)."""
    k = len(F)
    rhos = []
    for t in range(1, Q + 1):
        lignes = []
        for i in range(k):
            if t in F[i]:
                if len(F[i]) <= R - 1:
                    continue          # perd sa variable : restriction nulle
                ligne = [Fr(0)] * k
                ligne[i] = Fr(1)
                lignes.append(ligne)
        rhos.append(rang(lignes) if lignes else 0)
    return rhos


ok = True
print("Instances A (F_i = X) : k, Q, R | m* = ceil(k(Q-R)/Q) certifié | somme | témoin sans perte | horaires")
for (k, Q, R) in [(2, 2, 1), (3, 2, 1), (4, 2, 1), (4, 3, 1), (4, 3, 2), (5, 4, 2), (6, 4, 3), (3, 5, 2)]:
    F = [set(range(1, Q + 1)) for _ in range(k)]
    mn, th, sm = minorant(F, Q, R)
    B = mn
    Z = flot_budget(F, Q, R, B)
    rhos, A = rho_temoin(F, Q, Z)
    cert = Z is not None and max(rhos) == mn and sum(rhos) == sm
    # témoin sans perte : N = U diag(A) U^{-1}
    sans_perte = None
    for essai in range(300):
        U = [[Fr(random.randint(-3, 3)) for _ in range(k)] for _ in range(k)]
        if rang(U) < k:
            continue
        V = inverse(U)
        rows_ok = True
        rr = []
        for t in range(1, Q + 1):
            Nt = [[sum((U[i][l] * peval(A[l], t) * V[l][j] for l in range(k)), Fr(0)) for j in range(k)] for i in range(k)]
            if rhos[t - 1] >= 1 and any(Nt[i][i] == 0 for i in range(k)):
                # aux points de rang 0 la perte est forcée (lemme 6.1) ; ailleurs on l'évite
                rows_ok = False
                break
            rr.append(rang(Nt))
        if rows_ok and rr == rhos:
            sans_perte = U
            break
    hor = schema_horaires(F, Q, R)
    ok = ok and cert and sans_perte is not None
    print(f"  k={k} Q={Q} R={R} | min max rho = {mn} (formule {-(-k*(Q-R)//Q)}), certifié {cert}, rho_t = {rhos} | "
          f"min somme = {sm} | sans perte : {sans_perte is not None} | horaires rho_t = {hor}")

print("Instances B (motifs aléatoires) : k, Q, R, motifs | m*(R) | m*(R-1) | horaires (paramètre R) | somme* | somme horaires")
nb_diff = 0
nb = 0
for essai in range(60):
    k = random.randint(2, 5)
    Q = random.randint(2, 6)
    R = random.randint(1, min(3, Q))
    F = [set(t for t in range(1, Q + 1) if random.random() < 0.7) for _ in range(k)]
    res = {}
    for RR in [R, R - 1]:
        if RR < 0:
            continue
        mn, th, sm = minorant(F, Q, RR) if RR >= 0 else (None, None, None)
        Z = flot_budget(F, Q, RR, mn)
        rhos, _ = rho_temoin(F, Q, Z)
        cert = Z is not None and max(rhos) == mn and sum(rhos) == sm
        ok = ok and cert
        res[RR] = (mn, sm, cert)
    hor = schema_horaires(F, Q, R)
    nb += 1
    if max(hor) > res[R - 1][0]:
        nb_diff += 1
    if essai < 12:
        print(f"  k={k} Q={Q} R={R} F={[sorted(f) for f in F]} | {res[R][0]} | {res[R-1][0]} | {max(hor)} {hor} | "
              f"{res[R][1]} | {sum(hor)} | certifiés {res[R][2]} {res[R-1][2]}")
    # le schéma par horaires ne fait jamais mieux que le modèle de même degré
    assert max(hor) >= res[R - 1][0] and sum(hor) >= res[R - 1][1]
print(f"  {nb} instances B ; horaires strictement au-dessus du modèle de même degré (R-1) pour max rho : {nb_diff}")
print("C4 :", "SUCCES" if ok else "ECHEC")
