# CYC-0091 explorateur C : degre Nullstellensatz de la 3-coloration de G_{k,r} sur F_p.
#
# Reduction exacte (ecrite dans le rapport) : on elimine x_{v,3} = 1 - y_{v,1} - y_{v,2}
# grace a (S) ; on travaille dans R = F[y]/(y^2-y, y_{v1}y_{v2}, y_{u,a}y_{v,a} (uv arete)),
# quotient par un ideal monomial dont la base est formee des 2-colorations partielles propres.
# Les seuls generateurs restants sont m * E_uv, E_uv = (1-y_u1-y_u2)(1-y_v1-y_v2), avec m
# monome propre evitant u et v, deg m <= d-2. Refutation de degre d <=> 1 dans leur F_p-span.
# Symetrie : groupe H (rotations d'ordre premier a p, reflexion, echange 1<->2) ; on moyenne
# (|H| inversible mod p), ce qui ramene a des orbites de monomes et de generateurs.
# Elimination : reduction par termes de tete (degre decroissant) ; refutation <=> une ligne
# se reduit a une constante non nulle.
import itertools, sys, time

def graphe(k, r):
    n = 2 * k + 1
    V = n * (r + 1) + 1
    z = V - 1
    idx = lambda v, i: i * n + (v % n)
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset((idx(v, 0), idx(w, 0))))
        for i in range(r):
            E.add(frozenset((idx(v, i), idx(w, i + 1))))
            E.add(frozenset((idx(w, i), idx(v, i + 1))))
        E.add(frozenset((idx(v, r), z)))
    E = [tuple(sorted(e)) for e in E]
    return V, E, idx, z

def groupe(k, r, p, sym=True):
    """permutations des sommets (listes) ; on compose ensuite avec l'echange de couleurs."""
    n = 2 * k + 1
    V, E, idx, z = graphe(k, r)
    t = 1
    m = n
    while m % p == 0:
        m //= p; t *= p
    perms = []
    if not sym:
        return [list(range(V))], False
    for a in range(0, n, t):
        for s in (1, -1):
            pv = [0] * V
            for i in range(r + 1):
                for v in range(n):
                    pv[idx(v, i)] = idx(s * v + a, i)
            pv[z] = z
            perms.append(pv)
    return perms, True

def resoudre(k, r, p, d, sym=True, fenetres=None, verbose=False, limite_temps=None):
    V, E, idx, z = graphe(k, r)
    adj = [set() for _ in range(V)]
    for u, v in E:
        adj[u].add(v); adj[v].add(u)
    perms, swap = groupe(k, r, p, sym)
    # permutations sur les litteraux 2*v + c (c in {0,1})
    lits = []
    for pv in perms:
        lits.append([2 * pv[x >> 1] + (x & 1) for x in range(2 * V)])
        if swap:
            lits.append([2 * pv[x >> 1] + (1 - (x & 1)) for x in range(2 * V)])
    G = len(lits)
    col_id = {(): 0}
    col_deg = [0]
    def canon(mon):
        best = None
        for L in lits:
            t = tuple(sorted(L[x] for x in mon))
            if best is None or t < best:
                best = t
        return best
    canon_cache = {}
    def colonne(mon):
        c = canon_cache.get(mon)
        if c is None:
            key = canon(mon) if G > 1 else mon
            c = col_id.get(key)
            if c is None:
                c = len(col_deg); col_id[key] = c; col_deg.append(len(mon))
            canon_cache[mon] = c
        return c
    def propre(mon_set_vertices_colors, v, c):
        # v colore c (0/1) compatible avec le monome ?
        for (w, cw) in mon_set_vertices_colors:
            if w == v: return False
            if cw == c and w in adj[v]: return False
        return True
    # enumeration des generateurs
    if fenetres is None:
        fenetres = [list(range(V))]
    gen_vus = set()
    pivots = {}  # colonne de tete -> ligne (dict)
    def ordre(c):
        return (col_deg[c], c)
    t0 = time.time()
    nlignes = 0
    trouve = False
    for W in fenetres:
        Wset = set(W)
        for (u, v) in E:
            if u not in Wset or v not in Wset: continue
            autres = [x for x in W if x != u and x != v]
            for taille in range(0, d - 1):
                for S in itertools.combinations(autres, taille):
                    for cols in itertools.product((0, 1), repeat=taille):
                        mon = list(zip(S, cols))
                        ok = True
                        for a in range(taille):
                            for b in range(a + 1, taille):
                                if cols[a] == cols[b] and S[b] in adj[S[a]]:
                                    ok = False; break
                            if not ok: break
                        if not ok: continue
                        base = tuple(sorted(2 * w + c for (w, c) in mon))
                        if G > 1:
                            gk = min((tuple(sorted((L[2*u] >> 1, L[2*v] >> 1))),
                                      tuple(sorted(L[x] for x in base))) for L in lits)
                        else:
                            gk = ((u, v), base)
                        if gk in gen_vus: continue
                        gen_vus.add(gk)
                        row = {}
                        for a in (None, 0, 1):
                            if a is not None and not propre(mon, u, a): continue
                            for b in (None, 0, 1):
                                if b is not None and not propre(mon, v, b): continue
                                if a is not None and b is not None and a == b: continue
                                lit = list(base)
                                sg = 1
                                if a is not None: lit.append(2 * u + a); sg = -sg
                                if b is not None: lit.append(2 * v + b); sg = -sg
                                c = colonne(tuple(sorted(lit)))
                                row[c] = (row.get(c, 0) + sg) % p
                        row = {c: x for c, x in row.items() if x}
                        # reduction par tete
                        while row:
                            lead = max(row, key=ordre)
                            pr = pivots.get(lead)
                            if pr is None:
                                break
                            f = row[lead] * pow(pr[lead], p - 2, p) % p
                            for c, x in pr.items():
                                y = (row.get(c, 0) - f * x) % p
                                if y: row[c] = y
                                else: row.pop(c, None)
                        nlignes += 1
                        if row:
                            lead = max(row, key=ordre)
                            pivots[lead] = row
                            if lead == 0:
                                trouve = True
                                break
                        if limite_temps and time.time() - t0 > limite_temps:
                            raise TimeoutError
                    if trouve: break
                if trouve: break
            if trouve: break
        if trouve: break
    info = dict(lignes=nlignes, colonnes=len(col_deg), rang=len(pivots),
                temps=round(time.time() - t0, 2), groupe=G)
    return trouve, info

if __name__ == '__main__':
    k, r, p, d = map(int, sys.argv[1:5])
    sym = '--nosym' not in sys.argv
    ok, info = resoudre(k, r, p, d, sym=sym)
    print(f"G_{{{k},{r}}} p={p} d={d} refutation={'OUI' if ok else 'non'} {info}")
