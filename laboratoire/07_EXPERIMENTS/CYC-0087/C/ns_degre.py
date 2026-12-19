"""Degre NS exact de P(G_{k,r}) sur F_p, par algebre lineaire (forme duale : les « designs »).

Reduction utilisee (standard, rappelee dans le rapport) :
 * modulo les axiomes booleens on travaille avec des monomes multilineaires ;
 * tout monome multilineaire de degre <= d contenant x_{v,a}x_{v,b} (a != b) ou x_{u,a}x_{v,a} (uv arete)
   est lui-meme un multiple m*p de degre <= d d'un axiome (U) ou (A) : on les quotiente ;
 * il reste les monomes = colorations partielles propres alpha (|alpha| <= d) et les lignes
   ML(m * S_v) projetees :  sum_a e[alpha + (v:a)] - e[alpha],  |alpha| <= d-1, v hors de dom(alpha).
 1 a une refutation de degre <= d  <=>  e[vide] est dans l'espace engendre par ces lignes.
Reduction par symetrie (optionnelle) : si le groupe H (automorphismes du graphe x permutations des
couleurs) a un ordre inversible dans F_p, un design existe ssi un design H-invariant existe ; on
travaille alors sur les orbites. Le programme verifie gcd(|H|, p) = 1.
Usage : python3 ns_degre.py k r p dmax [sym|nosym]   (p = 0 : corps Q, arithmetique exacte Fraction)
"""
import sys
import itertools
from fractions import Fraction
from commun import graphe


def groupe(n, N, z, s, r, p, utiliser):
    if not utiliser:
        return [(tuple(range(N)), (0, 1, 2))]
    rot = [None] * N; ref = [None] * N
    for i in range(r + 1):
        for v in range(n):
            rot[s(v, i)] = s(v + 1, i)
            ref[s(v, i)] = s(-v, i)
    rot[z] = z; ref[z] = z
    vperms = set()
    cur = tuple(range(N))
    gens = [tuple(rot), tuple(ref)]
    # sous-groupe engendre
    frontier = [cur]; vperms.add(cur)
    while frontier:
        g = frontier.pop()
        for h in gens:
            gh = tuple(h[g[x]] for x in range(N))
            if gh not in vperms:
                vperms.add(gh); frontier.append(gh)
    cperms = list(itertools.permutations(range(3)))
    # choisir le plus grand sous-groupe d'ordre premier a p parmi quelques candidats
    rots = set()
    g = tuple(range(N))
    for _ in range(n):
        rots.add(g); g = tuple(rot[g[x]] for x in range(N))
    c3 = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    c2 = [(0, 1, 2), (1, 0, 2)]
    cands = [(vperms, cperms), (vperms, c3), (vperms, c2), (rots, cperms), (rots, c3), (rots, c2),
             (vperms, [(0, 1, 2)]), (rots, [(0, 1, 2)]), ({tuple(range(N))}, cperms),
             ({tuple(range(N))}, c3), ({tuple(range(N))}, c2)]
    best = [(tuple(range(N)), (0, 1, 2))]
    for V, C in cands:
        order = len(V) * len(C)
        if (p == 0 or order % p != 0) and order > len(best):
            best = [(vp, cp) for vp in V for cp in C]
    return best


def canon(alpha, H):
    best = None
    for vp, cp in H:
        img = tuple(sorted((vp[v], cp[a]) for v, a in alpha))
        if best is None or img < best:
            best = img
    return best


def degre_ns(k, r, p, dmax, sym=True, verbeux=True):
    n, N, z, s, E = graphe(k, r)
    adj = [set() for _ in range(N)]
    for u, v in E:
        adj[u].add(v); adj[v].add(u)
    H = groupe(n, N, z, s, r, p, sym)
    if verbeux:
        print(f'G_{{{k},{r}}}: {N} sommets, {len(E)} aretes ; F_{p} ; |H| = {len(H)}', flush=True)
    resultats = {}
    for d in range(1, dmax + 1):
        # orbites de colorations partielles propres de taille <= d, par extension
        niveaux = [{(): None}]
        for t in range(1, d + 1):
            nouv = {}
            for alpha in niveaux[-1]:
                dom = {v for v, _ in alpha}
                col = dict(alpha)
                for v in range(N):
                    if v in dom:
                        continue
                    for a in range(3):
                        if any(col.get(w) == a for w in adj[v]):
                            continue
                        beta = canon(alpha + ((v, a),), H)
                        nouv[beta] = None
            niveaux.append(nouv)
        idx = {}
        for t in range(d, -1, -1):
            for alpha in niveaux[t]:
                idx[alpha] = len(idx)  # indices petits = grandes tailles ; pivot = indice min
        base = {}  # pivot -> ligne (dict col->coef), coef pivot = 1

        def inserer(row):
            while row:
                piv = min(row)
                if piv in base:
                    c = row[piv]
                    for col, v in base[piv].items():
                        nv = (row.get(col, 0) - c * v)
                        nv = nv % p if p else nv
                        if nv:
                            row[col] = nv
                        else:
                            row.pop(col, None)
                else:
                    if p:
                        inv = pow(row[piv], p - 2, p)
                        base[piv] = {col: (v * inv) % p for col, v in row.items()}
                    else:
                        inv = Fraction(1) / row[piv]
                        base[piv] = {col: v * inv for col, v in row.items()}
                    return True
            return False

        nlignes = 0
        for t in range(0, d):
            for alpha in niveaux[t]:
                dom = {v for v, _ in alpha}
                col = dict(alpha)
                for v in range(N):
                    if v in dom:
                        continue
                    row = {}
                    for a in range(3):
                        if any(col.get(w) == a for w in adj[v]):
                            continue
                        c = idx[canon(alpha + ((v, a),), H)]
                        row[c] = row.get(c, 0) + 1
                    c = idx[alpha]
                    row[c] = row.get(c, 0) - 1
                    if p:
                        row = {c: v % p for c, v in row.items()}
                    row = {c: v for c, v in row.items() if v}
                    nlignes += 1
                    inserer(row)
        cible = {idx[()]: 1}
        refute = not inserer(dict(cible))
        resultats[d] = refute
        if verbeux:
            print(f'  d={d}: colonnes (orbites)={len(idx)} lignes={nlignes} rang={len(base) - (0 if refute else 1)} '
                  f'-> refutation de degre {d} : {"OUI" if refute else "non"}', flush=True)
        if refute:
            return d, resultats
    return None, resultats


if __name__ == '__main__':
    k, r, p, dmax = map(int, sys.argv[1:5])
    sym = (len(sys.argv) < 6 or sys.argv[5] != 'nosym')
    d, _ = degre_ns(k, r, p, dmax, sym)
    print(f'RESULTAT G_{{{k},{r}}} F_{p}: d_NS = {d if d else "> " + str(dmax)}')
