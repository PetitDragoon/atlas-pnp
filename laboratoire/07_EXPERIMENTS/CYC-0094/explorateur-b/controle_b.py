#!/usr/bin/env python3
"""CYC-0094, explorateur B : contrôles exacts des identités employées pour D > n.

Tout est recalculé depuis les définitions, en caractéristiques 2 et 3 (et 5).
Bibliothèque standard seulement. Lancer : python3 -I controle_b.py [graine]

Contrôles :
  K1  Lemme B : pour P fonctionnel de degré <= D, somme des coefficients de support S_x = c_x.
  K2  Pliage tronqué (théorème 0, O1) : [m_x] Q_e = c_x dès que deg P <= n + e,
      avec Q_e = somme_{|E|<=e} prod_{i in E} (Phi_i - Id) P ;
      et forme close Q_e = somme_{|E'|<=e} gamma_{|E'|} Phi_{E'} P.
  K3  Témoins : T2 du cycle 88 (D = n+1) ; f_n(Z^2) (D = 2n, tous exposants >= 2).
  K4  Format « sommes de support » Y^Sigma : pour un circuit aléatoire de degré formel <= D
      (degré syntaxique éventuellement plus grand), l'homogénéisation tronquée à D, puis
      l'énumération des arbres d'analyse de support S_x, redonne la somme de support ;
      chaque arbre a t feuilles et t - 1 nœuds produits, n <= t <= D.
  K5  Échec attendu au-delà : Q_e avec deg P = n + e + 1 peut se tromper (témoin).
  K6  Table des budgets (O5) en fonction de tau, xi, eps (paramètres non explicites du texte).
"""
import itertools
import random
import sys

# ---------------------------------------------------------------- polynômes
# Un polynôme est un dict {exposants (tuple de longueur 2n) : coefficient mod p}.
# Variable Z_(i,b) <-> indice 2*i + b (i de 0 à n-1).


def padd(a, b, p, s=1):
    r = dict(a)
    for m, c in b.items():
        v = (r.get(m, 0) + s * c) % p
        if v:
            r[m] = v
        else:
            r.pop(m, None)
    return r


def pmul(a, b, p):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            v = (r.get(m, 0) + c1 * c2) % p
            if v:
                r[m] = v
            else:
                r.pop(m, None)
    return r


def pscal(a, k, p):
    return {m: (c * k) % p for m, c in a.items() if (c * k) % p}


def var(j, N):
    e = [0] * N
    e[j] = 1
    return {tuple(e): 1}


def const(k, N, p):
    return {tuple([0] * N): k % p} if k % p else {}


def deg(a):
    return max((sum(m) for m in a), default=-1)


def evalp(a, pt, p):
    s = 0
    for m, c in a.items():
        t = c
        for x, e in zip(pt, m):
            if e:
                t = t * pow(x, e, p) % p
        s = (s + t) % p
    return s


def specialize(a, idx, vals, p):
    """Remplace les variables d'indices idx par les constantes vals."""
    r = {}
    for m, c in a.items():
        t = c
        mm = list(m)
        for j, v in zip(idx, vals):
            if mm[j]:
                t = t * pow(v, mm[j], p) % p
                mm[j] = 0
        if t:
            k = tuple(mm)
            v2 = (r.get(k, 0) + t) % p
            if v2:
                r[k] = v2
            else:
                r.pop(k, None)
    return r


# ---------------------------------------------------------------- objets du cycle

def motif(x, n):
    e = [0] * (2 * n)
    for i, b in enumerate(x):
        e[2 * i + b] = 1
    return tuple(e)


def fn_poly(c, n, p):
    return {motif(x, n): c[x] % p for x in itertools.product((0, 1), repeat=n) if c[x] % p}


def support_sum(P, x, n, p):
    S = set(2 * i + b for i, b in enumerate(x))
    s = 0
    for m, cf in P.items():
        if set(j for j, e in enumerate(m) if e) == S:
            s = (s + cf) % p
    return s


def random_ideal_element(n, D, p, rng, terms):
    """Élément aléatoire de I = (Z^2 - Z), de degré formel <= D."""
    N = 2 * n
    g = {}
    for _ in range(terms):
        j = rng.randrange(N)
        k = rng.randint(0, D - 2)
        e = [0] * N
        for _ in range(k):
            e[rng.randrange(N)] += 1
        mono = {tuple(e): rng.randrange(1, p)}
        zz = padd(pmul(var(j, N), var(j, N), p), var(j, N), p, -1)
        g = padd(g, pmul(mono, zz, p), p)
    return g


