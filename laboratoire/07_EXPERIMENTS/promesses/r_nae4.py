"""Polymorphismes du couple à promesse (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}.

Une fonction f : {0,1}^n -> {0,1} est un polymorphisme si, pour toute matrice n × 4 dont les lignes sont
des mots de R, les quatre colonnes ne reçoivent pas toutes la même valeur. Les colonnes sont quatre
ensembles de coordonnées (S1, S2, S3, S4) : S1, S2 et S3 ∪ S4 sont deux à deux disjoints et couvrent tout.
Un point de {0,1}^n est codé par l'entier dont le bit i est la coordonnée i ; f par sa table de vérité.

    python3 -B laboratoire/07_EXPERIMENTS/promesses/r_nae4.py
"""
import itertools, sys

R = [(0, 0, 0, 1), (0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 1)]


def couvertures(n):
    """Quadruplets de points (colonnes) obtenus en choisissant une ligne de R par coordonnée, sans doublon."""
    vus = set()
    for lignes in itertools.product(R, repeat=n):
        q = tuple(sum(lignes[i][j] << i for i in range(n)) for j in range(4))
        vus.add(frozenset(q))
    return [sorted(q) for q in vus]


def polymorphismes(n, normalises=True, plafond=5_000_000, contraintes=()):
    """Tables de vérité (entiers de 2^n bits). normalises : f(0…0) = 0, l'autre moitié s'obtient par négation.
    contraintes : clauses supplémentaires [(point, valeur exigée), ...] dont au moins un littéral doit être vrai."""
    N = 1 << n; par_fin = [[] for _ in range(N)]
    for q in couvertures(n): par_fin[q[-1]].append(q)
    extra = [[] for _ in range(N)]
    for cl in contraintes:
        extra[max(p for p, _ in cl)].append(cl)
    sols = []; val = [0] * N
    def rec(p):
        if len(sols) >= plafond: return
        if p == N: sols.append(sum(b << i for i, b in enumerate(val))); return
        for b in ((0,) if (p == 0 and normalises) else (0, 1)):
            val[p] = b
            if all(any(val[x] != b for x in q) for q in par_fin[p]) and all(any(val[x] == v for x, v in cl) for cl in extra[p]):
                rec(p + 1)
    sys.setrecursionlimit(10000); rec(0)
    return sols


def resoudre(nv, clauses, combien=1):
    """Petit DPLL avec propagation unitaire. Clause : liste de littéraux (variable, valeur) dont un au moins doit
    être vrai. Renvoie jusqu'à `combien` affectations complètes (listes de 0/1)."""
    clauses = [list(dict.fromkeys(c)) for c in clauses]
    clauses = [c for c in clauses if not any((v, 1 - b) in c for v, b in c)]
    occ = [[] for _ in range(nv)]
    for k, c in enumerate(clauses):
        for v, _ in c: occ[v].append(k)
    val = [-1] * nv; vrais = [0] * len(clauses); faux = [0] * len(clauses); sols = []
    ordre = sorted(range(nv), key=lambda v: -len(occ[v]))
    def poser(v, b, piste):
        """Affecte et propage. Renvoie False en cas de conflit ; `piste` reçoit les variables affectées."""
        file = [(v, b)]
        while file:
            v, b = file.pop()
            if val[v] != -1:
                if val[v] != b: return False
                continue
            val[v] = b; piste.append(v); conflit = False
            for k in occ[v]:                      # tous les compteurs sont mis à jour, même après un conflit
                c = clauses[k]
                if (v, b) in c: vrais[k] += 1
                else:
                    faux[k] += 1
                    if not vrais[k]:
                        if faux[k] == len(c): conflit = True
                        elif faux[k] == len(c) - 1:
                            for w, bw in c:
                                if val[w] == -1: file.append((w, bw)); break
            if conflit: return False
        return True
    def defaire(piste):
        for v in reversed(piste):
            b = val[v]
            for k in occ[v]:
                if (v, b) in clauses[k]: vrais[k] -= 1
                else: faux[k] -= 1
            val[v] = -1
    def rec():
        if len(sols) >= combien: return
        v = next((x for x in ordre if val[x] == -1), None)
        if v is None: sols.append(val[:]); return
        for b in (0, 1):
            piste = []
            if poser(v, b, piste): rec()
            defaire(piste)
            if len(sols) >= combien: return
    sys.setrecursionlimit(100000); depart = []
    for c in clauses:
        if len(c) == 1 and not poser(c[0][0], c[0][1], depart): return []
    rec()
    return sols


