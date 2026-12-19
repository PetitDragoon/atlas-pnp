"""Famille de formules sans solution que le certificat de degré d ne certifie pas (reconnaissance).

Critère : soit T un ensemble de d + 1 règles et, pour chaque partie non vide R de T, mu_R le nombre de
mots du cercle qui enfreignent exactement les règles de R (et aucune autre règle de la formule).
Alors Q_d >= 1 / somme des 1 / mu_R. Si cette somme est <= 1, le degré d ne certifie rien.

Construction : le cercle répète « x 1 0 ». Les lampes 1 et 0 sont imposées par quatre règles chacune.
Les lampes x sont d + 1 sélecteurs, des lampes de chaîne (pour d >= 3) et d + 1 lampes libres.
La règle t_i est enfreinte quand le sélecteur i est allumé ; une chaîne de règles exige un sélecteur allumé.

    python3 -B construction.py D          # exact, bibliothèque standard (d = 1)
    .../python3 -B construction.py D numpy  # flottant, par moindres carrés
    python3 -B construction.py D critere  # effectifs du critère seulement
    python3 -B construction.py D critere b  # variante sans lampe imposée par quatre règles (voir formule_b)
"""
import itertools, os, sys
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degre as G


def formule(d):
    nb_chaine = max(0, d - 2)
    k = (d + 1) + nb_chaine + (d + 1)                 # lampes « x »
    n = 3 * k
    x = [3 * i + 1 for i in range(k)]; un = [3 * i + 2 for i in range(k)]; zero = [3 * i + 3 for i in range(k)]
    sel, chaine = x[:d + 1], x[d + 1:d + 1 + nb_chaine]
    imposees = []
    for a in un + zero:
        y, z = [v for v in x if abs(v - a) > 2][:2]
        signe = 1 if a in un else -1                   # la règle (a ou ±y ou ±z) est enfreinte seulement si a est éteinte
        imposees += [(signe * a, sy * y, sz * z) for sy in (1, -1) for sz in (1, -1)]
    T = [(-s, -un[0], -un[1]) for s in sel]            # enfreinte si s, un[0] et un[1] sont allumées
    if d == 1: ou = [(sel[0], sel[1], zero[0])]
    elif d == 2: ou = [tuple(sel)]
    else:
        ou = [(sel[0], sel[1], chaine[0])]
        for j in range(1, nb_chaine): ou.append((-chaine[j - 1], sel[j + 1], chaine[j]))
        ou.append((-chaine[-1], sel[-2], sel[-1]))
    return n, T + ou + imposees, len(T)


def formule_b(d):
    """Variante sans lampes imposées d'avance. Par bloc : un sélecteur y, trois lampes a, b, c et une lampe libre.
    La règle t_i est enfreinte quand (a, b, c) = (allumée, éteinte, allumée) ; six règles disent « y entraîne ce motif » ;
    une chaîne exige un sélecteur allumé."""
    blocs = d + 1; nb_chaine = max(0, d - 2); n = 5 * blocs + nb_chaine
    y, a, b, c, f, chaine = [], [], [], [], [], []; lampe = 0
    for i in range(blocs):                           # chaque lampe de chaîne est logée entre deux blocs
        for liste in (y, a, b, c, f): lampe += 1; liste.append(lampe)
        if len(chaine) < nb_chaine: lampe += 1; chaine.append(lampe)
    T = [(-a[i], b[i], -c[i]) for i in range(blocs)]
    reste = []
    for i in range(blocs):
        z = f[(i + 1) % blocs]
        for lit in (a[i], -b[i], c[i]): reste += [(-y[i], lit, z), (-y[i], lit, -z)]
    if d == 1: reste += [(y[0], y[1], f[0]), (y[0], y[1], -f[0])]
    elif d == 2: reste += [tuple(y)]
    else:
        reste += [(y[0], y[1], chaine[0])]
        for j in range(1, nb_chaine): reste.append((-chaine[j - 1], y[j + 1], chaine[j]))
        reste.append((-chaine[-1], y[-2], y[-1]))
    return n, T + reste, len(T)


def cercle(n):
    """Mots du cercle par programmation directe (plus rapide que l'énumération des 2^n chaînes)."""
    res = []
    def suite(m):
        if len(m) == n:
            f = m + m[:2]
            if "000" not in f[-4:] and "111" not in f[-4:]: res.append(m)
            return
        for c in "01":
            if len(m) < 2 or not (m[-1] == m[-2] == c): suite(m + c)
    suite("")
    return res


if __name__ == "__main__":
    d = int(sys.argv[1]); n, F, t = (formule_b if sys.argv[-1] == "b" else formule)(d)
    mots = cercle(n); mu = G.profils(n, F, mots)
    masque_T = (1 << t) - 1
    exacts = {R: c for R, c in mu.items() if R and R & ~masque_T == 0}
    if len(exacts) < 2 ** t - 1:
        print(f"d = {d} : {n} lampes · critère NON rempli : {2 ** t - 1 - len(exacts)} partie(s) de T ne sont réalisées par aucun réglage"); sys.exit()
    somme = sum(Fraction(1, c) for c in exacts.values())
    print(f"d = {d} : {n} lampes, {len(mots)} mots, {len(F)} règles, {len(mu)} profils · solutions : {mu.get(0, 0)}")
    print(f"   parties non vides de T réalisées exactement : {len(exacts)} sur {2 ** t - 1} · plus petit effectif : {min(exacts.values())}"
          f" · somme des inverses : {somme} · borne du critère : Q_{d} >= {1 / somme}")
    if len(sys.argv) > 2 and sys.argv[2] == "critere": pass
    elif len(sys.argv) > 2:
        import numpy as np
        classes, cols = G.colonnes(mu, d)
        w = np.sqrt(np.array([mu[v] for v in classes], dtype=float))
        A = np.array(cols, dtype=float).T * w[:, None]
        sol, *_ = np.linalg.lstsq(A, w, rcond=None)
        print(f"   Q_{d} mesuré (moindres carrés, {A.shape[1]} produits) : {float(np.sum((w - A @ sol) ** 2)):.6f}")
        classes, cols = G.colonnes(mu, d + 1)
        A = np.array(cols, dtype=float).T * w[:, None]
        sol, *_ = np.linalg.lstsq(A, w, rcond=None)
        print(f"   Q_{d + 1} mesuré ({A.shape[1]} produits) : {float(np.sum((w - A @ sol) ** 2)):.6f}")
    else:
        print(f"   Q_{d} exact : {G.residu(mu, d, exact=True)} · Q_{d + 1} exact : {G.residu(mu, d + 1, exact=True)}")