def random_functional(n, D, p, rng, terms=12, c=None):
    if c is None:
        c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
    P = padd(fn_poly(c, n, p), random_ideal_element(n, D, p, rng, terms), p)
    return P, c


def is_functional(P, c, n, p):
    for a in itertools.product((0, 1), repeat=2 * n):
        fa = 0
        for x in itertools.product((0, 1), repeat=n):
            t = c[x]
            for i, b in enumerate(x):
                t *= a[2 * i + b]
            fa += t
        if evalp(P, a, p) != fa % p:
            return False
    return True


# Opérateur de pliage d'un groupe : Phi_i(G) = Z_(i,0)(G(1,0) - G(0,0)) + Z_(i,1)(G(0,1) - G(0,0)).

def phi(G, i, n, p):
    N = 2 * n
    j0, j1 = 2 * i, 2 * i + 1
    g10 = specialize(G, (j0, j1), (1, 0), p)
    g01 = specialize(G, (j0, j1), (0, 1), p)
    g00 = specialize(G, (j0, j1), (0, 0), p)
    a = pmul(var(j0, N), padd(g10, g00, p, -1), p)
    b = pmul(var(j1, N), padd(g01, g00, p, -1), p)
    return padd(a, b, p)


def fold_trunc(P, n, e, p):
    """Q_e = somme_{|E|<=e} prod_{i in E}(Phi_i - Id) P."""
    Q = {}
    for k in range(e + 1):
        for E in itertools.combinations(range(n), k):
            G = P
            for i in E:
                G = padd(phi(G, i, n, p), G, p, -1)
            Q = padd(Q, G, p)
    return Q


