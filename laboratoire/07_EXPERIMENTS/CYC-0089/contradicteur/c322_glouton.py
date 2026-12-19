"""Contradicteur CYC-0089 : recherche locale gloutonne (meilleur vecteur de F_2^k pour un sommet
viole) d'une representation de rang k pour (3,2,2). Validation : k = 9 doit aboutir
(c <= 9 est connu). Un echec a k = 8 n'est PAS une preuve."""
import itertools, random, sys
r, Q, R = 3, 2, 2
W = list(itertools.product(range(r), repeat=Q))
dist = lambda x, y: sum(a != b for a, b in zip(x, y))
Bp = [(a, d) for a in W for d in W if dist(a, d) >= R]
n = len(Bp)
NN = [[j for j, w in enumerate(Bp) if j != i and dist(u[1], w[0]) >= R] for i, u in enumerate(Bp)]
dep = [[x for x in range(n) if i in NN[x]] + [i] for i in range(n)]   # sommets dont la contrainte voit v_i

def rang2(vecs):
    base = []
    for v in vecs:
        for b in base:
            v = min(v, v ^ b)
        if v: base.append(v)
    return len(base)

def viole(V, i):
    base = [V[j] for j in NN[i]]
    return rang2(base + [V[i]]) == rang2(base)

def run(k, iters, graine):
    rnd = random.Random(graine)
    V = [rnd.randrange(1, 1 << k) for _ in range(n)]
    bad = {i for i in range(n) if viole(V, i)}
    best = len(bad)
    for it in range(iters):
        if not bad: return 0, it
        i = rnd.choice(sorted(bad)) if rnd.random() < 0.8 else rnd.randrange(n)
        cands = rnd.sample(range(1, 1 << k), min(64, (1 << k) - 1))
        meil, mv = None, V[i]
        for c in cands:
            V[i] = c
            sc = sum(viole(V, x) for x in dep[i])
            if meil is None or sc < meil or (sc == meil and rnd.random() < 0.3):
                meil, mv = sc, c
        V[i] = mv
        for x in dep[i]:
            if viole(V, x): bad.add(x)
            else: bad.discard(x)
        best = min(best, len(bad))
    return best, iters

if __name__ == "__main__":
    for k, it, nb in [(9, 4000, 3), (8, 8000, 4)]:
        res = [run(k, it, 7*g + k) for g in range(nb)]
        print(f"F_2, k={k}: (violations restantes, iterations) {res}", flush=True)
