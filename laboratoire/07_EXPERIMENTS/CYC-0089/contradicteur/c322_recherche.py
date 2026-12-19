"""Contradicteur CYC-0089 : recherche d'une matrice de rang 8 pour (r,Q,R) = (3,2,2).
minrk_F(G) <= k  ssi  il existe des vecteurs v_u de F^k (u dans B') tels que
v_u n'est pas dans le span des v_w, w non-voisin de u (w != u).
Recherche locale (recuit) sur F_p, p in {2,3,5,7}. Un succes donnerait c_F(3,2,2) <= 8 sur F_p
(pas sur Q sans relevement) ; un echec n'est PAS une preuve de c = 9."""
import itertools, random, sys, math

r, Q, R = 3, 2, 2
W = list(itertools.product(range(r), repeat=Q))
dist = lambda x, y: sum(a != b for a, b in zip(x, y))
Bp = [(a, d) for a in W for d in W if dist(a, d) >= R]
n = len(Bp)
NN = [[j for j, w in enumerate(Bp) if j != i and dist(u[1], w[0]) >= R] for i, u in enumerate(Bp)]

def rang(vecs, p, k):
    rows = [list(v) for v in vecs]
    rg = 0
    for c in range(k):
        piv = next((i for i in range(rg, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rg], rows[piv] = rows[piv], rows[rg]
        inv = pow(rows[rg][c], p - 2, p)
        rows[rg] = [x * inv % p for x in rows[rg]]
        for i in range(len(rows)):
            if i != rg and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rg])]
        rg += 1
    return rg

def viole(V, i, p, k):
    base = [V[j] for j in NN[i]]
    return rang(base + [V[i]], p, k) == rang(base, p, k)

def cout(V, p, k):
    return sum(viole(V, i, p, k) for i in range(n))

def recherche(p, k, iters, graine):
    rnd = random.Random(graine)
    V = [tuple(rnd.randrange(p) for _ in range(k)) for _ in range(n)]
    c = cout(V, p, k); best = c; T = 1.0
    for it in range(iters):
        i = rnd.randrange(n)
        old = V[i]
        V[i] = tuple(rnd.randrange(p) for _ in range(k))
        c2 = cout(V, p, k)
        if c2 <= c or rnd.random() < math.exp((c - c2) / T):
            c = c2
        else:
            V[i] = old
        best = min(best, c)
        T = max(0.05, T * 0.999)
        if c == 0: return 0, it
    return best, iters

if __name__ == "__main__":
    print("|B'| =", n, "; non-voisins par sommet :", sorted(set(len(x) for x in NN)))
    for p, k, it, nb in [(2, 9, 3000, 3), (3, 9, 3000, 3), (2, 8, 6000, 4), (3, 8, 6000, 4), (5, 8, 4000, 3), (7, 8, 3000, 2)]:
        res = [recherche(p, k, it, 1000 * g + p) for g in range(nb)]
        print(f"F_{p}, k={k} : meilleurs nombres de violations {[b for b, _ in res]} (iterations {[i for _, i in res]})")
