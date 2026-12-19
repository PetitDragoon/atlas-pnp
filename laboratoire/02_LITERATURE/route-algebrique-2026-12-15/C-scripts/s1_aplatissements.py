"""Explorateur C - rangs d'aplatissement de tables de verite.

Pour une fonction f sur n bits et une coupe equilibree (A|B) des variables,
M_f^{A|B}[a,b] = f(a,b).  On calcule le rang modulo p = 2^31-1 (minorant du
rang rationnel, puisque la matrice est entiere) et le rang sur F2.
Bibliotheque standard seulement.  Lancer : python3 -I s1_aplatissements.py
"""
import itertools, random, sys

P = 2**31 - 1

def rank_mod(rows, p):
    rows = [r[:] for r in rows]
    rk, ncols = 0, len(rows[0]) if rows else 0
    for c in range(ncols):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] % p:
                piv = i; break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p) if p > 2 else 1
        rows[rk] = [(v * inv) % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                fct = rows[i][c]
                rows[i] = [(a - fct * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]

def make_funcs(n, seed=1):
    k = n // 2
    rnd = random.Random(seed)
    S = [i for i in range(n) if rnd.random() < 0.5]
    table_rand = [rnd.randrange(2) for _ in range(2**n)]
    F = {}
    F['PAR'] = lambda v: sum(v) % 2
    F['IP'] = lambda v: sum(v[i] * v[k + i] for i in range(k)) % 2
    F['DISJ'] = lambda v: int(all(not (v[i] and v[k + i]) for i in range(k)))
    F['EQ'] = lambda v: int(all(v[i] == v[k + i] for i in range(k)))
    F['MAJ'] = lambda v: int(sum(v) > n // 2)
    F['CYC2CNF'] = lambda v: int(all(v[i] or v[(i + 1) % n] for i in range(n)))
    F['AFF'] = lambda v: (1 + sum(v[i] for i in S)) % 2
    F['RAND'] = None
    tables = {}
    for name, fn in F.items():
        if fn is None:
            tables[name] = table_rand
        else:
            tables[name] = [fn(bits(x, n)) for x in range(2**n)]
    return tables

def flat(table, n, A):
    B = [i for i in range(n) if i not in A]
    rows = []
    for a in range(2**len(A)):
        row = []
        for b in range(2**len(B)):
            x = 0
            for j, i in enumerate(A):
                x |= ((a >> j) & 1) << i
            for j, i in enumerate(B):
                x |= ((b >> j) & 1) << i
            row.append(table[x])
        rows.append(row)
    return rows

def report(n, all_cuts):
    tables = make_funcs(n)
    k = n // 2
    natural = list(range(k))
    print(f"n = {n}, coupe naturelle x|y, taille de matrice {2**k}x{2**(n-k)}")
    cuts = None
    if all_cuts:
        cuts = [list(c) for c in itertools.combinations(range(n), k) if 0 in c]
    for name, t in tables.items():
        rq = rank_mod(flat(t, n, natural), P)
        r2 = rank_mod(flat(t, n, natural), 2)
        line = f"  {name:8s} naturelle: rang_p={rq:4d} rang_F2={r2:4d}"
        if cuts:
            rs = [rank_mod(flat(t, n, c), P) for c in cuts]
            line += f" | toutes coupes ({len(cuts)}): min={min(rs)} max={max(rs)}"
        print(line)

if __name__ == '__main__':
    report(10, True)
    report(12, False)
    report(14, False)
