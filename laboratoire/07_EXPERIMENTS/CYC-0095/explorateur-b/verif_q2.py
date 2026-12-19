"""Question 2 : contrôles exacts (explorateur B, CYC-0095).

(a) Formules de la famille F(λ0) : K4 à 4 clauses, plan de Fano (Heawood), voisinages de Petersen.
(b) Coupe à groupes de taille <= s : non-étrangères <= 3s + σ2 n, exhaustif sur toutes les partitions.
(c) Largeur d'arbre exacte du graphe primal et minorant tw + 1 >= γ0 n / (12 + γ0).
(d) Inégalité de l'écart moyen : E|W| >= σ²/sqrt(1 + 3σ²), et E Z_+ >= EZ/2 + E|Z - EZ|/4, exactes.
(e) Chute moyenne d'une famille aléatoire, calcul exact sur de petites conceptions, contre le minorant
    D_t >= (1/4) Σ_h MAD_h - ρ_t / 2.
(f) Valeurs numériques des planchers (flottant, marqué comme tel).
Sortie : sortie_verif_q2.txt
"""
import random
import math
from fractions import Fraction as Fr
from itertools import product, combinations
from algebre import rank

random.seed(9502)
out = []


def log(s):
    print(s)
    out.append(s)


K4 = [[0, 1, 2], [1, 2, 3], [0, 2, 3], [0, 1, 3]]
FANO = [[0, 1, 3], [1, 2, 4], [2, 3, 5], [3, 4, 6], [4, 5, 0], [5, 6, 1], [6, 0, 2]]
PET_ADJ = {0: [1, 4, 5], 1: [0, 2, 6], 2: [1, 3, 7], 3: [2, 4, 8], 4: [3, 0, 9],
           5: [0, 7, 8], 6: [1, 8, 9], 7: [2, 9, 5], 8: [3, 5, 6], 9: [4, 6, 7]}
PETERSEN = [sorted(PET_ADJ[x]) for x in range(10)]
FORMULES = {'K4 (n=4)': (K4, 4), 'Fano (n=7)': (FANO, 7), 'Petersen (n=10)': (PETERSEN, 10)}


def gram(clauses, n):
    G = [[0] * n for _ in range(n)]
    for c in clauses:
        for u in c:
            for v in c:
                G[u][v] += 1
    return G


# (a) spectre : on vérifie BᵀB = a I + b J (+ c A) et on lit σ2² exactement
SIG2SQ = {}
for nom, (cl, n) in FORMULES.items():
    G = gram(cl, n)
    assert all(sum(G[i]) == 9 for i in range(n)), nom
    assert all(len(c) == 3 for c in cl) and len(cl) == n
    if nom.startswith('K4'):
        # BᵀB = 3I + 2(J - I) = I + 2J : valeurs propres 9 et 1
        assert all(G[i][j] == (3 if i == j else 2) for i in range(n) for j in range(n))
        SIG2SQ[nom] = 1
    elif nom.startswith('Fano'):
        assert all(G[i][j] == (3 if i == j else 1) for i in range(n) for j in range(n))
        SIG2SQ[nom] = 2  # 2I + J
    else:
        # J - A + 2I, A Petersen : valeurs propres de A : 3, 1, -2 ; donc 9, 1, 4
        for i in range(n):
            for j in range(n):
                attendu = 3 if i == j else (0 if j in PET_ADJ[i] else 1)
                assert G[i][j] == attendu
        SIG2SQ[nom] = 4
log("(a) spectres exacts : σ2² = " + ", ".join(f"{k} : {v}" for k, v in SIG2SQ.items()))


