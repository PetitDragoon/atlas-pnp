"""Question 4 (facultative) : r termes. Le degré 2d suffit-il sur F_p ?
Par la graduation (multidegré par étiquette modulo la diagonale), un certificat de degré <= 2d peut être pris
à multiplicateurs équilibrés : pour le degré k*d, g_J combinaison des produits d'au plus k-1 monômes Q_{r,K}. On teste donc exactement, sur F_p, si 1 est
dans l'espace engendré par les m*f_J, m produit d'au plus k-1 monômes Q_{r,K} (élimination creuse modulo p, sans autre réduction).
Usage : python3 -B q4_degre_2d.py [k ...]   (teste le degré k*d, défaut k = 2 ; k > 2 seulement pour d = 2)
"""
import sys, time
from itertools import product

def teste(T, dims, Rr, p, k=2):
    d = len(dims)
    Js = list(product(*[range(n) for n in dims]))
    def Qm(r, J): return tuple(sorted((t, a, r) for t, a in enumerate(J)))
    def fpoly(J):
        P = {Qm(r, J): 1 for r in range(Rr)}
        if T.get(J, 0) % p: P[()] = (-T[J]) % p
        return P
    mons = {(): 0}
    def num(m):
        if m not in mons: mons[m] = len(mons)
        return mons[m]
    piv = {}
    def reduit(v):
        v = dict(v)
        while v:
            k = max(v)
            if k not in piv: return v
            pv = piv[k]; c = v[k]
            for i, x in pv.items():
                y = (v.get(i, 0) - c * x) % p
                if y: v[i] = y
                else: v.pop(i, None)
        return v
    def ajoute(P):
        v = {}
        for m, c in P.items():
            i = num(m); v[i] = (v.get(i, 0) + c) % p
        v = reduit({i: c for i, c in v.items() if c})
        if v:
            k = max(v); inv = pow(v[k], p - 2, p)
            piv[k] = {i: c * inv % p for i, c in v.items()}
    from itertools import combinations_with_replacement
    Qs = [Qm(r, K) for r in range(Rr) for K in Js]
    mults = set()
    for e in range(k):
        for c in combinations_with_replacement(Qs, e):
            mults.add(tuple(sorted(sum(c, ()))))
    for m in mults:
        for J in Js:
            ajoute({tuple(sorted(m + mm)): c for mm, c in fpoly(J).items()})
    return not reduit({0: 1})

def main():
    cas = [("I3, r=2", {(a, a): 1 for a in range(3)}, (3, 3), 2),
           ("I4, r=3", {(a, a): 1 for a in range(4)}, (4, 4), 3),
           ("I5, r=4", {(a, a): 1 for a in range(5)}, (5, 5), 4),
           ("<4> 4x4x4, r=3", {(a, a, a): 1 for a in range(4)}, (4, 4, 4), 3)]
    ks = [int(x) for x in sys.argv[1:]] or [2]
    for nom, T, dims, Rr in cas:
        for k in ks:
            if k > Rr or (k > 2 and len(dims) > 2): continue
            res = []
            for p in [2, 3, 5, 7]:
                t0 = time.time()
                ok = teste(T, dims, Rr, p, k)
                res.append(f"p={p}: {'oui' if ok else 'non'} ({time.time()-t0:.1f}s)")
            print(f"{nom:16s} d={len(dims)} degré {k}d suffit-il ? " + " ; ".join(res), flush=True)

if __name__ == "__main__":
    main()