def binom(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for t in range(b):
        r = r * (a - t) // (t + 1)
    return r


def fold_closed(P, n, e, p):
    """Forme close : somme_{|E'|<=e} gamma_{|E'|} Phi_{E'} P,
    gamma_k = somme_{j=0}^{e-k} (-1)^j C(n-k, j)."""
    Q = {}
    for k in range(e + 1):
        gam = sum((-1) ** j * binom(n - k, j) for j in range(e - k + 1))
        for E in itertools.combinations(range(n), k):
            G = P
            for i in E:
                G = phi(G, i, n, p)
            Q = padd(Q, pscal(G, gam, p), p)
    return Q


def fold_size_bound(s, n, e):
    """Majorant de la taille du circuit de Q_e (copies spécialisées + facteurs linéaires)."""
    return sum(binom(n, k) * 3 ** k * (s + 3 * k + 1) for k in range(e + 1))


# ---------------------------------------------------------------- circuits et format Y^Sigma

def random_circuit(n, p, rng, size, mulprob=0.45):
    """Portes : ('in', j), ('const', k), ('+', a, b, wa, wb), ('*', a, b)."""
    N = 2 * n
    gates = [('in', j) for j in range(N)] + [('const', 1)]
    for _ in range(size):
        a = rng.randrange(len(gates))
        b = rng.randrange(len(gates))
        if rng.random() < mulprob:
            gates.append(('*', a, b))
        else:
            gates.append(('+', a, b, rng.randrange(p), rng.randrange(p)))
    return gates


def circuit_poly(gates, n, p):
    N = 2 * n
    vals = []
    for g in gates:
        if g[0] == 'in':
            vals.append(var(g[1], N))
        elif g[0] == 'const':
            vals.append(const(g[1], N, p))
        elif g[0] == '+':
            vals.append(padd(pscal(vals[g[1]], g[3], p), pscal(vals[g[2]], g[4], p), p))
        else:
            vals.append(pmul(vals[g[1]], vals[g[2]], p))
    return vals


def syntactic_degree(gates):
    d = []
    for g in gates:
        if g[0] == 'in':
            d.append(1)
        elif g[0] == 'const':
            d.append(0)
        elif g[0] == '+':
            d.append(max(d[g[1]], d[g[2]]))
        else:
            d.append(d[g[1]] + d[g[2]])
    return d


def homogenize(gates, D, p):
    """Homogénéisation de Strassen tronquée au degré D.
    Nœud (g, k) = composante de degré k de la porte g, décrite par une liste de termes :
      ('leaf', j, w) [k = 1], ('scal', (g', k), w) [unaire], ('prod', (a, j), (b, k-j), w).
    Le degré 0 est un scalaire sc[g]."""
    sc = []
    terms = {}
    for gi, g in enumerate(gates):
        if g[0] == 'in':
            sc.append(0)
            terms[(gi, 1)] = [('leaf', g[1], 1)]
        elif g[0] == 'const':
            sc.append(g[1] % p)
        elif g[0] == '+':
            a, b, wa, wb = g[1], g[2], g[3], g[4]
            sc.append((wa * sc[a] + wb * sc[b]) % p)
            for k in range(1, D + 1):
                L = []
                if (a, k) in terms and wa:
                    L.append(('scal', (a, k), wa))
                if (b, k) in terms and wb:
                    L.append(('scal', (b, k), wb))
                if L:
                    terms[(gi, k)] = L
        else:
            a, b = g[1], g[2]
            sc.append(sc[a] * sc[b] % p)
            for k in range(1, D + 1):
                L = []
                if sc[b] and (a, k) in terms:
                    L.append(('scal', (a, k), sc[b]))
                if sc[a] and (b, k) in terms:
                    L.append(('scal', (b, k), sc[a]))
                for j in range(1, k):
                    if (a, j) in terms and (b, k - j) in terms:
                        L.append(('prod', (a, j), (b, k - j), 1))
                if L:
                    terms[(gi, k)] = L
    return sc, terms


def parse_trees(node, terms, p, memo):
    """Liste de (feuilles triées, poids, nb de nœuds produits) pour tous les arbres d'analyse."""
    if node in memo:
        return memo[node]
    out = []
    for t in terms.get(node, []):
        if t[0] == 'leaf':
            out.append(((t[1],), t[2] % p, 0))
        elif t[0] == 'scal':
            for lv, w, np_ in parse_trees(t[1], terms, p, memo):
                if w * t[2] % p:
                    out.append((lv, w * t[2] % p, np_))
        else:
            A = parse_trees(t[1], terms, p, memo)
            B = parse_trees(t[2], terms, p, memo)
            for la, wa, na in A:
                for lb, wb, nb in B:
                    w = wa * wb * t[3] % p
                    if w:
                        out.append((tuple(sorted(la + lb)), w, na + nb + 1))
    memo[node] = out
    return out


# ---------------------------------------------------------------- contrôles

def check_lemmaB_and_fold(rng, p, n, e, trials):
    nb = 0
    for _ in range(trials):
        D = n + e
        P, c = random_functional(n, D, p, rng)
        assert deg(P) <= D
        if n <= 3:
            assert is_functional(P, c, n, p)
        Q = fold_trunc(P, n, e, p)
        Qc = fold_closed(P, n, e, p)
        for x in itertools.product((0, 1), repeat=n):
            assert support_sum(P, x, n, p) == c[x] % p, "lemme B"
            assert Q.get(motif(x, n), 0) == c[x] % p, ("pliage tronqué", p, n, e, x)
            assert Qc.get(motif(x, n), 0) == c[x] % p, "forme close"
            nb += 3
    return nb


def check_beyond(rng, p, n, e, trials):
    """Avec deg P = n+e+1, Q_e peut se tromper : on compte les échecs (attendus > 0)."""
    wrong = 0
    for _ in range(trials):
        P, c = random_functional(n, n + e + 1, p, rng, terms=20)
        Q = fold_trunc(P, n, e, p)
        if any(Q.get(motif(x, n), 0) != c[x] % p for x in itertools.product((0, 1), repeat=n)):
            wrong += 1
    return wrong


def check_witnesses(rng, p, n):
    N = 2 * n
    c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
    f = fn_poly(c, n, p)
    # T2 (cycle 88) : f + (Z_(1,0)^2 - Z_(1,0)) Z_(2,0)...Z_(n,0)
    z10 = var(0, N)
    corr = padd(pmul(z10, z10, p), z10, p, -1)
    for i in range(1, n):
        corr = pmul(corr, var(2 * i, N), p)
    T2 = padd(f, corr, p)
    x0 = tuple([0] * n)
    ok_t2 = (T2.get(motif(x0, n), 0) == (c[x0] - 1) % p
             and fold_trunc(T2, n, 1, p).get(motif(x0, n), 0) == c[x0] % p
             and support_sum(T2, x0, n, p) == c[x0] % p)
    # f_n(Z^2) : degré 2n, tous les monômes de support S_x ont des exposants 2
    sq = {tuple(2 * k for k in m): cf for m, cf in f.items()}
    motif_zero = all(sq.get(motif(x, n), 0) == 0 for x in itertools.product((0, 1), repeat=n))
    sums_ok = all(support_sum(sq, x, n, p) == c[x] % p for x in itertools.product((0, 1), repeat=n))
    fold_n_ok = all(fold_trunc(sq, n, n, p).get(motif(x, n), 0) == c[x] % p
                    for x in itertools.product((0, 1), repeat=n))
    fold_short = sum(fold_trunc(sq, n, n - 1, p).get(motif(x, n), 0) != c[x] % p
                     for x in itertools.product((0, 1), repeat=n))
    return ok_t2, motif_zero, sums_ok, fold_n_ok, fold_short, sum(1 for x in c if c[x] % p)


def check_format_sigma(rng, p, n, D, trials, size, force_cancel=False):
    """K4 : circuits aléatoires de degré formel <= D (on rejette les autres)."""
    done = 0
    tries = 0
    synt_gt = 0
    while done < trials and tries < 200 * trials:
        tries += 1
        gates = random_circuit(n, p, rng, size)
        if force_cancel:
            # ajoute u = produit de degré syntaxique > D, puis out + (u - u)
            out0 = len(gates) - 1
            u = rng.randrange(2 * n)
            for _ in range(D):
                gates.append(('*', len(gates) - 1 if gates[-1][0] == '*' else u, u))
            gates.append(('+', len(gates) - 1, len(gates) - 1, 1, p - 1))
            gates.append(('+', out0, len(gates) - 1, 1, 1))
        vals = circuit_poly(gates, n, p)
        P = vals[-1]
        if deg(P) > D or deg(P) < n:
            continue
        sd = syntactic_degree(gates)[-1]
        if sd > 4 * D and not force_cancel:
            continue  # énumération trop longue ; ce n'est pas une restriction de la preuve
        if sd > deg(P):
            synt_gt += 1
        sc, terms = homogenize(gates, D, p)
        out = len(gates) - 1
        # 1) les composantes tronquées redonnent P
        memo = {}
        recon = {}
        trees_by_t = {}
        for k in range(1, D + 1):
            for lv, w, npr in parse_trees((out, k), terms, p, memo):
                assert len(lv) == k and npr == k - 1, "t feuilles, t-1 produits"
                e = [0] * (2 * n)
                for j in lv:
                    e[j] += 1
                recon = padd(recon, {tuple(e): w}, p)
                trees_by_t.setdefault(k, []).append((lv, w))
        recon = padd(recon, const(sc[out], 2 * n, p), p)
        assert recon == P, "homogénéisation tronquée"
        # 2) coordonnée x de Y^Sigma = somme sur les arbres de support S_x
        for x in itertools.product((0, 1), repeat=n):
            S = set(2 * i + b for i, b in enumerate(x))
            ysig = 0
            for k in range(n, D + 1):
                for lv, w in trees_by_t.get(k, []):
                    if set(lv) == S:
                        ysig = (ysig + w) % p
            assert ysig == support_sum(P, x, n, p), "Y^Sigma"
            # B0 : somme de Möbius des valeurs sur la face de S_x
            alt = 0
            for T in itertools.product((0, 1), repeat=n):
                pt = [0] * (2 * n)
                for i, b in enumerate(x):
                    if T[i]:
                        pt[2 * i + b] = 1
                alt = (alt + (-1) ** (n - sum(T)) * evalp(P, pt, p)) % p
            assert alt == ysig, "B0"
        done += 1
    return done, synt_gt


def budget_table(tau, xi, eps, rho_frac=0.01):
    """Marges d'exposant (en puissances de n, polylogs négligés) pour D = n^(1+eps).
    Chaque marge doit être > 0. Les constantes non explicites (K0, C*, R) entrent par tau.
    On suppose R <= n^(1e-7) (l. 836) : log_n R <= 1e-7."""
    lR = 1e-7
    rows = []
    # l. 1072-1078 : 2^{-T} r D + V0 = o(r n^{1-xi})
    rows.append(("l. 1075-1078 (o(X0), terme 2^-T rD)", (1 - xi) - (1 + eps - tau)))
    rows.append(("l. 1072-1078 (o(X0), terme V0 = rD n^-.2)", (1 - xi) - (0.8 + eps)))
    # l. 1084-1094 et 1255-1259 : reconstruction publique <= r n^.95
    rows.append(("l. 1084-1094 (reconstruction R T V0 n^.001 <= r n^.95)", 0.95 - (0.8 + eps + 0.001 + lR)))
    # § 8 étiquetage : V0 Z0^4 n^.003 = V0 R^128 n^.003 <= r n^.95
    rows.append(("l. 1109-1115 (étiquetage V0 R^128 n^.003 <= r n^.95)", 0.95 - (0.8 + eps + 128 * lR + 0.003)))
    # l. 1210-1213 : registre <= r n^.90 (profils ~ R V0)
    rows.append(("l. 1210-1213 (registre R V0 <= r n^.90)", 0.90 - (0.8 + eps + lR)))
    # l. 1271 : appels de cellules (au plus V0) <= r n^.95
    rows.append(("l. 1237-1252, 1271 (appels <= V0 <= r n^.95)", 0.95 - (0.8 + eps)))
    # l. 1292 : Rr(2D-1) <= r^2  <=>  D <= r/(2R) : exponentiel, marge infinie
    rows.append(("l. 1292 (Rr(2D-1) <= L)", float('inf')))
    # ticks vivants : O(r n^.95) + X0 polylog <= r n^{1-xi/2}/2
    rows.append(("l. 845, 1271 (ticks vivants, xi)", min((1 - xi / 2) - 0.95, xi / 2)))
    return rows


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 94
    rng = random.Random(seed)
    total = 0
    print("CYC-0094 · explorateur B · contrôles exacts · graine", seed)
    print("K1+K2 lemme B, pliage tronqué et forme close")
    for p in (2, 3, 5):
        for n in (2, 3, 4):
            for e in (0, 1, 2, 3):
                if n == 4 and e == 3 and p == 5:
                    continue
                k = check_lemmaB_and_fold(rng, p, n, e, trials=6 if n < 4 else 3)
                total += k
        print(f"  p={p} : ok")
    print("K3 témoins")
    for p in (2, 3):
        for n in (2, 3, 4):
            r = check_witnesses(rng, p, n)
            print(f"  p={p} n={n} : T2 corrigé par Q_1={r[0]} ; f(Z^2) motif nul={r[1]}, "
                  f"sommes de support justes={r[2]}, Q_n juste={r[3]}, Q_(n-1) cases fausses={r[4]} "
                  f"(cases non nulles de c : {r[5]})")
            assert r[0] and r[1] and r[2] and r[3]
            total += 4
    print("K5 au-delà de n+e : nombre de tirages où Q_e se trompe (attendu > 0)")
    for p in (2, 3):
        for n in (3, 4):
            for e in (0, 1):
                w = check_beyond(rng, p, n, e, trials=40)
                print(f"  p={p} n={n} e={e} deg=n+e+1 : {w}/40 tirages faux")
    print("K4 format Y^Sigma (arbres d'analyse de support S_x)")
    for p in (2, 3):
        for (n, D) in ((2, 4), (3, 5), (3, 6)):
            d, sg = check_format_sigma(rng, p, n, D, trials=8, size=9)
            print(f"  p={p} n={n} D={D} : {d} circuits contrôlés, dont {sg} de degré syntaxique > formel")
            total += d
            d, sg = check_format_sigma(rng, p, n, D, trials=4, size=7, force_cancel=True)
            print(f"  p={p} n={n} D={D} (annulation forcée) : {d} circuits, dont {sg} de degré syntaxique > formel")
            assert sg == d
            total += d
    print("K2' majorant de taille du pliage tronqué : log2(taille/s) pour s = 2^20")
    for n in (64, 1024, 2 ** 20):
        for e in (1, 4, 16):
            b = fold_size_bound(2 ** 20, n, e)
            print(f"  n={n} e={e} : log2(taille) = {b.bit_length() - 1}, e*log2(3n) = {e * (3 * n).bit_length()}")
    print("K6 table des budgets pour D = n^(1+eps)")
    for tau in (1e-7, 3e-8):
        for xi_mode in ("tau/3", "tau/100"):
            xi = tau / 3 if xi_mode == "tau/3" else tau / 100
            for eps in (0.5 * tau, 0.66 * tau, 0.7 * tau, 0.98 * tau, 1.02 * tau):
                rows = budget_table(tau, xi, eps)
                worst = min(rows, key=lambda r: r[1])
                status = "tient" if worst[1] > 0 else "CASSE"
                print(f"  tau={tau:.0e} xi={xi_mode} eps={eps / tau:.2f}tau : {status} ; "
                      f"contrainte la plus serrée : {worst[0]} (marge {worst[1]:.2e})")
    print("total des contrôles d'égalité :", total)


if __name__ == "__main__":
    main()
