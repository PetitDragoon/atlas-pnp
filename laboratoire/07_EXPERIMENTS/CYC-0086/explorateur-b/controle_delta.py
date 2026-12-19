"""CYC-0086, explorateur B : contrôle indépendant des statistiques de recâblage.

Énumère directement, pour chaque F de complexité k, toutes les classes de
circuits minimaux (programmes élagués comme brute.py, forme canonique), sans
orbites ni translations ; recâble chaque porte « ET » par
phi'(y, z) = phi(y + alpha, z + beta') + gamma, réévalue tout le circuit et
calcule le profil par la définition a_S = xor_{T sub S} F(1_T).
Imprime P(delta != 0) au tirage de référence et la loi de dim D(Gamma).
Usage : python3 -B controle_delta.py n k
"""
import itertools
import sys
from brute import ND, transp, appliquer
from moteur import Moteur, bfs_etats


def main():
    n, k = int(sys.argv[1]), int(sys.argv[2])
    M = Moteur(n)
    FULL = M.FULL
    N = 1 << n
    _, cout = bfs_etats(M, max(k - 1, 1), journal=lambda *a: None)
    mons = [S for S in range(N) if bin(S).count('1') in (2, 3)]

    def pi(f):
        r = 0
        for i, S in enumerate(mons):
            s = 0
            T = S
            while True:
                s ^= (f >> T) & 1
                if T == 0:
                    break
                T = (T - 1) & S
            r |= s << i
        return r

    def C(f):
        g = f ^ FULL if f & 1 else f
        return cout.get(g, 99)

    base = list(M.X) + [0, FULL]
    progs = {}

    def cle(prog):
        best = None
        for perm in itertools.permutations(range(k - 1)):
            pos = list(perm) + [k - 1]
            if any(w >= n + 2 and pos[w - n - 2] >= pos[i] for i, (_, w1, w2) in enumerate(prog) for w in (w1, w2)):
                continue
            nouv = [None] * k
            for i, (phi, w1, w2) in enumerate(prog):
                r1 = w1 if w1 < n + 2 else n + 2 + pos[w1 - n - 2]
                r2 = w2 if w2 < n + 2 else n + 2 + pos[w2 - n - 2]
                nouv[pos[i]] = min((phi, r1, r2), (transp(phi), r2, r1), key=lambda t: (t[1], t[2], t[0]))
            t = tuple(nouv)
            if best is None or t < best:
                best = t
        return best

    def rec(prog, vals):
        i = len(prog)
        cand = [w for w in range(n + 2 + i) if w < n or w >= n + 2]
        for a in range(len(cand)):
            for b in range(a + 1, len(cand)):
                w1, w2 = cand[a], cand[b]
                for phi in ND:
                    f = appliquer(phi, vals[w1], vals[w2], FULL)
                    if f in vals:
                        continue
                    if i == k - 1:
                        if C(f) == k:
                            p = prog + [(phi, w1, w2)]
                            progs.setdefault(f, {}).setdefault(cle(p), p)
                    else:
                        rec(prog + [(phi, w1, w2)], vals + [f])

    rec([], base[:])

    def evaluer(prog):
        vals = base[:]
        for (phi, w1, w2) in prog:
            vals.append(appliquer(phi, vals[w1], vals[w2], FULL))
        return vals[-1]

    def tourner(phi, al, be, ga):
        r = 0
        for y in (0, 1):
            for z in (0, 1):
                if (phi >> (2 * (y ^ al) + (z ^ be))) & 1:
                    r |= 1 << (2 * y + z)
        return r ^ (15 if ga else 0)

    tot = 0.0
    tot_et = 0.0
    H = {}
    for F, cl in progs.items():
        r = len(cl)
        for p in cl.values():
            assert evaluer(p) == F
            ets = [i for i, (phi, _, _) in enumerate(p) if bin(phi).count('1') in (1, 3)]
            vecs = []
            q = 0
            for i in ets:
                cn = 0
                for th in range(1, 8):
                    al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
                    p2 = list(p)
                    phi, w1, w2 = p[i]
                    p2[i] = (tourner(phi, al, be, ga), w1, w2)
                    dl = pi(F ^ evaluer(p2))
                    vecs.append(dl)
                    cn += dl != 0
                q += cn / 7
            if ets:
                tot += q / len(ets) / r
                tot_et += 1 / r
            base_ = []
            for v in vecs:
                for b_ in base_:
                    v = min(v, v ^ b_)
                if v:
                    base_.append(v)
            H[len(base_)] = H.get(len(base_), 0) + 1 / r
    nF = len(progs)
    print(f"n={n} k={k} : {nF} fonctions normales et non normales ; P(delta != 0 | ref) = {tot/tot_et:.4f} ; "
          "dim D : " + ", ".join(f"{d}: {H[d]/nF:.4f}" for d in sorted(H)))


if __name__ == '__main__':
    main()