def clauses_polymorphisme(n):
    """Clauses « pas tous égaux » sur les quadruplets, plus f(0…0) = 0."""
    cl = [[(0, 0)]]
    for q in couvertures(n):
        cl.append([(p, 1) for p in q]); cl.append([(p, 0) for p in q])
    return cl


def clauses_sans_fixation(n, t):
    """Aucun sous-cube de codimension t n'est constant : aucune affectation de t entrées ne force la sortie."""
    N = 1 << n; res = []
    for S in itertools.combinations(range(n), t):
        m = sum(1 << i for i in S)
        for vals in itertools.product((0, 1), repeat=t):
            v = sum(b << i for i, b in zip(S, vals)); pts = [p for p in range(N) if p & m == v]
            res.append([(p, 0) for p in pts]); res.append([(p, 1) for p in pts])
    return res


def est_polymorphisme(t, n):
    return all(len({t >> x & 1 for x in q}) == 2 for q in couvertures(n))


def table_de(fonction, n):
    return sum(int(bool(fonction(tuple(p >> i & 1 for i in range(n))))) << p for p in range(1 << n))


def dominantes(t, n):
    """Coordonnées i telles que x_i = 1 force f = 1."""
    return [i for i in range(n) if all(t >> p & 1 for p in range(1 << n) if p >> i & 1)]


def essentielles(t, n):
    return [i for i in range(n) if any((t >> p & 1) != (t >> (p ^ (1 << i)) & 1) for p in range(1 << n))]


def plus_petit_zero(t, n):
    """Plus petit ensemble T tel que x_T = 0 force f = 0 (f ≤ OU des coordonnées de T)."""
    for taille in range(n + 1):
        for T in itertools.combinations(range(n), taille):
            m = sum(1 << i for i in T)
            if all(not (t >> p & 1) for p in range(1 << n) if not p & m): return T


def forme_dcg(t, n):
    """f = d ∨ (c ∧ g) pour un couple (c, d) ? Renvoie les couples possibles ; c = None si f est la projection sur d."""
    res = []
    for d in dominantes(t, n):
        reste = [p for p in range(1 << n) if not p >> d & 1]
        if all(not (t >> p & 1) for p in reste): res.append((None, d)); continue
        for c in range(n):
            if c != d and all(not (t >> p & 1) for p in reste if not p >> c & 1): res.append((c, d))
    return res


def symetrique_par_blocs(m):
    """Existe-t-il un polymorphisme d'arité 2m + 1 symétrique dans deux blocs de tailles m et m + 1 ?
    f(x, y) = h(|x|, |y|). Recherche exhaustive par retour arrière sur les (m + 1)(m + 2) cases de h."""
    cases = [(u, v) for u in range(m + 1) for v in range(m + 2)]; rang = {c: i for i, c in enumerate(cases)}
    quads = set()
    # une coordonnée du bloc reçoit une ligne de R : compter, par bloc, combien de coordonnées prennent chaque ligne
    def repartitions(taille):
        for comp in itertools.product(range(taille + 1), repeat=5):
            if sum(comp) == taille: yield comp
    for a in repartitions(m):
        for b in repartitions(m + 1):
            poids = lambda comp: [sum(comp[k] * R[k][j] for k in range(5)) for j in range(4)]
            pa, pb = poids(a), poids(b); quads.add(frozenset(rang[(pa[j], pb[j])] for j in range(4)))
    quads = [sorted(q) for q in quads]; par_fin = [[] for _ in cases]
    for q in quads: par_fin[q[-1]].append(q)
    val = [0] * len(cases)
    def rec(i):
        if i == len(cases): return True
        for b in ((0,) if i == 0 else (0, 1)):
            val[i] = b
            if all(any(val[x] != b for x in q) for q in par_fin[i]) and rec(i + 1): return True
        return False
    return rec(0)


def resume(n):
    sols = polymorphismes(n); stats = {"dominée par aucune coordonnée": 0, "forme d ∨ (c ∧ g)": 0, "autre, avec coordonnée dominante": 0}
    nb_dom = {}; zeros = {}; exemples = []
    for t in sols:
        D = dominantes(t, n); nb_dom[len(D)] = nb_dom.get(len(D), 0) + 1
        z = len(plus_petit_zero(t, n)); zeros[z] = zeros.get(z, 0) + 1
        if not D: stats["dominée par aucune coordonnée"] += 1; exemples.append(t)
        elif forme_dcg(t, n): stats["forme d ∨ (c ∧ g)"] += 1
        else: stats["autre, avec coordonnée dominante"] += 1; exemples.append(t)
    print(f"arité {n} : {len(couvertures(n))} quadruplets, {len(sols)} polymorphismes avec f(0…0) = 0 (autant par négation)")
    print(f"   coordonnées dominantes : {dict(sorted(nb_dom.items()))} · plus petit ensemble dont l'annulation force 0 : {dict(sorted(zeros.items()))}")
    print(f"   {stats}", flush=True)
    return sols, exemples


