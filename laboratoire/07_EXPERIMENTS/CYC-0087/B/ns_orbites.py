# CYC-0087, explorateur B : degré exact du Nullstellensatz (codage booléen figé)
# pour G_{k,r} = M_r(C_{2k+1}) sur F_p, par le système dual réduit aux orbites.
#
# Principe (démontré dans le rapport, rubrique Dérivation) : une réfutation de
# degré d existe ssi il n'existe aucune fonctionnelle lambda sur les colorations
# partielles PROPRES d'au plus d sommets, avec lambda(vide) = 1 et
#   lambda(alpha) = somme_a lambda(alpha + {v=a})   pour |dom alpha| <= d-1, v hors dom,
# (les extensions impropres valent 0). Le système est invariant par
# H = Aut(cycle) x (groupe de couleurs) ; si |H| est inversible dans F_p, on peut
# chercher lambda constante sur les orbites (moyenne sur H). On teste donc si
# e_vide appartient à l'espace des lignes du système homogène réduit.
#
# Usage : python3 -B ns_orbites.py k r p dmax
import sys, time, itertools
from fractions import Fraction

def graphe(k, r):
    n = 2*k+1
    idx = lambda v, i: i*n + (v % n)
    z = n*(r+1)
    N = z+1
    E = set()
    for v in range(n):
        E.add(frozenset((idx(v, 0), idx(v+1, 0))))
        for i in range(r):
            E.add(frozenset((idx(v, i), idx(v+1, i+1))))
            E.add(frozenset((idx(v+1, i), idx(v, i+1))))
        E.add(frozenset((z, idx(v, r))))
    adj = [set() for _ in range(N)]
    for e in E:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    rot = [idx(v+1, i) for i in range(r+1) for v in range(n)] + [z]
    ref = [idx(-v, i) for i in range(r+1) for v in range(n)] + [z]
    return N, E, adj, rot, ref

def groupe_sommets(N, gens, E):
    ident = tuple(range(N))
    G = {ident}; front = [ident]
    while front:
        nf = []
        for g in front:
            for h in gens:
                c = tuple(h[g[x]] for x in range(N))
                if c not in G: G.add(c); nf.append(c)
        front = nf
    for g in G:  # contrôle : ce sont des automorphismes
        assert {frozenset((g[a], g[b])) for a, b in map(tuple, E)} == E
    return sorted(G)

def groupe_couleurs(p):
    S3 = list(itertools.permutations(range(3)))
    if p == 0 or 6 % p != 0:
        return S3
    if p == 3:
        return [(0, 1, 2), (0, 2, 1)]      # ordre 2, premier à 3
    if p == 2:
        return [(0, 1, 2), (1, 2, 0), (2, 0, 1)]  # ordre 3, impair
    raise ValueError

def resoudre(k, r, p, dmax, verbose=True):
    N, E, adj, rot, ref = graphe(k, r)
    gens = [rot] if p == 2 else [rot, ref]  # p=2 : rotations seules (ordre impair)
    return resoudre_graphe(N, E, adj, gens, p, dmax, f"G_{{{k},{r}}}", verbose)

def resoudre_graphe(N, E, adj, gens, p, dmax, nom, verbose=True, fenetre=None):
    # fenetre : prédicat (invariant par H) sur l'ensemble de sommets dom(alpha)+{v} ;
    # seules les équations qui le vérifient sont posées (réfutation « localisée »).
    t0 = time.time()
    GV = groupe_sommets(N, gens, E)
    GC = groupe_couleurs(p)
    H = [(g, c) for g in GV for c in GC]
    assert p == 0 or len(H) % p != 0  # p = 0 : rationnels exacts (Fraction)
    def canon(alpha):  # alpha : tuple trié de (v, a)
        best = None
        for g, c in H:
            t = tuple(sorted((g[v], c[a]) for v, a in alpha))
            if best is None or t < best: best = t
        return best
    niveaux = [[()]]
    num = {(): 0}
    pivots = {}  # colonne de tête -> ligne normalisée (dict), tête = plus grande colonne
    def reduire(row):
        while row:
            c = max(row)
            if c in pivots:
                f = row[c]; pr = pivots[c]
                for cc, vv in pr.items():
                    x = row.get(cc, 0) - f*vv
                    if p: x %= p
                    if x: row[cc] = x
                    else: row.pop(cc, None)
            else:
                inv = pow(row[c], p-2, p) if p else 1/Fraction(row[c])
                for cc in row: row[cc] = row[cc]*inv % p if p else row[cc]*inv
                pivots[c] = row
                return True
        return False
    resultats = []
    for d in range(1, dmax+1):
        # niveau d : orbites de colorations partielles propres à d sommets
        nouveau = set()
        for alpha in niveaux[d-1]:
            dom = {v for v, a in alpha}
            for v in range(N):
                if v in dom: continue
                for a in range(3):
                    if any(w in dom and dict(alpha)[w] == a for w in adj[v]):
                        continue
                    nouveau.add(canon(tuple(sorted(alpha + ((v, a),)))))
        nouveau = sorted(nouveau)
        for beta in nouveau: num[beta] = len(num)
        niveaux.append(nouveau)
        # équations pour |dom alpha| = d-1 (les niveaux inférieurs sont déjà posés
        # et restent valables au degré d : le système de degré d contient celui de degré d-1)
        neq = 0
        for alpha in niveaux[d-1]:
            dom = dict(alpha)
            for v in range(N):
                if v in dom: continue
                if fenetre is not None and not fenetre(frozenset(dom) | {v}): continue
                row = {}
                for a in range(3):
                    if any(dom.get(w) == a for w in adj[v]): continue
                    c = num[canon(tuple(sorted(alpha + ((v, a),))))]
                    row[c] = (row.get(c, 0) + 1) % p if p else row.get(c, 0) + 1
                c0 = num[alpha]
                row[c0] = (row.get(c0, 0) - 1) % p if p else row.get(c0, 0) - 1
                row = {c: x for c, x in row.items() if x}
                if row: reduire(row); neq += 1
        refute = 0 in pivots
        resultats.append((d, len(nouveau), neq, len(pivots), refute))
        if verbose:
            print(f"{nom} p={p} d={d} : orbites niveau d={len(nouveau)}, "
                  f"inconnues={len(num)}, équations ajoutées={neq}, rang={len(pivots)}, "
                  f"réfutation={'OUI' if refute else 'non'}  [{time.time()-t0:.1f} s]", flush=True)
        if refute:
            break
    return resultats

if __name__ == '__main__':
    k, r, p, dmax = map(int, sys.argv[1:5])
    resoudre(k, r, p, dmax)
