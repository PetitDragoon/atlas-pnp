# CYC-0087, explorateur B : degré minimal d'une fonction Y des états de colonne
# (couleur de z fixée à 0) telle que Y(s) + Y(t) = 1 pour tout couple compatible.
# Y est cherchée comme polynôme multilinéaire en les indicatrices x_{(m,i),a},
# de degré <= d (au plus une variable par sommet). Rationnels exacts.
import sys, itertools
from fractions import Fraction
from etats import analyse

def monomes(r, d):
    out = []
    for j in range(d+1):
        for sommets in itertools.combinations(range(r+1), j):
            for cols in itertools.product(range(3), repeat=j):
                out.append(tuple(zip(sommets, cols)))
    return out

def evalue(mono, s):
    return int(all(s[i] == a for i, a in mono))

def resoudre(lignes, ncol):
    # élimination de Gauss exacte ; lignes = (coeffs dict, second membre)
    piv = {}
    for co, b in lignes:
        co = dict(co); b = Fraction(b)
        for c in sorted(piv, reverse=True):
            pass
        changed = True
        while co:
            c = max(co)
            if c in piv:
                pc, pb = piv[c]; f = co[c]
                for cc, v in pc.items():
                    x = co.get(cc, 0) - f*v
                    if x: co[cc] = x
                    else: co.pop(cc, None)
                b -= f*pb
            else:
                f = Fraction(1, 1)/co[c]
                piv[c] = ({cc: v*f for cc, v in co.items()}, b*f)
                break
        else:
            if b != 0: return None
    return piv

def solution(piv, ncol):
    # solution particulière (variables libres à 0), remontée
    x = [Fraction(0)]*ncol
    for c in sorted(piv):
        pc, pb = piv[c]
        x[c] = pb - sum(v*x[cc] for cc, v in pc.items() if cc != c)
    return x

def principal():
  for r in range(1, int(sys.argv[1])+1):
    S, adj, col, bip, nc = analyse(r)
    for d in range(0, r+2):
        M = monomes(r, d)
        lignes = []
        for s in S:
            for t in adj[s]:
                if s < t:
                    co = {}
                    for j, m in enumerate(M):
                        v = evalue(m, s) + evalue(m, t)
                        if v: co[j] = co.get(j, 0) + v
                    lignes.append((co, 1))
        piv = resoudre(lignes, len(M))
        if piv is None:
            continue
        x = solution(piv, len(M))
        vals = sorted({sum(x[j]*evalue(m, s) for j, m in enumerate(M)) for s in S})
        print(f"r={r} : degré minimal de Y (z fixé) = {d} ; valeurs prises par une solution : {vals}")
        if r <= 3:
            print("   Y =", " + ".join(f"{x[j]}*{m}" for j, m in enumerate(M) if x[j]))
        break

if __name__ == '__main__':
    principal()
