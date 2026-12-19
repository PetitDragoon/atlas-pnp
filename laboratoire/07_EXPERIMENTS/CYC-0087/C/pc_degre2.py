"""Le calcul polynomial refute-t-il P(G_{k,r}) au degre 2 sur F_p ?

Au degre 2, les lignes derivables (modulo les axiomes booleens, derivables au meme degre) forment
le plus petit sous-espace V des polynomes multilineaires de degre <= 2 qui contient les axiomes
(S), (U), (A) et qui est stable par l : -> ML(x * l) pour l dans V de degre <= 1.
On calcule V par point fixe et on teste si 1 est dans V.
Usage : python3 pc_degre2.py k r p
"""
import sys
from commun import graphe


def pc2(k, r, p):
    n, N, z, s, E = graphe(k, r)
    nv = 3 * N
    # colonnes : monomes de degre 2 d'abord (indices petits), puis degre 1, puis 1
    cols = {}
    for i in range(nv):
        for j in range(i + 1, nv):
            cols[(i, j)] = len(cols)
    for i in range(nv):
        cols[(i,)] = len(cols)
    cols[()] = len(cols)
    base = {}

    def reduire(row):
        row = dict(row)
        while row:
            piv = min(row)
            if piv in base:
                c = row[piv]
                for col, v in base[piv].items():
                    nvv = (row.get(col, 0) - c * v) % p
                    if nvv:
                        row[col] = nvv
                    else:
                        row.pop(col, None)
            else:
                return row
        return row

    def inserer(row):
        row = reduire(row)
        if not row:
            return False
        piv = min(row)
        inv = pow(row[piv], p - 2, p)
        base[piv] = {c: (v * inv) % p for c, v in row.items()}
        return True

    X = lambda v, a: 3 * v + a
    for v in range(N):
        inserer({cols[(X(v, a),)]: 1 for a in range(3)} | {cols[()]: p - 1})
        for a in range(3):
            for b in range(a + 1, 3):
                inserer({cols[(X(v, a), X(v, b))]: 1})
    for u, v in E:
        for a in range(3):
            i, j = sorted((X(u, a), X(v, a)))
            inserer({cols[(i, j)]: 1})
    inv_cols = {c: m for m, c in cols.items()}
    seuil = cols[(0,)]  # indices >= seuil : degre <= 1
    deja = set()
    tour = 0
    while True:
        tour += 1
        bas = [row for piv, row in base.items() if piv >= seuil]
        ajout = 0
        for row in bas:
            key = tuple(sorted(row.items()))
            if key in deja:
                continue
            deja.add(key)
            for x in range(nv):
                new = {}
                for c, v in row.items():
                    m = inv_cols[c]
                    mm = tuple(sorted(set(m + (x,))))
                    cc = cols[mm]
                    new[cc] = (new.get(cc, 0) + v) % p
                new = {c: v for c, v in new.items() if v}
                if inserer(new):
                    ajout += 1
        if ajout == 0:
            break
    un = not reduire({cols[()]: 1})
    return un, len(base), tour


if __name__ == '__main__':
    k, r, p = map(int, sys.argv[1:4])
    un, rg, tours = pc2(k, r, p)
    print(f'G_{{{k},{r}}} F_{p}: dim V = {rg}, tours = {tours}, refutation PC de degre 2 : {"OUI" if un else "non"}')
