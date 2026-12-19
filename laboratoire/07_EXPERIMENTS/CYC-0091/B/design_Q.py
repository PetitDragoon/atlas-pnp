# CYC-0091, explorateur B : design EXACT sur Q (fractions) de degré d pour G_{k,r},
# invariant par H = diédral x S3, puis vérification sur le système NON réduit.
#
# But (lemme L0 et question 1) : un design rationnel lambda de degré d dont les dénominateurs
# n'ont que des facteurs premiers dans un ensemble fini E donne, pour tout p hors de E, un design
# sur F_p par réduction (les équations sont à coefficients entiers 0, ±1) : d_NS^{F_p} >= d + 1.
# Le programme imprime le ppcm des dénominateurs et sa factorisation.
#
# Vérification indépendante : on reconstruit lambda sur TOUTES les colorations partielles propres
# d'au plus d sommets (sans orbites) et on contrôle lambda(vide) = 1 et
#   lambda(alpha) = somme_a lambda(alpha + {v=a})  pour |alpha| <= d-1, v hors du domaine.
# Usage : python3 -B design_Q.py k r d [fichier_sortie]
import sys, itertools, time
from fractions import Fraction
from math import lcm


def graphe(k, r):
    n = 2 * k + 1
    idx = lambda v, i: i * n + (v % n)
    z = n * (r + 1)
    N = z + 1
    E = set()
    for v in range(n):
        E.add(frozenset((idx(v, 0), idx(v + 1, 0))))
        for i in range(r):
            E.add(frozenset((idx(v, i), idx(v + 1, i + 1))))
            E.add(frozenset((idx(v + 1, i), idx(v, i + 1))))
        E.add(frozenset((z, idx(v, r))))
    adj = [set() for _ in range(N)]
    for e in E:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    grp = []
    for t in range(n):
        for f in (1, -1):
            g = [idx(f * v + t, i) for i in range(r + 1) for v in range(n)] + [z]
            assert {frozenset((g[a], g[b])) for a, b in map(tuple, E)} == E
            for c in itertools.permutations(range(3)):
                grp.append((g, c))
    return N, adj, grp


def factoriser(m):
    f, q = [], 2
    while q * q <= m:
        while m % q == 0:
            f.append(q)
            m //= q
        q += 1
    if m > 1:
        f.append(m)
    return f


def main():
    k, r, d = map(int, sys.argv[1:4])
    sortie = sys.argv[4] if len(sys.argv) > 4 else None
    t0 = time.time()
    N, adj, H = graphe(k, r)

    def canon(alpha):
        return min(tuple(sorted((g[v], c[a]) for v, a in alpha)) for g, c in H)

    niveaux = [[()]]
    num = {(): 0}
    lignes = []
    for e in range(1, d + 1):
        nouv = set()
        for alpha in niveaux[e - 1]:
            dom = dict(alpha)
            for v in range(N):
                if v in dom:
                    continue
                row = {num[alpha]: Fraction(-1)}
                for a in range(3):
                    if any(dom.get(w) == a for w in adj[v]):
                        continue
                    beta = canon(alpha + ((v, a),))
                    if beta not in num:
                        num[beta] = len(num)
                        nouv.add(beta)
                    row[num[beta]] = row.get(num[beta], Fraction(0)) + 1
                lignes.append(row)
        niveaux.append(sorted(nouv))
    # élimination exacte, pivot = plus grande colonne
    piv = {}
    for row in lignes:
        row = dict(row)
        while row:
            c = max(row)
            if c in piv:
                f = row[c]
                for cc, vv in piv[c].items():
                    x = row.get(cc, 0) - f * vv
                    if x:
                        row[cc] = x
                    else:
                        row.pop(cc, None)
            else:
                inv = Fraction(1) / row[c]
                piv[c] = {cc: vv * inv for cc, vv in row.items()}
                break
    if 0 in piv:
        print(f"G_{{{k},{r}}} : réfutation de degré {d} sur Q (pas de design)")
        return
    lam = [Fraction(0)] * len(num)
    lam[0] = Fraction(1)
    for c in range(1, len(num)):
        if c in piv:
            lam[c] = -sum(vv * lam[cc] for cc, vv in piv[c].items() if cc != c)
    # vérification sur le système réduit
    for row in lignes:
        assert sum(vv * lam[cc] for cc, vv in row.items()) == 0
    # vérification sur le système NON réduit
    inv_num = {b: lam[i] for b, i in num.items()}
    def L(alpha):
        return inv_num[canon(alpha)]
    nb = 0
    props = [()]
    for e in range(0, d):
        suivant = []
        for alpha in props:
            dom = dict(alpha)
            for v in range(N):
                if v in dom:
                    continue
                s = Fraction(0)
                for a in range(3):
                    if any(dom.get(w) == a for w in adj[v]):
                        continue
                    s += L(alpha + ((v, a),))
                assert s == L(alpha), (alpha, v)
                nb += 1
        if e < d - 1:
            vus = set()
            for alpha in props:
                dom = dict(alpha)
                m = max([v for v, a in alpha], default=-1)
                for v in range(m + 1, N):
                    for a in range(3):
                        if any(dom.get(w) == a for w in adj[v]):
                            continue
                        suivant.append(alpha + ((v, a),))
            props = suivant
    den = 1
    for x in lam:
        den = lcm(den, x.denominator)
    print(f"G_{{{k},{r}}} : design de degré {d} sur Q, {len(num)} orbites (|H| = {len(H)}), rang {len(piv)} ; "
          f"{len(lignes)} équations réduites et {nb} équations non réduites vérifiées ; "
          f"ppcm des dénominateurs = {den} = {' x '.join(map(str, factoriser(den)))} ; "
          f"numérateur max = {max(abs(x.numerator) for x in lam)}  [{time.time() - t0:.1f} s]")
    if sortie:
        with open(sortie, 'w') as f:
            f.write(f"# design exact sur Q de degré {d} pour G_{{{k},{r}}} ; représentant canonique (liste (sommet, couleur)) : valeur\n")
            for b, i in sorted(num.items(), key=lambda t: t[1]):
                f.write(f"{list(b)} : {lam[i]}\n")


if __name__ == '__main__':
    main()
