"""Degré du certificat sur des formules sans lampe imposée (reconnaissance, suite de degre.py).

Lampe imposée : il existe au plus K règles de la formule (K = 4 par défaut, la taille du dispositif de
construction.py) dont les réglages restants ont tous la même valeur sur une lampe.

Demande numpy (environnement de l'atelier) :
    PY=second_cerveau_obsidian/atelier_3d/.venv/bin/python3
    $PY -B sans_imposee.py connus                      # les pires formules déjà relevées
    $PY -B sans_imposee.py hasard N TIRAGES GRAINE     # formules minimales tirées au hasard
    $PY -B sans_imposee.py pire N D ESSAIS GRAINE      # pire formule sans lampe imposée, pour le degré D
"""
import itertools, os, sys
from random import Random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degre as G
import construction as C


def residu(mu, d):
    """Q_d en flottants. Les monômes sont tirés des profils ; projection par la matrice A·A^T."""
    classes = sorted(mu); monomes = set()
    for v in classes:
        bits = [i for i in range(v.bit_length()) if v >> i & 1]
        for k in range(1, min(d, len(bits)) + 1):
            for S in itertools.combinations(bits, k): monomes.add(sum(1 << i for i in S))
    w = np.sqrt(np.array([mu[v] for v in classes], dtype=float))
    if not monomes: return float(w @ w)
    cl = np.array(classes, dtype=object)
    cols = {tuple(int(v & s == s) for v in classes) for s in monomes}
    A = np.array(sorted(cols), dtype=float).T * w[:, None]
    M = A @ A.T
    x, *_ = np.linalg.lstsq(M, w, rcond=1e-10)
    r = w - M @ x
    return float(r @ r)


def degre_requis(mu, plafond=9):
    for d in range(1, plafond + 1):
        q = residu(mu, d)
        if q < 1 - 1e-7: return d, q
    return None, q


def masques(n, mots):
    plein = (1 << len(mots)) - 1
    allumee = [sum(1 << j for j, w in enumerate(mots) if w[i] == "1") for i in range(n)]
    return plein, allumee


def tue(clause, mots):
    return sum(1 << j for j, w in enumerate(mots) if G.faux(clause, w))


def lampe_imposee(n, formule, mots, K=4):
    """Renvoie (lampe, valeur, règles) si au plus K règles imposent une lampe, sinon None."""
    plein, allumee = masques(n, mots); kills = [tue(c, mots) for c in formule]
    for k in range(1, K + 1):
        for S in itertools.combinations(range(len(formule)), k):
            reste = plein
            for i in S: reste &= ~kills[i]
            if not reste: continue
            for i in range(n):
                a = reste & allumee[i]
                if a == 0: return i + 1, 0, S
                if a == reste: return i + 1, 1, S
    return None


def tirage(n, mots, cat, alea):
    """Règles tirées uniformément jusqu'à n'avoir plus de solution, puis élagage : formule minimale."""
    taille = len(mots); choix = []; couvert = set()
    while len(couvert) < taille:
        x = alea.choice(cat)
        if x not in choix: choix.append(x); couvert |= x[1]
    return G.elaguer(choix, taille, alea)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "connus":
        connus = {
            "8 lampes": (8, [(-2, 3, 6), (2, -3, -8), (-2, 3, 5), (-1, -2, 3), (-1, 2, -3), (-3, 5, -6), (-2, 6, -7), (-2, 4, -8), (2, -4, 5), (2, 3, -5)]),
            "12 lampes": (12, [(1, -2, -12), (-3, 4, -5), (1, 4, -6), (-1, -9, 12), (-4, 6, 9), (8, -9, -12), (2, -3, 9), (7, 11, -12), (-7, 8, -10), (3, -11, 12), (-4, 5, -8), (-1, -2, 3)]),
            "13 lampes": (13, [(1, -10, 12), (-2, 3, 11), (-7, -12, 13), (-6, -12, -13), (2, -3, 9), (-2, -5, -13), (4, 12, -13), (8, -12, -13), (1, 11, 13), (-6, 7, 13), (-1, 3, 13), (2, -3, -5), (-8, 10, -11), (-4, -9, 10), (-1, 2, 12)]),
        }
        import json
        u = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "CYC-0032", "mesures.json")))["cas"]["jumeau_unsat"]["clauses"]
        connus = {"U du cycle 32, 6 lampes": (6, [tuple(c) for c in u]), **connus}
        for d in (1, 2):
            n, F, _ = C.formule(d); connus[f"construction d = {d}, {n} lampes"] = (n, F)
        for nom, (n, F) in connus.items():
            mots = C.cercle(n); mu = G.profils(n, F, mots)
            if mu.get(0, 0): print(nom, ": la formule a", mu[0], "solution(s)"); continue
            dr, q = degre_requis(mu); kmax = max(bin(v).count("1") for v in mu)
            print(f"{nom} : degré requis {dr} · au plus {kmax} règles enfreintes ensemble · lampe imposée (K = 4) : {lampe_imposee(n, F, mots)}", flush=True)
    elif mode == "hasard":
        n, tirages, graine = map(int, sys.argv[2:5]); alea = Random(graine)
        mots = C.cercle(n); cat = G.ensembles_distincts(n, mots)
        stats = {True: [], False: []}
        for _ in range(tirages):
            F = [c for c, _ in tirage(n, mots, cat, alea)]; mu = G.profils(n, F, mots)
            dr, _q = degre_requis(mu); kmax = max(bin(v).count("1") for v in mu)
            stats[lampe_imposee(n, F, mots) is not None].append((dr, kmax, len(F)))
        for imp, nom in ((False, "sans lampe imposée"), (True, "avec lampe imposée")):
            L = stats[imp]
            if not L: print(f"n={n} {nom} : aucune formule"); continue
            repart = {d: sum(1 for x in L if x[0] == d) for d in sorted({x[0] for x in L})}
            print(f"n={n} ({len(mots)} mots) {nom} : {len(L)} formules · règles en moyenne {np.mean([x[2] for x in L]):.1f}"
                  f" · degré requis moyen {np.mean([x[0] for x in L]):.2f}, répartition {repart}"
                  f" · enfreintes ensemble au plus, en moyenne {np.mean([x[1] for x in L]):.2f}", flush=True)
    elif mode == "pire":
        n, d, essais, graine = map(int, sys.argv[2:6]); alea = Random(graine)
        mots = C.cercle(n); cat = G.ensembles_distincts(n, mots); taille = len(mots)
        def valeur(choix): return residu(G.profils(n, [c for c, _ in choix], mots), d)
        courant = None; vc = -1.0; meilleur = (-1.0, None)
        for essai in range(essais):
            garde = [x for x in courant if alea.random() > 0.3] if courant and essai % 40 else []
            cand = G.couvrir(garde, cat, taille, alea)
            if lampe_imposee(n, [c for c, _ in cand], mots) is not None: continue
            v = valeur(cand)
            if v >= vc - 1e-12 or not essai % 40: courant, vc = cand, v
            if v > meilleur[0] + 1e-12: meilleur = (v, [c for c, _ in cand])
            if v >= 1 + 1e-6: break
        v, F = meilleur
        if F is None: print(f"n={n} : aucune formule sans lampe imposée rencontrée"); sys.exit()
        mu = G.profils(n, F, mots); dr, _q = degre_requis(mu)
        print(f"n={n} ({taille} mots) degré {d}, sans lampe imposée : meilleur Q_{d} = {v:.6f} · {len(F)} règles · degré requis {dr}"
              f" · enfreintes ensemble au plus {max(bin(x).count('1') for x in mu)}", flush=True)
        print("   formule :", F, flush=True)
