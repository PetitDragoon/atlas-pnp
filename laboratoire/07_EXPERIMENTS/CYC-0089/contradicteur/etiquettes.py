"""Contradicteur CYC-0089 : etiquettes partielles X = K x K (theoremes 16, 17, 19, proposition 18)."""
import itertools, random, math
from fractions import Fraction
from math import comb
from petits_cas import rang_Q, dist

random.seed(89)
def equilibre(K, r):
    Q = len(K[0])
    return all(sum(1 for x in K if x[t] == g) <= Fraction(2*len(K), r) for t in range(Q) for g in range(r))

def Bp(K, R):
    return [(a, d) for a in K for d in K if dist(a, d) >= R]

def acyclique_topo(S, R):
    reste = set(S)
    while reste:
        puits = [u for u in reste if not any(w != u and dist(u[1], w[0]) <= R-1 for w in reste)]
        if not puits: return False
        reste.discard(puits[0])
    return True

def cliques_glouton(S, R):
    reste = list(S); random.shuffle(reste); nb = 0
    while reste:
        cl = [reste.pop()]
        for u in list(reste):
            if all(dist(u[1], w[0]) <= R-1 and dist(w[1], u[0]) <= R-1 for w in cl):
                cl.append(u); reste.remove(u)
        nb += 1
    return nb

out = []
def P(*a):
    print(*a); out.append(" ".join(str(x) for x in a))

# Proposition 18 (iv)
K = [x for x in itertools.product(range(2), repeat=4) if sum(x) == 2]
S = Bp(K, 3)
M = [[(-1 if u != w else 0) for w in S] for u in S]
adm = all(dist(u[1], w[0]) <= 2 for u in S for w in S if u != w)
IM = [[(1 if i == j else 0) - M[i][j] for j in range(len(S))] for i in range(len(S))]
P("18(iv) equilibre (r=4)", equilibre(K, 4), "|X cap B'|", len(S), "clique admissible", adm, "rang", rang_Q(IM), "1/36 <", Fraction(9, 256))
# Proposition 18 (ii), (iii)
for Q in [3, 6]:
    K = [x for x in itertools.product((0, 1), repeat=Q) if sum(x) == Q//3]
    diam = max(dist(a, b) for a in K for b in K)
    P("18(ii) Q", Q, "equilibre r=3", equilibre(K, 3), "diametre", diam, "2Q/3", 2*Q//3)
K = [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]
P("18(iii) equilibre r=4", equilibre(K, 4), "diametre", max(dist(a,b) for a in K for b in K))
# Theoreme 17 : code ternaire, grappes
K = [x for x in itertools.product(range(3), repeat=3) if sum(x) % 3 == 0]
S = Bp(K, 2)
P("17 code ternaire : |K|", len(K), "dist min", min(dist(a,b) for a in K for b in K if a != b), "acyclique mu(a)<mu(d)", acyclique_topo([u for u in S if K.index(u[0]) < K.index(u[1])], 2), "|S|", len(S)//2)
K1 = [x for x in itertools.product((0,1), repeat=5) if sum(x) <= 1]
K = K1 + [tuple(1-v for v in x) for x in K1]
S = Bp(K, 3)
iota = lambda x: 0 if sum(x) <= 1 else 1
Sac = [u for u in S if iota(u[0]) < iota(u[1])]
P("17 grappes [4]^5 R=3 : equilibre", equilibre(K, 4), "|X cap B'|", len(S), "acyclique", acyclique_topo(Sac, 3), len(Sac), "|X|/4", len(K)**2//4)
# Theoreme 16 (iii) : acyclicite de S_phi pour phi_xi sur K aleatoire equilibre (petit)
for essai in range(20):
    r, Q, R = random.choice([(3,4,1),(3,4,2),(4,4,2),(5,3,2),(3,5,3)])
    allw = list(itertools.product(range(r), repeat=Q))
    while True:
        K = random.sample(allw, random.randint(6, 18))
        if equilibre(K, r): break
    xi = [set(g for g in range(r) if random.random() < .5) for _ in range(Q)]
    phi = lambda x: sum(1 for t in range(Q) if x[t] in xi[t])
    Sphi = [(a, d) for a in K for d in K if phi(d) - phi(a) >= R]
    ok = acyclique_topo(Sphi, R) and all(dist(a, d) >= R for a, d in Sphi)
    if not ok: P("CONTRE-EXEMPLE 16(iii)", r, Q, R, K, xi)
P("16(iii) : 20 essais aleatoires sans contre-exemple")
# Theoreme 19 : existence de xi atteignant (1-2/r)|K|^2/(16Q), K equilibres plus ou moins adverses
def compte_xi(K, r, Q, R, essais):
    best = 0
    for _ in range(essais):
        xi = [set(g for g in range(r) if random.random() < .5) for _ in range(Q)]
        ph = [sum(1 for t in range(Q) if x[t] in xi[t]) for x in K]
        ph.sort()
        # nombre de couples (a,d) avec ph(d) - ph(a) >= R
        import bisect
        tot = sum(bisect.bisect_right(ph, v - R) for v in ph)
        best = max(best, tot)
    return best
for (r, Q, taille, mode) in [(3, 100, 300, "aleatoire"), (5, 64, 300, "aleatoire"), (4, 64, 256, "demi-alphabet"), (6, 100, 300, "demi-alphabet"), (4, 64, 128, "deux-mots-repetes")]:
    R = int(0.5 * math.sqrt(Q*(1-2/r)))
    if mode == "aleatoire":
        while True:
            K = list({tuple(random.randrange(r) for _ in range(Q)) for _ in range(taille)})
            if equilibre(K, r): break
    elif mode == "demi-alphabet":
        K = list({tuple(random.choice(range(r//2)) if False else random.randrange(r//2) for _ in range(Q)) for _ in range(taille)})
        # chaque position : lettres 0..r/2-1 ; equilibre si frequences <= 2/r
        if not equilibre(K, r):
            K = [tuple((i + t) % (r//2) for t in range(Q)) for i in range(r//2)]  # repli : cycle
    else:
        # K = mots periodiques : peu de mots distincts, equilibre exact (frequences 1/2 sur 2 lettres, r = 4)
        K = [tuple((t + i) % 2 for t in range(Q)) for i in range(2)]
    eq = equilibre(K, r)
    borne = (1 - 2/r) * len(K)**2 / (16*Q)
    b = compte_xi(K, r, Q, R, 30) if R >= 1 else None
    P("19", mode, "r", r, "Q", Q, "|K|", len(K), "R", R, "equilibre", eq, "meilleur compte xi", b, "borne", round(borne, 3), "OK" if (b is None or b >= borne) else "ECHEC")
with open(__file__.replace(".py", "_sortie.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
