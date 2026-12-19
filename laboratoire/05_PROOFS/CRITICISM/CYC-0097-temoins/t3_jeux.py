"""Parties 3 et 4 : valeurs exactes par le jeu, comparées aux formules du texte."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from semi import *
from jeux import *

def eps_dec(k): return (1 - k) / (2 - k)
def L(N, M, Mp): return Fr(N - M, N + 1) if Mp == M + 1 else Fr(N - M, N)

def semi_points(S, n):
    N = 1 << n; idx = {a: i for i, a in enumerate(indices(n))}
    pts = set(); Ds = set()
    for z in itertools.product(range(S.s), repeat=2 * n):
        D, h, G, u = D_of(S, list(z), n)
        blocks = {}
        for a in D: blocks.setdefault(G[a], []).append(idx[a])
        part = partition_from(N, list(blocks.values()))
        pts.add(frozenset(part)); Ds.add(frozenset(idx[a] for a in D))
    return [sorted(p) for p in pts], [set(d) for d in Ds]

print('== Témoins, Z = S^(2n) : décision et restitution exactes (adaptatif / non adaptatif) ==')
for S in [B(), C3(), Lam(), Bk(2), Pi3(), PZ(3)]:
    for n in (1, 2):
        N = 1 << n
        pts, Ds = semi_points(S, n)
        Cq = lambda q: max(len(frozenset().union(*c)) for k in range(0, q + 1) for c in itertools.combinations_with_replacement(Ds, k)) if Ds else 0
        ligne = []
        for q in (1, 2, 3):
            vd, _ = Jeu(N, pts, q, 'dec').valeur()
            vdn, _ = Jeu(N, pts, q, 'dec', adaptatif=False).valeur()
            vr, _ = Jeu(N, pts, q, 'rest').valeur()
            vrn, _ = Jeu(N, pts, q, 'rest', adaptatif=False).valeur()
            C = min(Cq(q), N)
            M, Mp = MM(N, pts, q)
            fd = Fr(N - C, 2 * N - C)
            ligne.append('q=%d dec=%s (formule %s, non adapt. %s) rest=%s (L_q=%s, non adapt. %s, M=%d M\'=%d)' % (
                q, 1 - vd, fd, 1 - vdn, 1 - vr, L(N, M, Mp), 1 - vrn, M, Mp))
            assert 1 - vd == fd and 1 - vr == L(N, M, Mp)
        print(S.nom, 'n=%d' % n, '#partitions', len(pts)); [print('   ', l) for l in ligne]

print('\n== Exemple 4.7 (Pi3, n = 2) ==')
S = Pi3(); n = 2; N = 4; idx = {a: i for i, a in enumerate(indices(n))}
E, Z0, Z1, Z2 = 0, 1, 2, 3  # indices d'éléments : {} {0} {1} {2}
zpair = [E, Z0, Z0, Z1]
pts = []
def part_of(z):
    D, h, G, u = D_of(S, z, n); blocks = {}
    for a in D: blocks.setdefault(G[a], []).append(idx[a])
    return partition_from(N, list(blocks.values()))
def sigma(z, t):
    return [z[2 * i + (c ^ t[i])] for i in range(n) for c in (0, 1)]
for t in indices(n): pts.append(part_of(sigma(zpair, t)))
for w in indices(n): pts.append(part_of([S.o if w[i] == c else S.z for i in range(n) for c in (0, 1)]))
for q in (1, 2, 3):
    vr = Jeu(N, pts, q, 'rest').valeur()[0]; vrn = Jeu(N, pts, q, 'rest', adaptatif=False).valeur()[0]
    vd = Jeu(N, pts, q, 'dec').valeur()[0]
    print('q=%d restitution adaptative %s, non adaptative %s ; décision %s ; (M,M\')=%s' % (q, 1 - vr, 1 - vrn, 1 - vd, MM(N, pts, q)))
pp = pts[:4]
for q in (1, 2, 3):
    print('  translatés seuls q=%d : restitution %s, décision %s' % (q, 1 - Jeu(N, pp, q, 'rest').valeur()[0], 1 - Jeu(N, pp, q, 'dec').valeur()[0]))

print('\n== Fano contre triples (B^3, n = 3) ==')
fano = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]
assert all(len(a & b) == 1 for a, b in itertools.combinations(fano, 2))
triples = [set(t) for t in itertools.combinations(range(1, 8), 3)]
for nom, fam in (('Fano', fano), ('triples', triples)):
    Ds = fam + [{0}]
    pts = [partition_from(8, [[a] for a in sorted(d)]) for d in Ds]  # dans B^3 les valeurs sont distinctes
    for q in (1, 2):
        k, _ = kappa(8, Ds, q)
        vd = Jeu(8, pts, q, 'dec').valeur()[0]
        print(nom, 'q=%d kappa=%s formule %s jeu exact %s' % (q, k, eps_dec(k), 1 - vd))
# réalisation dans B^3 : D(z) = E pour |E| <= 3
S = Bk(3); ok = True; idx3 = {a: i for i, a in enumerate(indices(3))}; inv = {i: a for a, i in idx3.items()}
for k in range(1, 4):
    for E_ in itertools.combinations(range(8), k):
        z = []
        for i in range(3):
            for c in (0, 1):
                v = 0
                for comp, e in enumerate(E_):
                    if inv[e][i] == c: v |= 1 << comp
                z.append(v)
        D = set(idx3[a] for a in D_of(S, z, 3)[0])
        ok &= D == set(E_)
print('réalisation de toutes les parties de taille <= 3 dans B^3 :', ok)

print('\n== Familles abstraites aléatoires, sans symétrie : décision ==')
rng = random.Random(97)
pire = 0; nb = 0
for trial in range(400):
    N = rng.choice([2, 4, 4, 8]); q = rng.choice([1, 2, 3])
    npts = rng.randint(0, 4)
    pts = []; Ds = []
    for _ in range(npts):
        D = [a for a in range(N) if rng.random() < 0.35]
        rng.shuffle(D)
        blocks = []; 
        for a in D:
            if blocks and rng.random() < 0.4: blocks[rng.randrange(len(blocks))].append(a)
            else: blocks.append([a])
        pts.append(partition_from(N, blocks)); Ds.append(set(D))
    k, _ = kappa(N, Ds, q) if Ds else (Fr(0), None)
    vd = Jeu(N, pts, q, 'dec').valeur()[0] if pts else Fr(1, 2)
    nb += 1
    if 1 - vd != eps_dec(k): pire += 1; print('ÉCART', N, q, Ds, 1 - vd, eps_dec(k))
print('cas', nb, 'écarts à (1-κ)/(2-κ) :', pire)

print('\n== Restitution sans symétrie : valeur exacte contre max(L_q, ε*) ==')
ecarts = []; nb = 0
for trial in range(400):
    N = rng.choice([2, 4, 4]); q = rng.choice([1, 2])
    npts = rng.randint(1, 4)
    pts = []; Ds = []
    for _ in range(npts):
        D = [a for a in range(N) if rng.random() < 0.45]
        blocks = []
        for a in D:
            if blocks and rng.random() < 0.4: blocks[rng.randrange(len(blocks))].append(a)
            else: blocks.append([a])
        pts.append(partition_from(N, blocks)); Ds.append(set(D))
    k, _ = kappa(N, Ds, q)
    vr = Jeu(N, pts, q, 'rest').valeur()[0]
    M, Mp = MM(N, pts, q)
    lb = max(L(N, M, Mp), eps_dec(k)); nb += 1
    assert 1 - vr >= lb
    if 1 - vr != lb: ecarts.append((N, q, [sorted(d) for d in Ds], pts, 1 - vr, L(N, M, Mp), eps_dec(k)))
print('cas', nb, 'où la valeur exacte dépasse max(L_q, ε*) :', len(ecarts))
for e in ecarts[:5]: print('   N=%d q=%d D=%s valeur %s, L_q %s, ε* %s' % (e[0], e[1], e[2], e[4], e[5], e[6]))
# témoin minimal : B, n = 1, Z = {(0,1)}
pts = [partition_from(2, [[1]])]
print('B, n=1, Z={(0,1)}, q=1 : restitution exacte', 1 - Jeu(2, pts, 1, 'rest').valeur()[0], '; L_q', L(2, *MM(2, pts, 1)), '; ε*', eps_dec(kappa(2, [{1}], 1)[0]))

print('\n== Restitution avec symétrie : familles abstraites closes par translation ==')
bad = 0; nb = 0; adapt_gain = 0
for trial in range(300):
    n = rng.choice([1, 2, 2, 3]); N = 1 << n; q = rng.choice([1, 2])
    if N == 8 and q == 2 and rng.random() < 0.5: q = 1
    base = []
    for _ in range(rng.randint(1, 2)):
        D = [a for a in range(N) if rng.random() < 0.4]
        blocks = []
        for a in D:
            if blocks and rng.random() < 0.5: blocks[rng.randrange(len(blocks))].append(a)
            else: blocks.append([a])
        base.append(blocks)
    pts = []
    for blocks in base:
        for t in range(N):
            pts.append(partition_from(N, [[a ^ t for a in b] for b in blocks]))
    vr = Jeu(N, pts, q, 'rest').valeur()[0]
    M, Mp = MM(N, pts, q); nb += 1
    if 1 - vr != L(N, M, Mp): bad += 1; print('ÉCART sym', N, q, base, 1 - vr, L(N, M, Mp))
    if N <= 4:
        vrn = Jeu(N, pts, q, 'rest', adaptatif=False).valeur()[0]
        if vrn != vr: adapt_gain += 1
print('cas', nb, 'écarts à L_q sous symétrie :', bad, '; cas (N<=4) où l adaptativité aide la restitution :', adapt_gain)