def negation_de_H(n):
    """Aucun couple i ≤ j tel que x_i = x_j = 1 force f = 1 : pour chaque couple, un point faux le contient."""
    N = 1 << n
    return [[(p, 0) for p in range(N) if p >> i & 1 and p >> j & 1] for i, j in itertools.combinations_with_replacement(range(n), 2)]


def negation_dominante(n):
    return [[(p, 0) for p in range(1 << n) if p >> i & 1] for i in range(n)]


def negation_un_un_ou_un_zero(n):
    N = 1 << n
    return negation_dominante(n) + [[(p, 0) for p in range(N) if p >> i & 1 and not p >> j & 1] for i, j in itertools.permutations(range(n), 2)]


def negation_deux_zeros(n):
    N = 1 << n
    return [[(p, 1) for p in range(N) if not p >> i & 1 and not p >> j & 1] for i, j in itertools.combinations(range(n), 2)]


def temoin(n, extra, base=None):
    """Un polymorphisme normalisé d'arité n satisfaisant les clauses supplémentaires, ou None."""
    s = resoudre(1 << n, (base or clauses_polymorphisme(n)) + extra, combien=1)
    if not s: return None
    t = sum(b << i for i, b in enumerate(s[0])); assert est_polymorphisme(t, n)
    return t


if __name__ == "__main__":
    import time
    maxi = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for n in (1, 2, 3, 4): resume(n)
    sols5 = polymorphismes(5); print(f"arité 5 : {len(sols5)} polymorphismes normalisés")
    for n in (4, 5):
        d = resoudre(1 << n, clauses_polymorphisme(n), combien=10 ** 6)
        print(f"contrôle du solveur, arité {n} : {len(d)} solutions, toutes valides : {all(est_polymorphisme(sum(b << i for i, b in enumerate(x)), n) for x in d)}")
    for m in (1, 2, 3, 4): print(f"symétrie par blocs ({m}, {m + 1}) : {symetrique_par_blocs(m)}", flush=True)
    for r in (1, 2, 3, 4):
        par = table_de(lambda x: x[-1] or (x[-2] and sum(x[:-2]) % 2), r + 2)
        print(f"d ∨ (c ∧ parité de {r} variables) : polymorphisme {est_polymorphisme(par, r + 2)}, arguments essentiels {len(essentielles(par, r + 2))}")
    h = table_de(lambda x: x[0] + x[1] + x[2] > x[3], 4); deux5 = table_de(lambda x: sum(x) >= 2, 5); deux6 = table_de(lambda x: sum(x) >= 2, 6)
    print(f"h = [a + b + c > t] : polymorphisme {est_polymorphisme(h, 4)}, coordonnées dominantes {dominantes(h, 4)}")
    print(f"au moins deux parmi cinq : polymorphisme {est_polymorphisme(deux5, 5)} ; parmi six : {est_polymorphisme(deux6, 6)}")
    print("Recherche de contre-exemples (« aucun » = la propriété vaut pour tous les polymorphismes normalisés de cette arité)")
    for n in range(4, maxi + 1):
        t0 = time.time(); base = clauses_polymorphisme(n); res = []
        for nom, extra in (("H : deux uns forcent 1", negation_de_H(n)), ("coordonnée dominante", negation_dominante(n)),
                           ("un 1, ou un 1 et un 0, force 1", negation_un_un_ou_un_zero(n)), ("deux zéros forcent 0", negation_deux_zeros(n)),
                           ("affectation fixante de taille ≤ 2", clauses_sans_fixation(n, 2)),
                           ("au plus trois singletons vrais", [[(1 << i, 1)] for i in range(4)])):
            if n == 9 and nom not in ("H : deux uns forcent 1", "au plus trois singletons vrais"): continue
            res.append(f"{nom} : {'CONTRE-EXEMPLE' if temoin(n, extra, base) is not None else 'aucun'}")
        print(f"arité {n} ({len(base)} clauses, {time.time() - t0:.0f} s) · " + " · ".join(res), flush=True)
