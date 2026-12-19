"""O2/O3 · Symétries extrêmes aux arités 7 à 9 par SAT (CYC-0082, explorateur B).

Question « minmax » : plus petit K tel qu'il existe une symétrie pliée idempotente d'arité n dont chaque
coordonnée a au plus K arêtes pivots représentantes, c'est-à-dire une influence uniforme
Inf_i = K_i / 2^{n-2} <= K / 2^{n-2}. (Pliage : l'arête (x, x+e_i) et l'arête (¬(x+e_i), ¬x) ont le même
statut ; on garde un représentant par paire, d'où 2^{n-2} arêtes par coordonnée.)
Question « maxtot » : plus grand T tel qu'il existe une symétrie d'influence uniforme totale >= T / 2^{n-2}.

Contraintes de symétrie ajoutées paresseusement : le candidat rendu par le solveur est contrôlé par
noyau.violations_multiples (parcours en profondeur), qui rend des matrices violantes ; leurs lignes donnent
des clauses ; on recommence. Chaque témoin final est recontrôlé par noyau.est_symetrie et ses influences
sont recalculées par noyau.pivots_par_poids (code indépendant de l'encodage).

    python3 -B extremes.py minmax 7
    python3 -B extremes.py maxtot 7
"""
import sys, time
import noyau as N


def violations_multiples(t, n, maxi=3000):
    zeros = set(x for x in range(1 << n) if t[x] == 0)
    pref = [set(z & ((1 << m) - 1) for z in zeros) for m in range(n + 1)]
    out = set()

    def dfs(m, lignes):
        if len(out) >= maxi:
            return
        if m == n:
            out.add(frozenset(lignes))
            return
        for a in N.A:
            nouv = tuple(lignes[j] | (a[j] << m) for j in range(5))
            if all(v in pref[m + 1] for v in nouv):
                dfs(m + 1, nouv)

    dfs(0, (0,) * 5)
    return out


class Enc:
    def __init__(self, n):
        self.n = n
        self.nv = (1 << (n - 1)) - 1
        self.cl = []

    def nouveau(self):
        self.nv += 1
        return self.nv

    def ajoute(self, c):
        """c : liste de littéraux entiers ou constantes 0/1 (1 = vrai -> clause satisfaite)."""
        out = []
        for l in c:
            if l is True:
                return
            if l is False:
                continue
            out.append(l)
        self.cl.append(out)


def L(x, n):
    """Littéral DIMACS de « f(x) = 1 », ou True/False."""
    v = N.var_pliee(x, n)
    if isinstance(v, tuple):
        return v[0] if v[1] else -v[0]
    return v == 1


def neg(l):
    if l is True:
        return False
    if l is False:
        return True
    return -l


def aretes(n, i):
    b = 1 << i
    plein = (1 << n) - 1
    reps = set()
    for x in range(1 << n):
        if x & b:
            continue
        y = plein ^ (x | b)          # ¬(x + e_i), bit i nul
        reps.add(min(x, y))
    return sorted(reps)


def pivots(enc, n, i, sens):
    """Variables d_e pour les arêtes représentantes de la coordonnée i.
    sens 'haut' : d_e vrai si l'arête est pivot (pour borner par au plus) ;
    sens 'bas'  : d_e vrai seulement si l'arête est pivot (pour borner par au moins)."""
    ds = []
    for x in aretes(n, i):
        a, c = L(x, n), L(x | (1 << i), n)
        d = enc.nouveau()
        if sens == "haut":
            enc.ajoute([neg(a), c, d])
            enc.ajoute([a, neg(c), d])
        else:
            enc.ajoute([-d, a, c])
            enc.ajoute([-d, neg(a), neg(c)])
        ds.append(d)
    return ds


def au_plus(enc, xs, K):
    m = len(xs)
    if K >= m:
        return
    if K == 0:
        for x in xs:
            enc.ajoute([-x])
        return
    s = [[enc.nouveau() for _ in range(K)] for _ in range(m)]
    enc.ajoute([-xs[0], s[0][0]])
    for k in range(1, K):
        enc.ajoute([-s[0][k]])
    for j in range(1, m):
        enc.ajoute([-xs[j], s[j][0]])
        enc.ajoute([-s[j - 1][0], s[j][0]])
        for k in range(1, K):
            enc.ajoute([-xs[j], -s[j - 1][k - 1], s[j][k]])
            enc.ajoute([-s[j - 1][k], s[j][k]])
        enc.ajoute([-xs[j], -s[j - 1][K - 1]])


