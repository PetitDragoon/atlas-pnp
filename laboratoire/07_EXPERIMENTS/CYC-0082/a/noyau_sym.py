"""Noyau insatisfaisable minimal (par suppression gloutonne) des contraintes sur les profils
symétriques : quelles compositions suffisent à exclure toute symétrie symétrique à l'arité n ?

    python3 -B noyau_sym.py 9 11 13 15
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from symetriques import compositions, var_profil


def clauses_avec_origine(n):
    d = {}
    for s in compositions(n, 6):
        w = tuple(sum(s[a] for a in range(6) if K.LETTRE[a][j]) for j in range(5))
        lits = set(); vraie = False
        for k in w:
            l = var_profil(k, n)
            if l is True: vraie = True; break
            if l is not False: lits.add(l)
        if vraie or any(-l in lits for l in lits): continue
        c = frozenset(lits)
        if c not in d or sum(s) < sum(d[c][0]): d[c] = (s, w)
    return d


def satisfiable(cls, m):
    for masque in range(1 << m):
        if all(any((l > 0) == bool(masque >> (abs(l) - 1) & 1) for l in c) for c in cls):
            return True
    return False


for n in map(int, sys.argv[1:]):
    m = (n - 1) // 2
    d = clauses_avec_origine(n)
    cls = sorted(d, key=lambda c: (len(c), sorted(c)))
    assert not satisfiable(cls, m)
    noyau = list(cls)
    for c in list(cls):
        essai = [x for x in noyau if x != c]
        if not satisfiable(essai, m):
            noyau = essai
    print(f"arité {n} : {len(d)} clauses, noyau de {len(noyau)} :")
    for c in noyau:
        s, w = d[c]
        lis = " ∨ ".join((f"g({abs(l)})" if l > 0 else f"¬g({abs(l)})") for l in sorted(c, key=abs))
        print(f"    tailles {s} -> poids de lignes {w} : {lis}")
