"""Degré du certificat quadratique sur les cercles de lampes (reconnaissance, suite de CYC-0032).

Cercle de n lampes : mots binaires cycliques sans trois voisines égales. Une règle est une 3-clause ;
X_i(mot) = 1 si le mot enfreint la règle i. Certificat de degré d : g combinaison des produits d'au plus
d indicatrices. Q_d = min_g somme sur les mots de (1 - g)^2 majore le nombre de solutions ; Q_d < 1
certifie qu'il n'y en a aucune. Question : plus petit d tel que Q_d < 1, pour une formule sans solution.

    python3 -B laboratoire/07_EXPERIMENTS/certificats/degre.py temoins
    python3 -B laboratoire/07_EXPERIMENTS/certificats/degre.py chercher N D ESSAIS GRAINE
"""
import itertools, sys
from fractions import Fraction
from random import Random


def mots_legaux(n):
    res = []
    for bits in itertools.product("01", repeat=n):
        m = "".join(bits); f = m + m[:2]
        if "000" not in f and "111" not in f: res.append(m)
    return res


def faux(clause, mot):
    return all(mot[abs(l) - 1] == ("0" if l > 0 else "1") for l in clause)


def profils(n, clauses, mots=None):
    """Multiplicité de chaque ensemble de règles enfreintes (masque de bits)."""
    mots = mots or mots_legaux(n); mu = {}
    for w in mots:
        v = sum(1 << i for i, c in enumerate(clauses) if faux(c, w))
        mu[v] = mu.get(v, 0) + 1
    return mu


def colonnes(mu, d, extra=None):
    """Colonnes distinctes non nulles des produits d'au plus d indicatrices, sur les classes de mots."""
    classes = sorted(mu); vus = set(); cols = []
    presentes = sorted({i for v in classes for i in range(v.bit_length()) if v >> i & 1})
    monomes = [sum(1 << i for i in S) for k in range(1, d + 1) for S in itertools.combinations(presentes, k)]
    for s in (extra if extra is not None else monomes):
        col = tuple(int(v & s == s) for v in classes)
        if any(col) and col not in vus: vus.add(col); cols.append(col)
    return classes, cols


def residu(mu, d, exact=False, extra=None):
    """Q_d : carré de la distance pondérée du vecteur constant 1 à l'espace des colonnes."""
    classes, cols = colonnes(mu, d, extra)
    un = Fraction(1) if exact else 1.0; zero = un - un
    poids = [un * mu[v] for v in classes]
    base = []
    r = [un] * len(classes)
    for col in cols:
        c = [un * x for x in col]
        for b, nb in base:
            k = sum(p * x * y for p, x, y in zip(poids, c, b)) / nb
            if k: c = [x - k * y for x, y in zip(c, b)]
        nc = sum(p * x * x for p, x in zip(poids, c))
        if (nc == zero) if exact else (nc < 1e-9): continue
        base.append((c, nc))
        k = sum(p * x * y for p, x, y in zip(poids, r, c)) / nc
        r = [x - k * y for x, y in zip(r, c)]
    return sum(p * x * x for p, x in zip(poids, r))


def degre(mu, plafond=8):
    """Plus petit d avec Q_d < 1, calcul exact."""
    for d in range(1, plafond + 1):
        if residu(mu, d, exact=True) < 1: return d
    return None


def toutes_clauses(n):
    return [tuple(s * (i + 1) for s, i in zip(signes, pos)) for pos in itertools.combinations(range(n), 3)
            for signes in itertools.product((1, -1), repeat=3)]


def ensembles_distincts(n, mots):
    """Une clause par ensemble non vide de mots éliminés."""
    vus = {}
    for c in toutes_clauses(n):
        e = frozenset(i for i, w in enumerate(mots) if faux(c, w))
        if e and e not in vus: vus[e] = c
    return [(c, e) for e, c in vus.items()]


def elaguer(choix, taille, alea):
    """Retire les règles superflues : couverture minimale."""
    choix = list(choix); alea.shuffle(choix)
    for x in list(choix):
        reste = [y for y in choix if y is not x]
        if len(set().union(*[e for _, e in reste]) if reste else set()) == taille: choix = reste
    return choix


def couvrir(choix, catalogue, taille, alea):
    couvert = set().union(*[e for _, e in choix]) if choix else set()
    while len(couvert) < taille:
        manque = alea.choice(sorted(set(range(taille)) - couvert))
        x = alea.choice([y for y in catalogue if manque in y[1]])
        choix.append(x); couvert |= x[1]
    return elaguer(choix, taille, alea)


def chercher(n, d, essais, graine):
    """Recherche locale d'une formule sans solution, minimale, de résidu Q_d le plus grand."""
    alea = Random(graine); mots = mots_legaux(n); cat = ensembles_distincts(n, mots)
    def valeur(choix): return residu(profils(n, [c for c, _ in choix], mots), d)
    meilleur = None; courant = couvrir([], cat, len(mots), alea); vc = valeur(courant)
    for essai in range(essais):
        garde = [x for x in courant if alea.random() > 0.3] if essai % 50 else []
        cand = couvrir(garde, cat, len(mots), alea); v = valeur(cand)
        if v >= vc - 1e-12: courant, vc = cand, v
        if meilleur is None or v > meilleur[0] + 1e-12: meilleur = (v, [c for c, _ in cand])
        if v >= 1 - 1e-9: break
    return len(mots), len(cat), meilleur


if __name__ == "__main__":
    if sys.argv[1] == "temoins":
        import json, os
        ici = os.path.dirname(os.path.abspath(__file__))
        cas = json.load(open(os.path.join(ici, "..", "CYC-0032", "mesures.json")))
        for nom in ("jumeau_unsat", "jumeau_sat"):
            cl = [tuple(c) for c in cas["cas"][nom]["clauses"]]; n = cas["cas"][nom]["n"] if "n" in cas["cas"][nom] else 6
            mu = profils(n, cl)
            print(nom, "· solutions :", mu.get(0, 0), "· Q_1, Q_2, Q_3 =", *[residu(mu, d, exact=True) for d in (1, 2, 3)],
                  "· degré requis :", degre(mu))
            if nom == "jumeau_unsat":
                enrichi = [1 << i for i in range(8)] + [0b10001, 0b1100000]
                print("   huit indicatrices et les produits 1·5 et 6·7 :", residu(mu, 0, exact=True, extra=enrichi))
    else:
        n, d, essais, graine = map(int, sys.argv[2:6])
        nb, ncat, (v, formule) = chercher(n, d, essais, graine)
        mu = profils(n, formule)
        print(f"n={n} ({nb} mots, {ncat} règles distinctes) degré {d} : meilleur Q_{d} = {v:.6f}"
              f" · {len(formule)} règles · degré exact requis : {degre(mu)} · enfreintes au plus ensemble : {max(bin(x).count('1') for x in mu)}", flush=True)
        print("   formule :", formule, flush=True)
