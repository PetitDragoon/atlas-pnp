# Relance : python3 -I -B e10_semianneaux.py > sortie_e10.txt
# E10 : énumération de tous les semi-anneaux commutatifs idempotents (0 != 1, 0 absorbant)
# à k = 2..5 éléments, à isomorphisme près ; sur chacun : |D(z)| <= nu <= beta <= floor(log2 k)
# (n = 1, 2, tous les points) ; erreur de décision exacte (arbres adaptatifs, Z = S^{2n}) contre
# (N - C_q)/(2N - C_q), q = 1, 2 ; restitution exacte contre la formule en (M_q, M'_q).
import os, sys, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, permutations
from fractions import Fraction
from commun import SA, plus_grandes_familles, condition_nu, irredondante, u_vals, H_def, D_of
import jeux


def tables_add(k):
    paires = [(x, y) for x in range(1, k) for y in range(x + 1, k)]
    for vals in product(range(k), repeat=len(paires)):
        A = [[0] * k for _ in range(k)]
        for x in range(k):
            A[x][x] = x; A[0][x] = x; A[x][0] = x
        for (x, y), v in zip(paires, vals):
            A[x][y] = A[y][x] = v
        if all(A[A[x][y]][w] == A[x][A[y][w]] for x in range(k) for y in range(k) for w in range(k)):
            yield A


def canon(k, A, M):
    best = None
    for p in permutations(range(1, k)):
        s = (0,) + p
        inv = [0] * k
        for i, v in enumerate(s):
            inv[v] = i
        # relabel: new element i corresponds to old s[i]
        t = tuple(inv[A[s[i]][s[j]]] for i in range(k) for j in range(k)) + \
            tuple(inv[M[s[i]][s[j]]] for i in range(k) for j in range(k))
        if best is None or t < best:
            best = t
    return best


def semianneaux(k):
    # classes d'isomorphisme des tables d'addition
    adds = {}
    for A in tables_add(k):
        adds.setdefault(canon(k, A, [[0] * k for _ in range(k)])[:k * k], A)
    trouves = {}
    for A in adds.values():
        R = range(k)
        for one in range(1, k):
            autres = [x for x in range(1, k) if x != one]
            paires = [(x, y) for i, x in enumerate(autres) for y in autres[i:]]
            for vals in product(range(k), repeat=len(paires)):
                M = [[0] * k for _ in range(k)]
                for x in R:
                    M[one][x] = M[x][one] = x
                M[0] = [0] * k
                for x in R:
                    M[x][0] = 0
                for (x, y), v in zip(paires, vals):
                    M[x][y] = M[y][x] = v
                ok = True
                for x in R:
                    for y in R:
                        Mxy = M[x][y]
                        for w in R:
                            if M[x][A[y][w]] != A[Mxy][M[x][w]] or M[Mxy][w] != M[x][M[y][w]]:
                                ok = False; break
                        if not ok: break
                    if not ok: break
                if ok:
                    c = canon(k, A, M)
                    if c not in trouves:
                        trouves[c] = (A, M, one)
    return trouves


t0 = time.time()
ecarts = 0
for k in (2, 3, 4, 5):
    t1 = time.time()
    tr = semianneaux(k)
    print("k=%d : %d semi-anneaux commutatifs idempotents à isomorphisme près (%.1f s)" % (k, len(tr), time.time() - t1))
    lg = int(math.floor(math.log2(k)))
    resume = {}
    for c, (A, M, one) in sorted(tr.items()):
        S = SA("S", list(range(k)), lambda x, y, A=A: A[x][y], lambda x, y, M=M: M[x][y], 0, one)
        S.verifier_axiomes()
        nu, _ = plus_grandes_familles(S, condition_nu)
        beta, _ = plus_grandes_familles(S, irredondante)
        mxs = []
        jeu_ok = True
        res_ok = True
        detail = []
        for n in (1, 2):
            N = 2 ** n
            pts = list(product(range(k), repeat=2 * n))
            mx = 0
            for z in pts:
                us = u_vals(S, z, n); h = H_def(S, us)
                mx = max(mx, len(D_of(S, us, h)))
            mxs.append(mx)
            inst = jeux.Instance(S, n, pts)
            for q in (1, 2):
                Cq = inst.C(q)
                vd, _ = inst.valeur("dec", q)
                vr, _ = inst.valeur("res", q)
                Mq, Mpq = inst.M_Mp(q)
                fr = jeux.formule_res(N, Mq, Mpq)
                if vd != jeux.formule_dec_C(N, Cq):
                    jeu_ok = False
                if vr != fr:
                    res_ok = False
                detail.append((n, q, str(vd), str(vr), Mq < Cq))
        chaine = max(mxs) <= nu <= beta <= lg
        atteint = mxs[1] == nu
        ok = chaine and jeu_ok and res_ok
        ecarts += not ok
        cle = (nu, beta, tuple(mxs), atteint)
        resume[cle] = resume.get(cle, 0) + 1
        if not ok:
            print("   ECART", c, nu, beta, mxs, jeu_ok, res_ok)
        nb_M_lt_C = sum(1 for d in detail if d[4])
        print("   %s un=%d nu=%d beta=%d max|D| n=1,2 = %s chaîne=%s décision=formule:%s restitution=formule:%s M_q<C_q:%d"
              % ("".join(map(str, c[:k * k])) + "|" + "".join(map(str, c[k * k:])), one, nu, beta, mxs, chaine,
                 jeu_ok, res_ok, nb_M_lt_C))
    print("   résumé (nu, beta, max|D| n=1,2, nu atteint à n=2) -> nombre :", resume)
print("écarts : %d ; durée %.1f s" % (ecarts, time.time() - t0))
