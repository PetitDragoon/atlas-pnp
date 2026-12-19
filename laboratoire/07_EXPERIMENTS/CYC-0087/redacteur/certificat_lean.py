"""CYC-0087, rédacteur : certificat entier de 2*T(C0) - n au format exact de la cible Lean.

Construit, pour G_{k,r}, la liste des termes (c, m, (etiq, u, v, a, b)) de la démonstration
(théorème 1 de 05_PROOFS/DRAFTS/CYC-0087.md) :
  E1(u,v)   = s(u,v) + s(v,u) - 1
            = sum_a x_{u,a} S_v + S_u - sum_a A_{uv,a}                      (degré <= 2)
  E2(u,v,w) = s(u,v) + s(v,w) - Phi(u,w),  Phi(u,w) = sum_a x_{u,a}x_{w,a} + 2 sum_a x_{u,a}x_{w,a-1}
            = - s(u,v) S_w - s(v,w) S_u + Phi(u,w) S_v
              + sum_{a,c} k1(c-a) x_{w,c} A_{uv,a} + sum_{a!=c} k2(c-a) x_{u,a} A_{vw,c}   (degré <= 3)
    avec k1(0) = -1, k1(1) = 1, k1(2) = -2 ; k2(1) = 1, k2(2) = -2.
  chaîne W_0 = 2C_0, W_1, ..., W_r, Z (positions j dans Z/2n) ; déformation par E2 ; fin par E1.
Vérifie : (1) chaque terme satisfait les conditions de la cible Lean (degré, indices, adjacence
codée telle quelle, a != b pour U) ; (2) la somme développée sur Z vaut exactement
2*T(C0) - n, T(C0) = sum_v sum_a x_{v,a} x_{v+1,a+1} ; (3) la réduction mod 2 vaut 1.
Contrôles annexes : E1 et E2 seuls ; pont avec l'orientation descendante de C ;
même identité pour n pair (la parité de n ne sert qu'à la réduction modulo 2).
Usage : python3 -B certificat_lean.py kmax rmax [fichier_export_k_r]
"""
import sys
import time
from outils import (var, mono, padd, pmul, pscal, deg, ax_S, ax_A, s, Xsum,
                    Graphe, poly_terme, somme_termes)

K1 = {0: -1, 1: 1, 2: -2}
K2 = {1: 1, 2: -2}


def termes_E1(u, v):
    T = [(1, [(u, a)], (0, v, 0, 0, 0)) for a in range(3)]
    T.append((1, [], (0, u, 0, 0, 0)))
    T += [(-1, [], (1, u, v, a, 0)) for a in range(3)]
    return T


def termes_E2(u, v, w):
    T = []
    for a in range(3):
        T.append((-1, [(u, a), (v, a + 1)], (0, w, 0, 0, 0)))
        T.append((-1, [(v, a), (w, (a + 1) % 3)], (0, u, 0, 0, 0)))
        T.append((1, [(u, a), (w, a)], (0, v, 0, 0, 0)))
        T.append((2, [(u, a), (w, (a - 1) % 3)], (0, v, 0, 0, 0)))
    for a in range(3):
        for c in range(3):
            T.append((K1[(c - a) % 3], [(w, c)], (1, u, v, a, 0)))
            if c != a:
                T.append((K2[(c - a) % 3], [(u, a)], (1, v, w, c, 0)))
    # normalisation des couleurs (Fin 3)
    return [(c, [(x, col % 3) for (x, col) in m], e) for (c, m, e) in T]


def neg(T):
    return [(-c, m, e) for (c, m, e) in T]


def phi(u, w):
    p = {mono(var(u, a), var(w, a)): 1 for a in range(3)}
    for a in range(3):
        p = padd(p, {mono(var(u, a), var(w, a - 1)): 2})
    return p


def marches(G):
    """W_0, ..., W_r, Z : listes de 2n sommets (positions j dans Z/2n)."""
    n, r = G.n, G.r
    W = [[G.som(j % n, 0) for j in range(2 * n)]]
    for st in range(1, r + 1):
        W.append([G.som(j % n, st if j % 2 == st % 2 else st - 1) for j in range(2 * n)])
    W.append([G.som(j % n, r) if j % 2 == r % 2 else G.z for j in range(2 * n)])
    return W


def certificat(G):
    n = G.n
    W = marches(G)
    L = 2 * n
    T = []
    for st in range(1, len(W)):
        A, B = W[st - 1], W[st]
        diff = [j for j in range(L) if A[j] != B[j]]
        par = (st % 2) if st <= G.r else ((G.r + 1) % 2)
        assert all(j % 2 == par for j in diff) and len(diff) == n
        for j in diff:
            a, b = A[(j - 1) % L], A[(j + 1) % L]
            assert A[(j - 1) % L] == B[(j - 1) % L] and A[(j + 1) % L] == B[(j + 1) % L]
            for mid in (A[j], B[j]):
                assert G.adj(a, mid) and G.adj(mid, b), (st, j)
            T += termes_E2(a, A[j], b) + neg(termes_E2(a, B[j], b))
    Z = W[-1]
    for j in range(L):
        if Z[j] != G.z:
            T += termes_E1(G.z, Z[j])
    return T, W


