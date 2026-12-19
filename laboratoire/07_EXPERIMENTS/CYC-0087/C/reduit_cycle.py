"""Degre NS du systeme reduit  P(C_n) U { Q },  Q = 2*T(C_0) - n,  sur F_p (p = 0 : Q exact).

T(C_0) = sum_j t(v_j -> v_{j+1}), t(u->v) = sum_a x_{u,a} x_{v,a-1}.
Si ce systeme se refute au degre d', alors d_NS(G_{k,r}) <= d' + 1 pour TOUT r (car Q a un
certificat de degre 3 dans P(G_{k,r}), cf. certificat_cocycle.py), en caracteristique != 2.
Symetrie : rotations du cycle x decalages cycliques des couleurs (ordre 3n), qui fixent Q.
Usage : python3 reduit_cycle.py n p dmax
"""
import sys
from fractions import Fraction


def degre(n, p, dmax):
    H = [(s, c) for s in range(n) for c in range(3)]
    if p:
        assert (3 * n) % p != 0, 'ordre du groupe non inversible'

    def canon(alpha):
        return min(tuple(sorted(((v + s) % n, (a + c) % 3) for v, a in alpha)) for s, c in H)

    def propre(alpha):
        col = {}
        for v, a in alpha:
            if v in col and col[v] != a:
                return None
            col[v] = a
        for v, a in col.items():
            if col.get((v + 1) % n) == a:
                return None
        return tuple(sorted(col.items()))

    for d in range(1, dmax + 1):
        niveaux = [{(): None}]
        for t in range(1, d + 1):
            nouv = {}
            for alpha in niveaux[-1]:
                dom = {v for v, _ in alpha}
                for v in range(n):
                    if v in dom:
                        continue
                    for a in range(3):
                        b = propre(alpha + ((v, a),))
                        if b is not None:
                            nouv[canon(b)] = None
            niveaux.append(nouv)
        idx = {}
        for t in range(d, -1, -1):
            for alpha in niveaux[t]:
                idx[alpha] = len(idx)
        base = {}

        def norm(x):
            return x % p if p else x

        def inserer(row):
            row = {c: norm(v) for c, v in row.items() if norm(v)}
            while row:
                piv = min(row)
                if piv in base:
                    c = row[piv]
                    for col, v in base[piv].items():
                        nv = norm(row.get(col, 0) - c * v)
                        if nv:
                            row[col] = nv
                        else:
                            row.pop(col, None)
                else:
                    inv = pow(row[piv], p - 2, p) if p else Fraction(1) / row[piv]
                    base[piv] = {col: norm(v * inv) for col, v in row.items()}
                    return True
            return False

        for t in range(0, d):
            for alpha in niveaux[t]:
                dom = {v for v, _ in alpha}
                for v in range(n):
                    if v in dom:
                        continue
                    row = {}
                    for a in range(3):
                        b = propre(alpha + ((v, a),))
                        if b is not None:
                            c = idx[canon(b)]
                            row[c] = row.get(c, 0) + 1
                    c = idx[alpha]
                    row[c] = row.get(c, 0) - 1
                    inserer(row)
                if t <= d - 2:
                    row = {}
                    for j in range(n):
                        for a in range(3):
                            b = propre(alpha + ((j, a), ((j + 1) % n, (a - 1) % 3)))
                            if b is not None:
                                c = idx[canon(b)]
                                row[c] = row.get(c, 0) + 2
                    c = idx[alpha]
                    row[c] = row.get(c, 0) - n
                    inserer(row)
        refute = not inserer({idx[()]: 1})
        print(f'  n={n} d={d}: colonnes={len(idx)} -> refutation : {"OUI" if refute else "non"}', flush=True)
        if refute:
            return d
    return None


if __name__ == '__main__':
    n, p, dmax = map(int, sys.argv[1:4])
    d = degre(n, p, dmax)
    print(f'RESULTAT systeme reduit C_{n} F_{p}: d\' = {d if d else "> " + str(dmax)}')