# (b) coupe généralisée
def partitions(elems):
    if not elems:
        yield []
        return
    first = elems[0]
    for p in partitions(elems[1:]):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def test_coupe(cl, n, s2sq):
    pires = 0
    nb = 0
    for P in partitions(list(range(n))):
        nb += 1
        s = max(len(g) for g in P)
        g = {}
        for h, S in enumerate(P):
            for v in S:
                g[v] = h
        nf = 0
        for c in cl:
            cnt = {}
            for v in c:
                cnt[g[v]] = cnt.get(g[v], 0) + 1
            nf += max(cnt.values())
        # nf <= 3s + σ2 n  <=>  (nf - 3s) <= 0 ou (nf - 3s)² <= σ2² n²
        x = nf - 3 * s
        if x > 0 and x * x > s2sq * n * n:
            pires += 1
    return nb, pires


for nom, (cl, n) in FORMULES.items():
    nb, viol = test_coupe(cl, n, SIG2SQ[nom])
    log(f"(b) coupe à groupes de taille ≤ s, {nom} : {nb} partitions, clause affectée à son meilleur groupe, violations de nf ≤ 3s + σ2·n : {viol}")


# (c) largeur d'arbre exacte (programmation dynamique sur les ordres d'élimination)
def treewidth(adj, n):
    from functools import lru_cache
    full = (1 << n) - 1

    def Q(S, v):
        # nombre de sommets hors S ∪ {v} atteignables depuis v par un chemin dont les sommets internes sont dans S
        seen = 1 << v
        stack = [v]
        res = 0
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if not (seen >> y) & 1:
                    seen |= 1 << y
                    if (S >> y) & 1:
                        stack.append(y)
                    else:
                        res += 1
        return res

    TW = {0: -1}
    for size in range(1, n + 1):
        for S in combinations(range(n), size):
            m = 0
            for v in S:
                m |= 1 << v
            best = None
            for v in S:
                Sm = m & ~(1 << v)
                val = max(TW[Sm], Q(Sm, v))
                if best is None or val < best:
                    best = val
            TW[m] = best
    return TW[full]


for nom, (cl, n) in FORMULES.items():
    adj = {v: set() for v in range(n)}
    for c in cl:
        for u in c:
            for v in c:
                if u != v:
                    adj[u].add(v)
    tw = treewidth(adj, n)
    g0 = 9 - SIG2SQ[nom]
    borne = Fr(g0 * n, 12 + g0)
    log(f"(c) {nom} : largeur d'arbre exacte du graphe primal tw = {tw} ; tw + 1 = {tw + 1} ≥ γ0·n/(12 + γ0) = {borne} ({float(borne):.3f}) : {tw + 1 >= borne}")


# (d) écart moyen pour des sommes de Bernoulli indépendantes centrées (signes ±)
def loi_somme(ps_signes):
    dist = {Fr(0): Fr(1)}
    for p, sg in ps_signes:
        nd = {}
        for x, w in dist.items():
            for val, pr in ((sg * (1 - p), p), (sg * (-p), 1 - p)):
                nd[x + val] = nd.get(x + val, Fr(0)) + w * pr
        dist = nd
    return dist


ech = 0
ech2 = 0
for it in range(400):
    k = random.randint(1, 9)
    ps = [(Fr(random.randint(1, 9), 10), random.choice([1, -1])) for _ in range(k)]
    dist = loi_somme(ps)
    mad = sum(abs(x) * w for x, w in dist.items())
    var = sum(x * x * w for x, w in dist.items())
    # E|W| >= var / sqrt(1 + 3 var)  <=>  mad² (1 + 3 var) >= var²
    if mad * mad * (1 + 3 * var) < var * var:
        ech += 1
    # E Z_+ >= EZ/2 + MAD/4 pour Z = W + c, c décalage entier ou rationnel
    c = Fr(random.randint(-6, 6), random.randint(1, 3))
    EZp = sum(max(x + c, 0) * w for x, w in dist.items())
    if EZp < c / 2 + mad / 4:
        ech2 += 1
log(f"(d) 400 sommes exactes de Bernoulli centrées signées : échecs de E|W|² (1 + 3σ²) ≥ σ⁴ : {ech} ; échecs de E Z_+ ≥ EZ/2 + E|Z − EZ|/4 : {ech2}")