def T_C0(G):
    p = {}
    for v in range(G.n):
        p = padd(p, s(G.som(v, 0), G.som(v + 1, 0)))
    return p


def cond_lean(t, k, r):
    """Conditions de la cible Lean, recopiées telles quelles."""
    n = 2 * k + 1
    N = (r + 1) * n + 1
    c, m, (e, u, v, a, b) = t
    if not (e <= 3):
        return False
    if not (len(m) + (1 if e == 0 else 2) <= 3):
        return False
    if not (u < N):
        return False
    if e == 1:
        Z = (r + 1) * n
        ok = v < N and (
            (u < Z and v < Z and (v % n == (u % n + 1) % n or u % n == (v % n + 1) % n) and
             ((u // n == 0 and v // n == 0) or u // n + 1 == v // n or v // n + 1 == u // n)) or
            (u == Z and v < Z and v // n == r) or
            (v == Z and u < Z and u // n == r))
        if not ok:
            return False
    if e == 2 and a == b:
        return False
    return all(0 <= w < N and 0 <= col < 3 for (w, col) in m)


def controles_locaux():
    u, v, w = 0, 1, 2
    e1 = padd(padd(s(u, v), s(v, u)), {(): -1})
    ok1 = somme_termes(termes_E1(u, v)) == e1
    e2 = padd(padd(s(u, v), s(v, w)), phi(u, w), -1)
    ok2 = somme_termes(termes_E2(u, v, w)) == e2
    # E2 reste une identité de polynômes quand u = w (substitution)
    e2b = padd(padd(s(u, v), s(v, u)), phi(u, u), -1)
    ok3 = somme_termes(termes_E2(u, v, u)) == e2b
    print(f"E1 exacte : {ok1} ; E2 exacte : {ok2} ; E2 avec u = w : {ok3} ; "
          f"degrés max {max(deg(poly_terme(t)) for t in termes_E1(u, v))}, "
          f"{max(deg(poly_terme(t)) for t in termes_E2(u, v, w))}")
    return ok1 and ok2 and ok3


def pont_orientation(G):
    """2T_L - n = -(2T_C - n) + 2 sum_j E1((j,0),(j+1,0)), T_C = sum_j t_C, t_C(u->v) = s(v,u)."""
    TL = T_C0(G)
    TC = {}
    for v in range(G.n):
        TC = padd(TC, s(G.som(v + 1, 0), G.som(v, 0)))
    E1s = {}
    for v in range(G.n):
        E1s = padd(E1s, somme_termes(termes_E1(G.som(v, 0), G.som(v + 1, 0))))
    gauche = padd(pscal(TL, 2), {(): -G.n})
    droite = padd(pscal(padd(pscal(TC, 2), {(): -G.n}), -1), pscal(E1s, 2))
    return gauche == droite


def main():
    kmax, rmax = int(sys.argv[1]), int(sys.argv[2])
    export = sys.argv[3] if len(sys.argv) > 3 else None
    assert controles_locaux()
    tout = True
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            t0 = time.time()
            G = Graphe(2 * k + 1, r)
            T, _ = certificat(G)
            okc = all(cond_lean(t, k, r) for t in T)
            somme = somme_termes(T)
            cible = padd(pscal(T_C0(G), 2), {(): -(2 * k + 1)})
            oki = somme == cible
            mod2 = {m: x % 2 for m, x in somme.items() if x % 2}
            ok2 = mod2 == {(): 1}
            dmax = max(len(m) + (1 if e == 0 else 2) for (_, m, (e, *_r)) in T)
            okp = pont_orientation(G) if (k <= 4 and r <= 4) else None
            tout &= okc and oki and ok2 and okp is not False
            print(f"k={k} r={r} : termes={len(T)}  conditions Lean={okc}  identité sur Z={oki}  "
                  f"deg max={dmax}  mod 2 = 1 : {ok2}  pont orientation C={okp}  "
                  f"[{time.time() - t0:.2f} s]", flush=True)
    # n pair : l'identité tient encore (sans réfutation, puisque n est pair)
    for n in (4, 6, 8):
        for r in (1, 2, 3):
            G = Graphe(n, r)
            T, _ = certificat(G)
            ok = somme_termes(T) == padd(pscal(T_C0(G), 2), {(): -n})
            tout &= ok
            print(f"contrôle n pair : n={n} r={r} : identité 2T - n sur Z = {ok}")
    if export:
        k, r = map(int, export.split('_'))
        T, _ = certificat(Graphe(2 * k + 1, r))
        with open(f"sorties/certificat_lean_k{k}_r{r}.txt", "w") as f:
            f.write(f"# G_{{{k},{r}}} : {len(T)} termes (c, m, (etiq, u, v, a, b)), format de la cible Lean\n")
            for t in T:
                f.write(repr(t) + "\n")
    print("TOUT VRAI" if tout else "ÉCHEC")


if __name__ == "__main__":
    main()