def au_moins(enc, xs, T):
    au_plus(enc, [-x for x in xs], len(xs) - T) if T > 0 else None


def graines(n, nb=400000, graine=1):
    """Clauses de symétrie de départ : toutes les matrices si n <= 8, sinon un échantillon aléatoire."""
    import random
    if n <= 8:
        rows = N.clauses_preservation(n)
    else:
        rnd = random.Random(graine)
        rows = set()
        for _ in range(nb):
            cols = [N.A[rnd.randrange(6)] for _ in range(n)]
            rows.add(frozenset(N.lignes_de(cols, n)))
    return set(tuple(c) for c in N.cnf_pliee(n, rows))


GRAINES = {}


def resout_cegar(n, base, solveur="cadical", temps=600, journal=None):
    if n not in GRAINES:
        GRAINES[n] = graines(n)
    clauses = set(GRAINES[n])
    tours = 0
    while True:
        tours += 1
        cnf = base.cl + [list(c) for c in clauses]
        st, mod = N.resoudre(base.nv, cnf, solveur, temps=temps)
        if st != "SAT":
            return st, None, tours, len(clauses)
        t = N.table_depuis_modele(mod, n)
        viol = violations_multiples(t, n)
        if journal:
            journal(f"      tour {tours} : {len(clauses)} clauses de symétrie, {len(viol)} violations")
        if not viol:
            GRAINES[n] = clauses
            return "SAT", t, tours, len(clauses)
        for rows in viol:
            c = []
            sat = False
            for x in rows:
                l = L(x, n)
                if l is True:
                    sat = True
                    break
                if l is False:
                    continue
                c.append(l)
            if not sat:
                clauses.add(tuple(sorted(set(c))))


def instance_minmax(n, K):
    e = Enc(n)
    for i in range(n):
        au_plus(e, pivots(e, n, i, "haut"), K)
    return e


def instance_maxtot(n, T):
    e = Enc(n)
    ds = []
    for i in range(n):
        ds += pivots(e, n, i, "bas")
    au_moins(e, ds, T)
    return e


def rapport(t, n, ent):
    assert N.est_pliee(t, n) and N.est_idempotente(t, n)
    ok = N.est_symetrie(t, n)
    c = N.pivots_par_poids(t, n)
    u = [N.influence_biaisee(ci, n, 0.5) for ci in c]
    ph = [N.influence_shapley(ci, n) for ci in c]
    return (f"{ent} recontrôle={ok} unate={N.est_unate(t, n)} · Inf uniformes {[round(v, 4) for v in u]} (max {max(u):.4f}, "
            f"total {sum(u):.4f}) · Shapley max {max(ph):.4f} total {sum(ph):.4f}\n      table {''.join(map(str, t))}")


if __name__ == "__main__":
    mode, n = sys.argv[1], int(sys.argv[2])
    E = 1 << (n - 2)
    t0 = time.time()
    if mode == "minmax":
        # point de départ : la majorité (si symétrie) ou E ; descente par dichotomie
        lo, hi = 0, E
        meilleur = None
        while lo < hi:
            K = (lo + hi) // 2
            st, t, tr, nc = resout_cegar(n, instance_minmax(n, K))
            print(f"   n={n} K={K} (Inf <= {K / E:.4f}) : {st} ({tr} tours, {nc} clauses, {time.time() - t0:.0f} s)", flush=True)
            if st == "SAT":
                hi = K
                meilleur = t
            elif st == "UNSAT":
                lo = K + 1
            else:
                print("   inconnu : arrêt"); break
        print(f"arité {n} : plus petite borne commune des influences uniformes = {lo}/{E} = {lo / E:.4f}")
        if meilleur:
            print(rapport(meilleur, n, "   témoin :"))
    elif mode == "maxtot":
        N_ar = n * E
        lo, hi = 0, N_ar
        meilleur = None
        while lo < hi:
            T = (lo + hi + 1) // 2
            st, t, tr, nc = resout_cegar(n, instance_maxtot(n, T))
            print(f"   n={n} T={T} (total >= {T / E:.4f}) : {st} ({tr} tours, {nc} clauses, {time.time() - t0:.0f} s)", flush=True)
            if st == "SAT":
                lo = T
                meilleur = t
            elif st == "UNSAT":
                hi = T - 1
            else:
                print("   inconnu : arrêt"); break
        print(f"arité {n} : plus grande influence uniforme totale = {lo}/{E} = {lo / E:.4f}")
        if meilleur:
            print(rapport(meilleur, n, "   témoin :"))