# (e) chute moyenne exacte d'une famille aléatoire sur de petites conceptions
def chute_moyenne(cl, n, groupes, alpha, d, pi):
    """Espérance exacte de ch_F(t) = Σ_h (m_h - d_h - b_h)_+ pour F aléatoire :
    chaque variable avec probabilité pi, une occurrence uniforme parmi les siennes."""
    occ_de = {v: [] for v in range(n)}
    for e, c in enumerate(cl):
        for v in c:
            occ_de[v].append(e)
    g = {}
    for h, S in enumerate(groupes):
        for v in S:
            g[v] = h
    E = Fr(0)
    choix = [[None] + occ_de[v] for v in range(n)]
    for sel in product(*choix):
        pr = Fr(1)
        m = {}
        b = {}
        for v, e in enumerate(sel):
            if e is None:
                pr *= (1 - pi)
            else:
                pr *= pi / len(occ_de[v])
                m[g[v]] = m.get(g[v], 0) + 1
                b[alpha[e]] = b.get(alpha[e], 0) + 1
        E += pr * sum(max(0, m[h] - d[h] - b.get(h, 0)) for h in m)
    # minorant analytique intermédiaire
    mad_sum = Fr(0)
    for h, S in enumerate(groupes):
        ps = []
        for v in S:
            f = Fr(sum(1 for e in occ_de[v] if alpha[e] != h), len(occ_de[v]))
            if f:
                ps.append((pi * f, 1))
        for v in range(n):
            if g[v] != h:
                c = Fr(sum(1 for e in occ_de[v] if alpha[e] == h), len(occ_de[v]))
                if c:
                    ps.append((pi * c, -1))
        dist = loi_somme(ps)
        mad_sum += sum(abs(x) * w for x, w in dist.items())
    return E, mad_sum / 4 - Fr(sum(d), 2)


ech = 0
tests = 0
for nom, (cl, n) in list(FORMULES.items())[:2]:
    for it in range(12):
        k = random.randint(2, 3)
        lab = [random.randrange(k) for _ in range(n)]
        groupes = [[v for v in range(n) if lab[v] == h] for h in range(k)]
        groupes = [S for S in groupes if S]
        alpha = [random.randrange(len(groupes)) for _ in cl]
        d = [random.randint(0, min(2, len(S))) for S in groupes]
        pi = Fr(random.choice([1, 2, 3]), 4)
        E, borne = chute_moyenne(cl, n, groupes, alpha, d, pi)
        tests += 1
        if E < borne:
            ech += 1
log(f"(e) chute moyenne exacte d'une famille aléatoire contre ¼ Σ_h MAD_h − ρ_t/2 : {tests} conceptions (K4, Fano), échecs = {ech}")


# (f) planchers numériques [flottant]
log("(f) planchers (flottant) : θ = 1 − λ0/3 ; L9 : √(γ0 n /(2(12+γ0))) − 1 ; L10 simple : √(2θn/3) − 1 ; T10 : θ n^{2/3}/29.1 − 1")
for lam0, nomlam in ((2 * math.sqrt(2) + 0.01, '2√2+0,01'), (math.sqrt(2), '√2 (Fano)')):
    th = 1 - lam0 / 3
    g0 = 9 - lam0 ** 2
    for n in (10 ** 3, 10 ** 6, 10 ** 9, 10 ** 12, 10 ** 18):
        l9 = math.sqrt(g0 * n / (2 * (12 + g0))) - 1
        l10 = math.sqrt(2 * th * n / 3) - 1
        t10 = th * n ** (2 / 3) / 29.1 - 1
        lin = 3 * th * n / 128 - 1
        log(f"   λ0 = {nomlam}, n = 10^{round(math.log10(n))} : L9 ≈ {l9:.4g}, L10 ≈ {l10:.4g}, T10 ≈ {min(t10, lin, n // 2):.4g}")

open('sortie_verif_q2.txt', 'w').write('\n'.join(out) + '\n')
