"""CYC-0086, explorateur B : seconde implantation, par énumération directe des
programmes, pour contrôler r(F) et r_ord(F) du moteur (comptage.py).

Mode « brut » : tous les programmes (16 types, fils parmi entrées, constantes
0 et 1, portes antérieures, fils ordonnés), sans aucune hypothèse ; on vérifie
au passage O1 (i) et (ii) sur les circuits de taille C(F).
Mode « élagué » : portes de l'un des dix types non dégénérés, fils distincts non
constants non ordonnés, fonction nouvelle (O1 (i), contrôlé en mode brut).

Une classe = orbite sous les renumérotations topologiques (sortie fixe) et
l'échange des fils avec transposition du type. Forme canonique par minimum.
Usage : python3 -B brute.py n k mode   (mode = brut | elague)
"""
import itertools
import json
import sys
from moteur import Moteur, bfs_etats, BASE

ND = [1, 2, 4, 6, 7, 8, 9, 11, 13, 14]  # tables phi(y,z) bit (2y+z) : non dégénérées
if BASE == 'ET':
    ND = [1, 2, 4, 7, 8, 11, 13, 14]  # huit types « ET »


def transp(phi):
    b0, b1, b2, b3 = phi & 1, (phi >> 1) & 1, (phi >> 2) & 1, (phi >> 3) & 1
    return b0 | (b2 << 1) | (b1 << 2) | (b3 << 3)


def appliquer(phi, Y, Z, FULL):
    r = 0
    nY, nZ = Y ^ FULL, Z ^ FULL
    if phi & 1:
        r |= nY & nZ
    if phi & 2:
        r |= nY & Z
    if phi & 4:
        r |= Y & nZ
    if phi & 8:
        r |= Y & Z
    return r


def main():
    n, k, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    M = Moteur(n)
    FULL = M.FULL
    niveaux, cout = bfs_etats(M, max(k - 1, 1), journal=lambda *a: None)

    def C(f):
        g = f ^ FULL if f & 1 else f
        if f == FULL:
            return 0
        if f in [x ^ FULL for x in M.X]:
            return 1
        return cout.get(g, 99)

    # fils : 0..n-1 entrées, n -> 0, n+1 -> 1, n+2+j -> porte j
    base = list(M.X) + [0, FULL]
    classes = {}   # F -> set(clés)
    rord = {}      # F -> nb de programmes (fils ordonnés)
    autos_bad = [0]
    degen = [0]

    def cle(prog):
        # renumérotations topologiques gardant la sortie en dernier
        best = None
        nauto = 0
        k_ = len(prog)
        for perm in itertools.permutations(range(k_ - 1)):
            pos = list(perm) + [k_ - 1]   # ancienne porte i -> nouvelle pos[i]
            ok = True
            for i, (phi, w1, w2) in enumerate(prog):
                for w in (w1, w2):
                    if w >= n + 2 and pos[w - n - 2] >= pos[i]:
                        ok = False
            if not ok:
                continue
            nouv = [None] * k_
            for i, (phi, w1, w2) in enumerate(prog):
                r1 = w1 if w1 < n + 2 else n + 2 + pos[w1 - n - 2]
                r2 = w2 if w2 < n + 2 else n + 2 + pos[w2 - n - 2]
                nouv[pos[i]] = min((phi, r1, r2), (transp(phi), r2, r1), key=lambda t: (t[1], t[2], t[0]))
            t = tuple(nouv)
            if best is None or t < best:
                best = t
        return best

    def nb_autos(prog):
        # automorphismes : renumérotation + échanges qui redonnent le même programme
        k_ = len(prog)
        c = 0
        for perm in itertools.permutations(range(k_ - 1)):
            pos = list(perm) + [k_ - 1]
            for sw in range(1 << k_):
                nouv = [None] * k_
                ok = True
                for i, (phi, w1, w2) in enumerate(prog):
                    r1 = w1 if w1 < n + 2 else n + 2 + pos[w1 - n - 2]
                    r2 = w2 if w2 < n + 2 else n + 2 + pos[w2 - n - 2]
                    if (sw >> i) & 1:
                        nouv[pos[i]] = (transp(phi), r2, r1)
                    else:
                        nouv[pos[i]] = (phi, r1, r2)
                if nouv == list(prog):
                    c += 1
        return c

    def rec(prog, vals):
        i = len(prog)
        nwires = n + 2 + i
        if mode == 'brut':
            paires = [(a, b) for a in range(nwires) for b in range(nwires)]
            types = [t for t in range(16) if BASE != 'ET' or t not in (6, 9)]
        else:
            cand = [w for w in range(nwires) if w < n or w >= n + 2]
            paires = [(a, b) for a in cand for b in cand if a < b]
            types = ND
        for (w1, w2) in paires:
            Y, Z = vals[w1], vals[w2]
            for phi in types:
                f = appliquer(phi, Y, Z, FULL)
                if mode != 'brut' and (f in vals):
                    continue
                if i == k - 1:
                    if C(f) != k:
                        continue
                    p = prog + [(phi, w1, w2)]
                    if mode == 'brut':
                        rord[f] = rord.get(f, 0) + 1
                        # contrôle O1 (i)
                        fs = vals[n + 2:] + [f]
                        for (ph, a, b) in p:
                            if a == b or a in (n, n + 1) or b in (n, n + 1) or ph not in ND:
                                degen[0] += 1
                                break
                        else:
                            if len(set(fs)) != len(fs) or any(x in base for x in fs):
                                degen[0] += 1
                        if nb_autos(p) != 1:
                            autos_bad[0] += 1
                    else:
                        rord[f] = rord.get(f, 0) + (1 << k)
                    classes.setdefault(f, set()).add(cle(p))
                else:
                    rec(prog + [(phi, w1, w2)], vals + [f])

    rec([], base[:])
    res = {f: [len(classes[f]), rord[f]] for f in classes}
    print(f"n={n} k={k} mode={mode}: fonctions {len(res)}, degeneres {degen[0]}, automorphismes non triviaux {autos_bad[0]}")
    with open(f"brute{'' if BASE == 'B2' else '_ET'}_n{n}_k{k}_{mode}.json", "w") as fh:
        json.dump({str(f): v for f, v in res.items()}, fh)


if __name__ == '__main__':
    main()
