"""Polymorphismes pliés et idempotents d'un couple à promesse (A, OU_k), et leur taille de fixation.

Un polymorphisme d'arité n est une fonction f : {0,1}^n -> {0,1} telle que, pour toute matrice n × k dont
les lignes sont des mots de A, les k colonnes ne donnent pas toutes 0. Pliage : f(¬x) = ¬f(x). Idempotence :
f(0…0) = 0. Une affectation fixante de taille t est un choix de t entrées et de leurs valeurs qui force la
sortie. Ce module énumère, à arité donnée, les polymorphismes sans affectation fixante de taille ≤ t.

    python3 -B laboratoire/07_EXPERIMENTS/promesses/fixation.py
"""
import itertools, sys, time

CANDIDATS = {  # mots admis par A, tels que relevés par la veille (table des minima ouverts d'arité 5, à contrôler sur la source)
    "nº 16": ["00111", "01011", "01100", "01101", "10001", "10010"],
    "nº 21": ["00111", "01011", "01100", "10001", "10010", "10011"],
    "nº 4": ["00011", "00110", "00111", "01011", "01101", "10000"],
}


def preparer(A, n):
    A = [tuple(int(c) for c in w) for w in A]
    pts = list(itertools.product((0, 1), repeat=n)); idx = {p: i for i, p in enumerate(pts)}
    libres = [i for i, p in enumerate(pts) if p[0] == 0 and any(p)]; pos = {i: j for j, i in enumerate(libres)}
    def lit(p):                                   # (variable, signe) ; None si la valeur est constante
        if not any(p): return ("cst", 0)
        if all(p): return ("cst", 1)
        return (pos[idx[p]], 0) if p[0] == 0 else (pos[idx[tuple(1 - b for b in p)]], 1)
    clauses = set()
    for rows in itertools.product(A, repeat=n):   # au moins une colonne envoyée sur 1
        ls = [lit(col) for col in zip(*rows)]
        if ("cst", 1) in ls: continue
        cl = frozenset(l for l in ls if l[0] != "cst")
        if any((v, 1 - s) in cl for v, s in cl): continue
        clauses.add(cl)
    return pts, idx, libres, pos, lit, clauses


def clauses_de_fixation(pts, lit, n, t):
    """Aucun sous-cube de codimension t n'est constant."""
    res = set()
    for S in itertools.combinations(range(n), t):
        for vals in itertools.product((0, 1), repeat=t):
            ls = [lit(p) for p in pts if all(p[i] == v for i, v in zip(S, vals))]
            for cible in (0, 1):                  # « pas tous égaux à cible » : un littéral différent de cible
                if ("cst", 1 - cible) in ls: continue
                cl = frozenset((v, s if cible == 0 else 1 - s) for v, s in ls if v != "cst")
                if not any((v, 1 - s) in cl for v, s in cl): res.add(cl)
    return res


def enumerer(clauses, m, plafond=2_000_000):
    """Toutes les affectations des m variables qui satisfont les clauses (littéral (v, s) vrai quand bit v ≠ s)."""
    par_fin = [[] for _ in range(m)]
    for cl in clauses:
        cl = sorted(cl); par_fin[cl[-1][0]].append(cl)
    sols = []; val = [0] * m
    def rec(v):
        if len(sols) >= plafond: return
        if v == m: sols.append(tuple(val)); return
        for b in (0, 1):
            val[v] = b
            if all(any(val[x] ^ s for x, s in cl) for cl in par_fin[v]): rec(v + 1)
    rec(0)
    return sols


def table(sol, pts, lit):
    return [l[1] if l[0] == "cst" else sol[l[0]] ^ l[1] for l in map(lit, pts)]


def unate(t, pts, idx, n):
    for i in range(n):
        monte = descend = False
        for p in pts:
            if p[i] == 0:
                a, b = t[idx[p]], t[idx[p[:i] + (1,) + p[i + 1:]]]
                monte |= a < b; descend |= a > b
        if monte and descend: return False
    return True


def fixation(t, pts, idx, n):
    for taille in range(n + 1):
        for S in itertools.combinations(range(n), taille):
            for vals in itertools.product((0, 1), repeat=taille):
                if len({t[idx[p]] for p in pts if all(p[i] == v for i, v in zip(S, vals))}) == 1: return taille


def profil(nom, n):
    """Tous les polymorphismes d'arité n : effectif, non unates, profil de fixation des non unates."""
    pts, idx, libres, pos, lit, clauses = preparer(CANDIDATS[nom], n); sols = enumerer(clauses, len(libres))
    tabs = [table(s, pts, lit) for s in sols]; nu = [t for t in tabs if not unate(t, pts, idx, n)]; prof = {}
    for t in nu: f = fixation(t, pts, idx, n); prof[f] = prof.get(f, 0) + 1
    print(f"{nom}, arité {n} : {len(clauses)} clauses, {len(tabs)} polymorphismes, {len(nu)} non unates, fixation des non unates {dict(sorted(prof.items()))}", flush=True)


def sans_fixation(nom, n, t):
    """Polymorphismes d'arité n sans affectation fixante de taille ≤ t."""
    t0 = time.time(); pts, idx, libres, pos, lit, clauses = preparer(CANDIDATS[nom], n)
    sols = enumerer(clauses | clauses_de_fixation(pts, lit, n, t), len(libres))
    tabs = [table(s, pts, lit) for s in sols]; nu = sum(not unate(x, pts, idx, n) for x in tabs)
    print(f"{nom}, arité {n} : {len(clauses)} clauses de préservation ; sans affectation fixante de taille ≤ {t} : {len(tabs)} polymorphismes, dont {nu} non unates · {time.time() - t0:.0f} s", flush=True)
    return tabs


if __name__ == "__main__":
    for nom in CANDIDATS: profil(nom, 5)
    for nom in CANDIDATS: sans_fixation(nom, 5, 3)
    for nom in CANDIDATS: sans_fixation(nom, 6, 3)
