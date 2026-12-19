# CYC-0091, explorateur B : D_col^{F_p}(r), degré NS du système local P({z} U colonne) U {K}
# (seule arête z-(0,r)), sur F_p, par le système dual réduit aux orbites de couleurs (S3).
#
# K est le polynôme de classe du cycle 87 (07_EXPERIMENTS/CYC-0087/B/colonne.py, poly_K, importé
# en lecture seule). Les permutations de couleurs envoient K sur ±K : l'idéal est invariant, et
# |S3| = 6 est inversible pour p >= 5, d'où une décision exacte avec des lambda invariantes.
# Si K s'annule modulo p sur un état (c_z, colonne) propre, le système local a une solution
# et D_col = infini : le programme le signale sans calcul.
# Rôle (lemme L6) : sur F_p, p != 2, d_NS(G_{k,r}) <= 1 + D_col^{F_p}(r) pour tout k
# (théorème 2 (a) du cycle 87).
# Usage : python3 -B dcol_fp.py p rmin rmax dmax
import sys, itertools, time
sys.path.insert(0, '../../CYC-0087/B')
from colonne import poly_K  # noqa: E402


def canon(alpha):
    # alpha : tuple trié de (sommet, couleur) ; forme normale sous S3 : couleurs renommées
    # par ordre d'apparition (sommets croissants).
    ren = {}
    out = []
    for v, a in alpha:
        if a not in ren:
            ren[a] = len(ren)
        out.append((v, ren[a]))
    return tuple(out)


def valeurs_K(r, K):
    vals = set()
    zz = r + 1
    for s in itertools.product(range(3), repeat=r + 2):
        if s[r] == s[zz]:
            continue
        col = {(v, s[v]) for v in range(r + 2)}
        vals.add(sum(c for m, c in K.items() if m <= col))
    return sorted(vals)


def dcol(p, r, dmax):
    nv = r + 2
    zz = r + 1
    K = poly_K(r, lambda i, c: (i, c), lambda c: (zz, c))
    vals = valeurs_K(r, K)
    if any(v % p == 0 for v in vals):
        return None, vals, 'K s\'annule modulo p sur un état : système local satisfiable, D_col = infini'
    adj = {v: set() for v in range(nv)}
    adj[zz].add(r)
    adj[r].add(zz)
    Kt = [(tuple(sorted(m)), c % p) for m, c in K.items()]
    num = {(): 0}
    niveaux = [[()]]
    piv = {}

    def col(alpha):
        b = canon(alpha)
        if b not in num:
            num[b] = len(num)
        return num[b]

    def reduire(row):
        while row:
            c = max(row)
            if c in piv:
                f = row[c]
                for cc, vv in piv[c].items():
                    x = (row.get(cc, 0) - f * vv) % p
                    if x:
                        row[cc] = x
                    else:
                        row.pop(cc, None)
            else:
                inv = pow(row[c], p - 2, p)
                piv[c] = {cc: vv * inv % p for cc, vv in row.items()}
                return

    def propre(alpha):
        d = {}
        for v, a in alpha:
            if v in d and d[v] != a:
                return None
            d[v] = a
        for v, a in d.items():
            for w in adj[v]:
                if d.get(w) == a:
                    return None
        return tuple(sorted(d.items()))

    for d in range(1, dmax + 1):
        # niveau d
        nouv = set()
        for alpha in niveaux[d - 1]:
            dom = dict(alpha)
            for v in range(nv):
                if v in dom:
                    continue
                for a in range(3):
                    g = propre(alpha + ((v, a),))
                    if g is not None:
                        nouv.add(canon(g))
        for b in sorted(nouv):
            col(b)
        niveaux.append(sorted(nouv))
        # lignes S : |alpha| = d-1
        for alpha in niveaux[d - 1]:
            dom = dict(alpha)
            for v in range(nv):
                if v in dom:
                    continue
                row = {num[alpha]: p - 1}
                for a in range(3):
                    g = propre(alpha + ((v, a),))
                    if g is not None:
                        c = col(g)
                        row[c] = (row.get(c, 0) + 1) % p
                row = {c: x for c, x in row.items() if x}
                if row:
                    reduire(row)
        # lignes K : beta.K avec |beta| = d-2 (les tailles inférieures sont déjà posées)
        if d >= 2:
            for beta in niveaux[d - 2]:
                row = {}
                for m, c in Kt:
                    g = propre(beta + m)
                    if g is None:
                        continue
                    cc = col(g)
                    row[cc] = (row.get(cc, 0) + c) % p
                row = {c: x for c, x in row.items() if x}
                if row:
                    reduire(row)
        if 0 in piv:
            return d, vals, f'{len(num)} orbites, rang {len(piv)}'
    return None, vals, f'> {dmax} ({len(num)} orbites, rang {len(piv)})'


if __name__ == '__main__':
    p, rmin, rmax, dmax = map(int, sys.argv[1:5])
    for r in range(rmin, rmax + 1):
        t0 = time.time()
        d, vals, info = dcol(p, r, dmax)
        print(f"p={p} r={r} : valeurs de K = {vals} ; D_col = {d if d else '—'} ({info})  [{time.time() - t0:.1f} s]", flush=True)
