"""Le modèle de Dias et Lima (définition 5.1, telle que transcrite dans l'énoncé figé CYC-0095).

Un schéma est décrit par :
  n, clauses (listes de variables), occurrences [(e, v)],
  X (points rationnels non nuls),
  groupes[t] = liste de listes de variables (partition de range(n)),
  alpha[t][e] = indice du groupe de la clause e au point t,
  espaces[t][h] = liste de vecteurs de Q^{groupes[t][h]} (dans l'ordre de la liste du groupe),
  formes[o] = liste de n polynômes (P_o(T) coordonnée par coordonnée).
"""
from fractions import Fraction as Fr
from itertools import product
from algebre import (peval, pdeg, pnorm, rank, rref, row_space_basis, pmat_det, ord_at, solve, nullspace)


def occurrences(clauses):
    return [(e, v) for e, c in enumerate(clauses) for v in c]


def groupe_de(groupes_t, n):
    g = [None] * n
    for h, S in enumerate(groupes_t):
        for v in S:
            g[v] = h
    return g


def valeur(forme, t):
    return [peval(p, t) for p in forme]


def restreindre(vec, S):
    return [vec[v] for v in S]


def dans_espace(vec, base):
    if all(x == 0 for x in vec):
        return True
    if not base:
        return False
    return rank(base + [vec]) == rank(base)


def verifie_condition3(sch):
    """Renvoie la liste des violations de (3)."""
    viol = []
    for t in sch['X']:
        G = sch['groupes'][t]
        for o, (e, v) in enumerate(sch['occ']):
            val = valeur(sch['formes'][o], t)
            for h, S in enumerate(G):
                if h == sch['alpha'][t][e]:
                    continue
                if not dans_espace(restreindre(val, S), sch['espaces'][t][h]):
                    viol.append((t, o, h))
    return viol


def espaces_minimaux(sch):
    """Les plus petits espaces qui rendent (3) vraie pour les formes données."""
    esp = {}
    for t in sch['X']:
        G = sch['groupes'][t]
        esp[t] = []
        for h, S in enumerate(G):
            vecs = []
            for o, (e, v) in enumerate(sch['occ']):
                if sch['alpha'][t][e] != h:
                    r = restreindre(valeur(sch['formes'][o], t), S)
                    if any(r):
                        vecs.append(r)
            esp[t].append(row_space_basis(vecs, len(S)) if vecs else [])
    return esp


def rho(espaces_t):
    return sum(len(b) if b else 0 for b in espaces_t) if isinstance(espaces_t[0] if espaces_t else [], list) else 0


def dims(sch, t):
    return [rank(b) if b else 0 for b in sch['espaces'][t]]


def verifie_P0(sch, R):
    ok = True
    for o, (e, v) in enumerate(sch['occ']):
        f = sch['formes'][o]
        val0 = valeur(f, Fr(0))
        if val0 != [Fr(int(i == v)) for i in range(sch['n'])]:
            ok = False
        if max(pdeg(p) for p in f) > R:
            ok = False
    return ok


# ---------- familles ----------

def matrice_famille(sch, F):
    """N_F(T) : F liste d'indices d'occurrences de variables distinctes."""
    vs = [sch['occ'][o][1] for o in F]
    assert len(set(vs)) == len(vs)
    return [[pnorm(sch['formes'][o][vj]) for vj in vs] for o in F]


def chute_L3prime(sch, F, t, d=None):
    """Minorant de |F| - rang N_F(t) donné par L3' : somme_h (m_h - d_h - b_h)_+ ."""
    G = sch['groupes'][t]
    g = groupe_de(G, sch['n'])
    if d is None:
        d = dims(sch, t)
    m = {}
    b = {}
    for o in F:
        e, v = sch['occ'][o]
        m[g[v]] = m.get(g[v], 0) + 1
        a = sch['alpha'][t][e]
        b[a] = b.get(a, 0) + 1
    return sum(max(0, m[h] - d[h] - b.get(h, 0)) for h in m)


def chute_L3(sch, F, t, d=None):
    """Minorant de L3 (forme de la carte) : k - mauvais - rho_t(F)."""
    G = sch['groupes'][t]
    g = groupe_de(G, sch['n'])
    if d is None:
        d = dims(sch, t)
    touches = {g[sch['occ'][o][1]] for o in F}
    mauvais = sum(1 for o in F if sch['alpha'][t][sch['occ'][o][0]] in touches)
    rhoF = sum(d[h] for h in touches)
    return len(F) - mauvais - rhoF


def rang_famille_en(sch, F, t):
    vs = [sch['occ'][o][1] for o in F]
    return rank([[peval(sch['formes'][o][vj], t) for vj in vs] for o in F])
