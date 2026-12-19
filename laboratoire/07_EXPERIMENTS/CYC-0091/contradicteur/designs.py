"""CYC-0091, contradicteur : contre-épreuve indépendante du théorème B1 (designs de degré 4) et d'une
valeur calculée sur F_3 (degré 5 de G_{2,1}).

Code neuf, bibliothèque standard ; n'importe rien de B ni du rédacteur. Lemme 0.3 du brouillon :
un design de degré d est une fonction lambda sur les colorations partielles propres de taille <= d, avec
lambda(vide) = 1 et lambda(alpha) = sum_a lambda(alpha + (v:a)) pour |alpha| <= d - 1, v hors du domaine
(lambda = 0 sur les extensions impropres). On cherche un design invariant par un groupe H
(automorphismes diédraux du graphe x permutations de couleurs) : inconnues = orbites.
- Existence d'un design invariant => existence d'un design (on vérifie la solution sur TOUTES les
  équations non réduites), donc d_NS > d sur ce corps.
- Si |H| est inversible dans le corps, l'absence de design invariant => absence de design (moyenne
  sur H), donc une réfutation de degré d existe.
Usage : python3 -B designs.py k r d corps groupe
   corps : un premier p, ou Q ; groupe : 60 (D_n x S_3), 20 (D_n x <(1 2)>), 10 (D_n), 6 (S_3), 1.
"""
import sys
import time
import itertools
from fractions import Fraction
from math import lcm


def graphe(k, r):
    n = 2 * k + 1
    idx = {}
    for i in range(r + 1):
        for v in range(n):
            idx[(v, i)] = len(idx)
    idx['z'] = len(idx)
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset((idx[(v, 0)], idx[(w, 0)])))
        for i in range(r):
            E.add(frozenset((idx[(v, i)], idx[(w, i + 1)])))
            E.add(frozenset((idx[(w, i)], idx[(v, i + 1)])))
        E.add(frozenset((idx['z'], idx[(v, r)])))
    return n, idx, E


def groupe(k, r, code):
    n, idx, E = graphe(k, r)
    inv = {i: x for x, i in idx.items()}
    autos = []
    if code in (60, 20, 10):
        for s in (1, -1):
            for c in range(n):
                f = [0] * len(idx)
                for i, x in inv.items():
                    f[i] = idx['z'] if x == 'z' else idx[((s * x[0] + c) % n, x[1])]
                assert all(frozenset((f[a], f[b])) in E for a, b in (tuple(e) for e in E))
                autos.append(tuple(f))
    else:
        autos = [tuple(range(len(idx)))]
    if code in (60, 6):
        cols = list(itertools.permutations(range(3)))
    elif code == 20:
        cols = [(0, 1, 2), (1, 0, 2)]
    else:
        cols = [(0, 1, 2)]
    return [(f, g) for f in autos for g in cols]


def propre(col, adj):
    return all(col.get(w) != a for u, a in col.items() for w in adj[u])


