"""Explorateur C - etats de phase et etats stabilisateurs a 3 qubits (T6).

On engendre les etats stabilisateurs a 3 qubits par parcours en largeur du
groupe de Clifford (H, S, CZ) depuis |000>, a phase globale pres, puis pour
chacune des 256 fonctions f : {0,1}^3 -> {0,1} on teste si l'etat de phase
psi_f = sum_x (-1)^f(x) |x> est stabilisateur (rang de stabilisateur 1).
Prediction : chi(psi_f) = 1 si et seulement si deg_F2(f) <= 2.
Lancer : python3 -I s4_stabilisateurs_n3.py
"""
import itertools, cmath

N = 3
D = 2**N
R2 = 2**-0.5

def canon(v):
    for a in v:
        if abs(a) > 1e-9:
            ph = a / abs(a)
            break
    w = [c / ph for c in v]
    return tuple((round(c.real, 6) + 0.0, round(c.imag, 6) + 0.0) for c in w)

def H(v, q):
    w = list(v)
    for x in range(D):
        if not x >> q & 1:
            a, b = v[x], v[x | 1 << q]
            w[x], w[x | 1 << q] = R2 * (a + b), R2 * (a - b)
    return w

def S(v, q):
    return [v[x] * (1j if x >> q & 1 else 1) for x in range(D)]

def CZ(v, p, q):
    return [-v[x] if (x >> p & 1 and x >> q & 1) else v[x] for x in range(D)]

start = [1] + [0] * (D - 1)
seen = {canon(start): start}
frontier = [start]
while frontier:
    nxt = []
    for v in frontier:
        outs = [H(v, q) for q in range(N)] + [S(v, q) for q in range(N)]
        outs += [CZ(v, p, q) for p, q in itertools.combinations(range(N), 2)]
        for w in outs:
            c = canon(w)
            if c not in seen:
                seen[c] = w
                nxt.append(w)
    frontier = nxt
print("nombre d'etats stabilisateurs a 3 qubits :", len(seen))

stab = set(seen.keys())

def anf_degree(t):
    a = t[:]
    for i in range(N):
        for x in range(D):
            if x >> i & 1:
                a[x] ^= a[x ^ (1 << i)]
    return max((bin(x).count('1') for x in range(D) if a[x]), default=0)

agree = 0
counts = {}
for code in range(2**D):
    t = [(code >> x) & 1 for x in range(D)]
    psi = [((-1) ** t[x]) * D**-0.5 for x in range(D)]
    is_stab = canon(psi) in stab
    d = anf_degree(t)
    counts[(d, is_stab)] = counts.get((d, is_stab), 0) + 1
    agree += (is_stab == (d <= 2))
print("(degre F2, stabilisateur?) -> nombre de fonctions :", dict(sorted(counts.items())))
print("prediction chi=1 <=> deg<=2 verifiee pour", agree, "fonctions sur 256")
# rang 2 pour le cas cubique : psi_{x1x2x3} = |+++> - (2/sqrt 8)|111>, deux etats stabilisateurs.
