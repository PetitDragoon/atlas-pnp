"""Test << rang <= 3 >> rapide et parallele (meme principe que stab.rank3_search).

Lemme de rang modulaire (preuve dans le rapport) : pour une matrice a
coefficients dans Z[i] dont tous les mineurs ont une norme |m|^2 < P, le rang
apres reduction Z[i] -> F_P (i -> I, I^2 = -1) est egal au rang sur Q(i).
Ici les colonnes sont des termes elementaires (entrees de module <= 1) et une
cible f : par Hadamard un mineur 4 x 4 a |m|^2 <= |f|^2 * N^3 ; pour N = 16
et |f|_inf <= 4 cela fait <= 256 * 4096 ~ 1,1e6 ; pour N = 32, |f|_inf <= 4 :
<= 512 * 32768 ~ 1,7e7 ; pour N = 64, |f|_inf <= 1 : <= 64 * 262144 ~ 1,7e7 ;
toujours < P ~ 1e9.  (Le noyau de Z[i] -> F_P est l'ideal premier (P, i - I),
de norme P : un entier de Gauss z non nul avec |z|^2 < P n'y est pas.)  Les calculs mod P
sont donc exacts pour les rangs, et le filtre ci-dessous est rigoureux :
 - etat j : w_j = g_j - alpha_j f - beta_j g1 (nul en p1, p2), cle = w_j
   normalise, echelle s_j ;
 - paire (j, k) de meme cle : w_k = lam w_j, lam = s_k / s_j, et
   g_k - lam g_j = (alpha_k - lam alpha_j) f + (...) g1 ;
   f est dans vect(g1, g_j, g_k) si et seulement si alpha_k - lam alpha_j != 0
   (sinon la seule relation est une dependance entre g1, g_j, g_k).
 - etat d'image nulle : g dans vect(f, g1) : ecriture a deux termes si g n'est
   pas proportionnel a g1.
Chaque succes du filtre est ensuite verifie en arithmetique exacte sur Q(i).
"""
import multiprocessing as mp
import time
from stab import P, to_mod, gauss_to_mod, to_gq, solve_exact

_ST = None
_MODS = None
_F = None


def _init(states, F):
    global _ST, _MODS, _F
    _ST = states
    _MODS = [to_mod(s) for s in states]
    _F = F


def _one_rep(j1):
    F = _F
    mods = _MODS
    N = len(F)
    G = mods[j1]
    p1 = p2 = None
    det = 0
    for a in range(N):
        for b in range(a + 1, N):
            dd = (F[a] * G[b] - F[b] * G[a]) % P
            if dd:
                p1, p2, det = a, b, dd
                break
        if p1 is not None:
            break
    if p1 is None:
        return ("degenere", j1, [])
    dinv = pow(det, P - 2, P)
    Fp1, Fp2, Gp1, Gp2 = F[p1], F[p2], G[p1], G[p2]
    buckets = {}
    hits = []
    for j, v in enumerate(mods):
        v1, v2 = v[p1], v[p2]
        al = (v1 * Gp2 - v2 * Gp1) * dinv % P
        be = (Fp1 * v2 - Fp2 * v1) * dinv % P
        key = None
        sc = 0
        for z in range(N):
            w = (v[z] - al * F[z] - be * G[z]) % P
            if key is None:
                if w:
                    sc = w
                    winv = pow(w, P - 2, P)
                    key = [1]
            else:
                key.append(w * winv % P)
        if key is None:
            if j != j1:
                hits.append((j,))            # g dans vect(f, g1)
            continue
        k = tuple(key)
        lst = buckets.get(k)
        if lst is None:
            buckets[k] = [(j, sc, al)]
        else:
            for (j0, s0, a0) in lst:
                lam = sc * pow(s0, P - 2, P) % P
                if (al - lam * a0) % P:
                    hits.append((j0, j))
            lst.append((j, sc, al))
    return ("ok", j1, hits)


def rank3_parallel(target_gq, states, reps, workers=10, log=None):
    F = [gauss_to_mod((z.a, z.b)) for z in target_gq]
    ctx = mp.get_context("fork")
    found = []
    t0 = time.time()
    done = 0
    nhits = 0
    with ctx.Pool(workers, initializer=_init, initargs=(states, F)) as pool:
        for status, j1, hits in pool.imap_unordered(_one_rep, reps, chunksize=4):
            done += 1
            if status == "degenere":
                found.append(("degenere", j1))
                continue
            for h in hits:
                nhits += 1
                terms = [states[j1]] + [states[j] for j in h]
                sol = solve_exact([to_gq(t) for t in terms], target_gq)
                if sol is not None:
                    found.append((terms, sol))
            if log and done % 200 == 0:
                log(f"  ... {done}/{len(reps)} representants, {nhits} succes du "
                    f"filtre, {time.time() - t0:.0f} s")
    return found, {"reps": done, "succes_filtre": nhits,
                   "temps": round(time.time() - t0, 1)}
