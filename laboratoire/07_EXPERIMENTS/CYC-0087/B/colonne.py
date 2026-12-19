# CYC-0087, explorateur B : l'enroulement de classe K_m d'une colonne, et l'étape finale locale.
# K_m (polynôme de degré 2 en z et la colonne m) : marche de classe
#   z -> niveaux pairs décroissants -> niveaux impairs croissants -> z,
# le pas adjacent à z (z-(m,r)) compte rho, chaque pas de distance 2 compte -2 rho,
# avec rho(a,b) = s(a,b) - s(b,a), s(a,b) = sum_c x_{a,c} x_{b,c+1}.
# Test : degré NS (sur F_p, p grand, primal sans symétrie) du système
#   P(W) U {K_0},  W = {z} U colonne 0  (seule arête : z-(0,r)).
import sys, itertools
from fractions import Fraction
P = 1000003

def marche_classe(r):
    pairs = list(range(r, -1, -2)) if r % 2 == 0 else list(range(r-1, -1, -2))
    impairs = list(range(1, r+1, 2)) if r % 2 == 0 else list(range(1, r+1, 2))
    seq = pairs + impairs           # niveaux dans l'ordre de la marche
    top_debut = (r % 2 == 0)        # (m,r) en tête si r pair, en queue sinon
    return seq, top_debut

def poly_K(r, var_niveau, var_z):
    # renvoie dict {monôme (frozenset de variables) : coefficient entier}
    seq, top_debut = marche_classe(r)
    pts = ['z'] + seq + ['z']
    poly = {}
    def add_rho(a, b, coef):
        for c in range(3):
            for (u, cu, v, cv, sg) in ((a, c, b, (c+1) % 3, 1), (b, c, a, (c+1) % 3, -1)):
                m = frozenset([var(u, cu), var(v, cv)])
                poly[m] = poly.get(m, 0) + sg*coef
    def var(u, c):
        return var_z(c) if u == 'z' else var_niveau(u, c)
    for j in range(len(pts)-1):
        a, b = pts[j], pts[j+1]
        un_pas = (j == 0 and top_debut) or (j == len(pts)-2 and not top_debut)
        add_rho(a, b, 1 if un_pas else -2)
    return {m: c for m, c in poly.items() if c}

def valeurs_K(r):
    # valeurs de K sur tous les états (c_z = 0, c(m,r) != 0)
    vals = set()
    for s in itertools.product(range(3), repeat=r+1):
        if s[r] == 0: continue
        x = {('n', i, c): int(s[i] == c) for i in range(r+1) for c in range(3)}
        x.update({('z', c): int(c == 0) for c in range(3)})
        K = poly_K(r, lambda i, c: ('n', i, c), lambda c: ('z', c))
        vals.add(sum(coef*all(x[v] for v in m) for m, coef in K.items()))
    return sorted(vals)

def ns_degre(nv, aretes, extra, dmax, p=P, cible=None):
    # p = 0 : rationnels exacts. cible : si donnée, on teste l'appartenance de ce polynôme
    # (au lieu de 1) à l'espace de degré d.
    # primal : lignes m*q, m colorations partielles, réduites (U et B quotientés) ; 1 dans l'espace ?
    var = lambda v, a: (v, a)
    axes = []
    for v in range(nv):
        axes.append(({frozenset([(v, a)]): 1 for a in range(3)} | {frozenset(): -1}, 1))
    for (u, v) in aretes:
        for a in range(3): axes.append(({frozenset([(u, a), (v, a)]): 1}, 2))
    for q in extra:
        axes.append((q, max(len(m) for m in q)))
    def mul(m, q):
        out = {}
        for t, c in q.items():
            x = m | t
            if len({v for v, a in x}) < len(x): continue   # deux couleurs sur un sommet : U
            out[x] = (out.get(x, 0) + c) % p if p else out.get(x, 0) + c
        return {t: c for t, c in out.items() if c}
    for d in range(1, dmax+1):
        idx = {frozenset(): 0}; piv = {}
        def col(t):
            if t not in idx: idx[t] = len(idx)
            return idx[t]
        def red(row):
            while row:
                c = max(row)
                if c in piv:
                    f = row[c]
                    for cc, vv in piv[c].items():
                        x = row.get(cc, 0) - f*vv
                        if p: x %= p
                        if x: row[cc] = x
                        else: row.pop(cc, None)
                else:
                    inv = pow(row[c], p-2, p) if p else 1/Fraction(row[c])
                    piv[c] = {cc: (vv*inv % p if p else vv*inv) for cc, vv in row.items()}
                    return
            return
        # ordonner les colonnes par degré croissant pour que 1 soit réduit en dernier
        for e in range(d+1):
            for vs in itertools.combinations(range(nv), e):
                for cs in itertools.product(range(3), repeat=e):
                    col(frozenset(zip(vs, cs)))
        for q, dq in axes:
            for e in range(0, d-dq+1):
                for vs in itertools.combinations(range(nv), e):
                    for cs in itertools.product(range(3), repeat=e):
                        row = mul(frozenset(zip(vs, cs)), q)
                        row = {col(t): c for t, c in row.items()}
                        if row: red(row)
        if cible is None:
            if 0 in piv: return d
        else:
            row = {col(t): (c % p if p else c) for t, c in cible.items()}
            row = {c: x for c, x in row.items() if x}
            # réduction sans insertion
            while row:
                c = max(row)
                if c not in piv: break
                f = row[c]
                for cc, vv in piv[c].items():
                    x = row.get(cc, 0) - f*vv
                    if p: x %= p
                    if x: row[cc] = x
                    else: row.pop(cc, None)
            if not row: return d
    return None

if __name__ == '__main__':
    rmax = int(sys.argv[1]); dmax = int(sys.argv[2])
    for r in range(1, rmax+1):
        nv = r+2; z = r+1
        K = poly_K(r, lambda i, c: (i, c), lambda c: (z, c))
        d = ns_degre(nv, [(z, r)], [K], dmax)
        print(f"r={r} : valeurs de K sur les états = {valeurs_K(r)} ; degré NS de P(z U colonne) U {{K}} = {d if d else '> %d' % dmax}", flush=True)
