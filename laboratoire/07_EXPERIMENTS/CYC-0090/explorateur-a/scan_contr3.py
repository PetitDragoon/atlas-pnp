"""Toutes les contractions à trois bits de C_2^{(x)3} du motif (1,1,1) :
Psi_s(x, y, z) = sum_{a,b,c} s(a,b,c) w_a(x) w_b(y) w_c(z),
w_0 = C_2(., 0) = (0,1), w_1 = C_2(., 1) = (1,1), s terme à trois bits.
(Le motif (2,1,0) donne C_2 (x) phi, de rang <= 4 ; voir famille_alpha.py.)

Pour chaque classe de s sous le groupe S_3 (permutation des blocs) et la
conjugaison complexe, on calcule le rang exact de Psi_s quand il est <= 4
(écriture exacte trouvée), et on signale les classes où aucune écriture
en 4 termes n'a été trouvée dans le budget : celles-là passent ensuite au
certificat complet de rang4_3bits.py.
"""
import sys
import time
import random
from itertools import permutations
from multiprocessing import Pool
from stab import stabilizer_states, normalize, to_gauss
from certif import Certifier
import rang4_3bits as R4

W = [[(0, 0), (1, 0)], [(1, 0), (1, 0)]]   # W[x][a] = w_a(x)


def psi_of(s_gauss):
    out = []
    for X in range(8):
        x, y, z = X & 1, (X >> 1) & 1, (X >> 2) & 1
        re = im = 0
        for A in range(8):
            a, b, c = A & 1, (A >> 1) & 1, (A >> 2) & 1
            f = W[x][a][0] * W[y][b][0] * W[z][c][0]   # w réels
            sr, si = s_gauss[A]
            re += f * sr
            im += f * si
        out.append((re, im))
    return out


def classes():
    S = stabilizer_states(3)
    perms = []
    for p in permutations(range(3)):
        perms.append([sum(((X >> p[j]) & 1) << j for j in range(3)) for X in range(8)])
    seen = set()
    reps = []
    for s in S:
        if s in seen:
            continue
        orb = set()
        for pm in perms:
            t = normalize([s[pm[X]] for X in range(8)])
            orb.add(t)
            orb.add(normalize([-1 if e < 0 else (-e) & 3 for e in t]))
        seen |= orb
        reps.append((s, len(orb)))
    return reps


def search(args):
    s, budget, seed = args
    psi = psi_of(to_gauss(s))
    cert = Certifier(3)
    if cert.rank_le1(psi):
        return s, 1, None
    ex2 = cert.rank_le2(psi)[1]
    if ex2:
        return s, 2, ex2[0]
    nm, ex = cert.rank_le3(psi, list(range(1080)), max_exact=1)
    if ex:
        return s, 3, ex[0]
    R4._init(psi)
    order = list(range(1080))
    random.Random(seed).shuffle(order)
    t0 = time.time()
    for i1 in order:
        nm, ex = R4.work(i1)
        if ex:
            return s, 4, ex[0]
        if time.time() - t0 > budget:
            break
    return s, None, None


if __name__ == "__main__":
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    reps = classes()
    print(f"{len(reps)} classes de termes s (somme des orbites {sum(o for _, o in reps)})", flush=True)
    t0 = time.time()
    hist = {}
    unknown = []
    with Pool(9) as pool:
        for s, r, w in pool.imap_unordered(search, [(s, budget, j) for j, (s, _) in enumerate(reps)]):
            hist[r] = hist.get(r, 0) + 1
            if r is None:
                unknown.append(s)
                print(f"   s = {s} : aucune écriture en <= 4 termes trouvée dans le budget", flush=True)
    print(f"répartition des rangs (None = non trouvé) : {hist} ; durée {time.time()-t0:.0f} s")
    print("classes à certifier :", unknown)