def main():
    k, r, d = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    corps = sys.argv[4]
    code = int(sys.argv[5])
    p = None if corps == 'Q' else int(corps)
    t0 = time.time()
    n, idx, E = graphe(k, r)
    NV = len(idx)
    adj = {u: set() for u in range(NV)}
    for e in E:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    H = groupe(k, r, code)
    # colorations partielles propres de taille <= d (tuples triés de (sommet, couleur))
    colos = [()]
    niveau = [()]
    for t in range(1, d + 1):
        nouveau = []
        for al in niveau:
            m = al[-1][0] if al else -1
            dom = dict(al)
            for v in range(m + 1, NV):
                for a in range(3):
                    if all(dom.get(w) != a for w in adj[v]):
                        nouveau.append(al + ((v, a),))
        colos += nouveau
        niveau = nouveau
    def canon(al):
        return min(tuple(sorted((f[v], g[a]) for v, a in al)) for f, g in H)
    orb = {}
    rep = {}
    for al in colos:
        c = canon(al)
        if c not in rep:
            rep[c] = len(rep)
        orb[al] = rep[c]
    nb_inc = len(rep)
    # équations non réduites : (alpha, v) ; réduites : dédoublonnées sur les orbites
    def eq_de(al, v):
        dom = dict(al)
        row = {orb[al]: 1}
        for a in range(3):
            if all(dom.get(w) != a for w in adj[v]):
                be = tuple(sorted(al + ((v, a),)))
                o = orb[be]
                row[o] = row.get(o, 0) - 1
        return {o: c for o, c in row.items() if c}
    eqs = set()
    nonred = 0
    for al in colos:
        if len(al) >= d:
            continue
        dom = dict(al)
        for v in range(NV):
            if v in dom:
                continue
            nonred += 1
            row = eq_de(al, v)
            eqs.add(tuple(sorted(row.items())))
    eqs = [dict(e) for e in eqs if e]
    # normalisation : lambda(vide) = 1 -> colonne « membre droit » = -1
    vide = orb[()]
    # élimination : inconnues 0..nb_inc-1, membre droit à part
    if p is None:
        conv = lambda x: Fraction(x)
        inv = lambda x: 1 / x
        nul = lambda x: x == 0
        red = lambda x: x
    else:
        conv = lambda x: x % p
        inv = lambda x: pow(x, p - 2, p)
        nul = lambda x: x % p == 0
        red = lambda x: x % p
    lignes = [({o: conv(c) for o, c in e.items()}, conv(0)) for e in eqs]
    lignes.append(({vide: conv(1)}, conv(1)))
    piv = {}
    incoherent = False
    for row, rhs in lignes:
        row = {o: c for o, c in row.items() if not nul(c)}
        while row:
            l = min(row)
            if l not in piv:
                iv = inv(row[l])
                piv[l] = ({o: red(c * iv) for o, c in row.items()}, red(rhs * iv))
                break
            prow, prhs = piv[l]
            f = row[l]
            for o, c in prow.items():
                y = red(row.get(o, 0) - f * c)
                if nul(y):
                    row.pop(o, None)
                else:
                    row[o] = y
            rhs = red(rhs - f * prhs)
        if not row and not nul(rhs):
            incoherent = True
            break
    rang = len(piv)
    if incoherent:
        print(f'G_{{{k},{r}}} d={d} corps={corps} |H|={len(H)} : {len(colos)} colorations, {nb_inc} orbites, '
              f'{len(eqs)} équations réduites, {nonred} non réduites ; AUCUN design invariant '
              f'({"donc aucun design : réfutation de degré d" if (p is None or len(H) % p) else "|H| non inversible : rien sur les designs non invariants"}) '
              f'[{time.time()-t0:.1f} s]')
        return
    # solution particulière : variables libres = 0, remontée
    sol = {}
    for l in sorted(piv, reverse=True):
        prow, prhs = piv[l]
        s = prhs
        for o, c in prow.items():
            if o != l:
                s = red(s - c * sol.get(o, conv(0)))
        sol[l] = s
    lam = lambda al: sol.get(orb[al], conv(0))
    # vérification sur toutes les équations non réduites
    ok = nul(lam(()) - conv(1))
    for al in colos:
        if len(al) >= d:
            continue
        dom = dict(al)
        for v in range(NV):
            if v in dom:
                continue
            s = lam(al)
            for a in range(3):
                if all(dom.get(w) != a for w in adj[v]):
                    s = red(s - lam(tuple(sorted(al + ((v, a),)))))
            if not nul(s):
                ok = False
    extra = ''
    if p is None:
        dens = lcm(*[x.denominator for x in sol.values()])
        extra = f' ; ppcm des dénominateurs = {dens}'
    print(f'G_{{{k},{r}}} d={d} corps={corps} |H|={len(H)} : {len(colos)} colorations, {nb_inc} orbites, '
          f'{len(eqs)} équations réduites, rang {rang} ; design trouvé ; vérifié sur {nonred} équations non réduites : '
          f'{ok}{extra} [{time.time()-t0:.1f} s]')
    assert ok


if __name__ == '__main__':
    main()
