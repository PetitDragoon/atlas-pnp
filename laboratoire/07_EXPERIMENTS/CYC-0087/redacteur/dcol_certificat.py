"""CYC-0087, rédacteur : certificats rationnels explicites de l'étape « colonne » et composition globale.

Système local : z et la colonne 0 (niveaux 0..r), seule arête z-(0,r), plus le polynôme K (degré 2).
Étiquettes locales : niveau i -> sommet i, z -> sommet r+1.

1. extraction : certificat explicite de 1 dans I_4(P_loc U {K}) pour r = 1, 2 (D_col = 4), et de
   K^2 - 9 dans I_4(P_loc) ; le degré 3 échoue (rang).  Chaque certificat est vérifié par
   développement complet sur Q, axiomes (B) compris (aucune réduction multilinéaire implicite).
2. borne générale D_col(r) <= r + 4 : certificat construit par la preuve du théorème 2 (c) et vérifié.
3. composition : on remplace K par K_0 = 1/2 sum_m (-1)^m (K_m + K_{m+1}) (colonne_k.py) et on vérifie,
   par développement complet dans Q[x], une réfutation de G_{k,r} de degré 5 (r <= 2) et de degré r + 5.
Usage : python3 -B dcol_certificat.py
"""
import sys
import time
import itertools
from fractions import Fraction
from outils import var, mono, padd, pmul, pscal, deg, ax_S, ax_A, ax_U, ax_B, Graphe
from colonne_k import K_de, certificat_K0


# ---------------------------------------------------------------- termes généraux
# terme = (c, m, ax) ; m = liste de (sommet, couleur) ; ax = ('S',u) | ('A',u,v,a) | ('U',u,a,b) | ('B',u,a) | ('X',i)
def poly_ax(ax, extras):
    t = ax[0]
    if t == 'S':
        return ax_S(ax[1])
    if t == 'A':
        return ax_A(ax[1], ax[2], ax[3])
    if t == 'U':
        return ax_U(ax[1], ax[2], ax[3])
    if t == 'B':
        return ax_B(ax[1], ax[2])
    return extras[ax[1]]


def poly_t(t, extras):
    c, m, ax = t
    p = {tuple(sorted(var(w, col) for (w, col) in m)): c}
    return pmul(p, poly_ax(ax, extras))


def somme(T, extras):
    tot = {}
    for t in T:
        tot = padd(tot, poly_t(t, extras))
    return tot


def deg_t(t, extras):
    return len(t[1]) + deg(poly_ax(t[2], extras))


# ---------------------------------------------------------------- extraction par élimination
def certificat_appartenance(nv, aretes, extras, cible, D):
    """Cherche f = cible dans I_D(S, U, A, B, extras) sur Q. Renvoie la liste de termes ou None."""
    E = {frozenset(e) for e in aretes}

    def propre(alpha):
        vs = [v for v, _ in alpha]
        if len(set(vs)) < len(vs):
            return False
        d = dict(alpha)
        return all(not (frozenset((u, v)) in E and d[u] == d[v]) for u in d for v in d if u < v)

    def pi(poly):
        """Projection sur la base des colorations partielles propres (ML puis on oublie U, A)."""
        out = {}
        for m, c in poly.items():
            al = frozenset((x // 3, x % 3) for x in set(m))
            if len({v for v, _ in al}) < len(al) or not propre(al):
                continue
            out[al] = out.get(al, 0) + c
        return {a: c for a, c in out.items() if c}

    parties = []
    for e in range(D + 1):
        for vs in itertools.combinations(range(nv), e):
            for cs in itertools.product(range(3), repeat=e):
                al = frozenset(zip(vs, cs))
                if propre(al):
                    parties.append(al)
    gens = []   # (alpha, ax)
    for al in parties:
        dom = {v for v, _ in al}
        if len(al) <= D - 1:
            for v in range(nv):
                if v not in dom:
                    gens.append((al, ('S', v)))
        for i, q in enumerate(extras):
            if len(al) + deg(q) <= D:
                gens.append((al, ('X', i)))
    # élimination avec suivi des combinaisons
    ordre = {al: (len(al), sorted(al)) for al in parties}
    piv = {}    # colonne pivot -> (ligne normalisée, combinaison)
    def reduire(row, comb):
        while row:
            c = max(row, key=lambda a: ordre[a])
            if c not in piv:
                return row, comb, c
            prow, pcomb = piv[c]
            f = row[c]
            for cc, x in prow.items():
                y = row.get(cc, 0) - f * x
                if y:
                    row[cc] = y
                else:
                    row.pop(cc, None)
            for g, x in pcomb.items():
                y = comb.get(g, 0) - f * x
                if y:
                    comb[g] = y
                else:
                    comb.pop(g, None)
        return row, comb, None
    for gi, (al, ax) in enumerate(gens):
        p = {tuple(sorted(var(v, c) for v, c in al)): Fraction(1)}
        row = pi(pmul(p, poly_ax(ax, extras)))
        row, comb, c = reduire(row, {gi: Fraction(1)})
        if c is not None:
            f = row[c]
            piv[c] = ({cc: x / f for cc, x in row.items()}, {g: x / f for g, x in comb.items()})
    cib = {a: Fraction(x) for a, x in pi(cible).items()}
    row, comb, c = reduire(cib, {})
    if row:
        return None
    # cible = - sum comb[g] * gen[g]  (modulo U, A, B)
    T = []
    for g, x in comb.items():
        al, ax = gens[g]
        T.append((-x, sorted(al), ax))
    return completer(T, extras, cible, E)


def completer(T, extras, cible, E):
    """Ajoute les termes (B), (U), (A) qui manquent pour une identité exacte dans Q[x]."""
    R = padd(somme(T, extras), cible, -1)
    corr = []
    # passe 1 : réduction multilinéaire explicite (axiomes B), des plus hauts degrés vers les plus bas
    pile = dict(R)
    multi = {}
    while pile:
        m = max(pile, key=len)
        c = pile.pop(m)
        if not c:
            continue
        rep = next((x for x in set(m) if m.count(x) >= 2), None)
        if rep is None:
            multi[m] = multi.get(m, 0) + c
            continue
        reste = list(m)
        reste.remove(rep)
        reste.remove(rep)
        corr.append((c, [(x // 3, x % 3) for x in reste], ('B', rep // 3, rep % 3)))
        mm = tuple(sorted(reste + [rep]))
        pile[mm] = pile.get(mm, 0) + c
    # passe 2 : chaque monôme multilinéaire restant doit être un multiple de (U) ou de (A)
    for m, c in multi.items():
        if not c:
            continue
        vs = [(x // 3, x % 3) for x in m]
        trouve = None
        for (v1, a1), (v2, a2) in itertools.combinations(vs, 2):
            if v1 == v2:
                trouve = ('U', v1, min(a1, a2), max(a1, a2)), [(v1, a1), (v2, a2)]
                break
            if a1 == a2 and frozenset((v1, v2)) in E:
                trouve = ('A', v1, v2, a1), [(v1, a1), (v2, a2)]
                break
        assert trouve is not None, ("monôme résiduel propre", m)
        ax, paire = trouve
        reste = [x for x in vs]
        for p in paire:
            reste.remove(p)
        corr.append((c, reste, ax))
    return T + [(-c, m, ax) for (c, m, ax) in corr]


def verifier(T, extras, cible, D, E):
    okid = somme(T, extras) == {m: c for m, c in cible.items() if c}
    okd = all(deg_t(t, extras) <= D for t in T)
    okA = all(frozenset((t[2][1], t[2][2])) in E for t in T if t[2][0] == 'A')
    return okid, okd, okA


# ---------------------------------------------------------------- objets locaux
def K_local(r):
    G = Graphe(3, r)
    K = K_de(G, 0)
    loc = {G.som(0, i): i for i in range(r + 1)}
    loc[G.z] = r + 1
    return {tuple(sorted(3 * loc[x // 3] + x % 3 for x in m)): c for m, c in K.items()}


def certificat_general(r):
    """Certificat de 1 dans I_{r+4}(P_loc U {K}) construit par la preuve (théorème 2 (c))."""
    nv = r + 2
    zz = r + 1
    K = K_local(r)
    T = []
    # 1 = prod X - sum_j (prod_{i<j} X_i) S_j
    for j in range(nv):
        for cs in itertools.product(range(3), repeat=j):
            T.append((Fraction(-1), list(zip(range(j), cs)), ('S', j)))
    # prod X = sum_c x_c
    for cs in itertools.product(range(3), repeat=nv):
        xc = list(zip(range(nv), cs))
        if cs[zz] == cs[r]:
            reste = [p for p in xc if p[0] not in (zz, r)]
            T.append((Fraction(1), reste, ('A', zz, r, cs[r])))
            continue
        val = sum(c for m, c in K.items() if all((x // 3, x % 3) in xc for x in m))
        assert val != 0
        # x_c = (1/val) x_c K - (1/val)(x_c K - val x_c)
        T.append((Fraction(1, val), xc, ('X', 0)))
        # - (1/val) (x_c K - val x_c) : réduit par U et B, terme à terme
        for m, c in K.items():
            (u, a), (v, b) = [(x // 3, x % 3) for x in m]
            f = Fraction(-c, val)
            if a != cs[u]:
                reste = [p for p in xc if p != (u, cs[u])] + [(v, b)]
                T.append((f, reste, ('U', u, min(a, cs[u]), max(a, cs[u]))))
            elif b != cs[v]:
                reste = [p for p in xc if p != (v, cs[v])] + [(u, a)]
                T.append((f, reste, ('U', v, min(b, cs[v]), max(b, cs[v]))))
            else:
                # x_c x_{u,a} x_{v,b} - x_c = (x_c/x_{u,a}) x_{v,b} B(u,a) + (x_c/x_{v,b}) B(v,b)
                T.append((f, [p for p in xc if p != (u, a)] + [(v, b)], ('B', u, a)))
                T.append((f, [p for p in xc if p != (v, b)], ('B', v, b)))
    return T


# ---------------------------------------------------------------- composition globale
def composer(G, Tloc, Kloc_extras):
    """Transporte un certificat local (étiquettes locales) sur G et remplace K par K_0."""
    r = G.r
    glob = {i: G.som(0, i) for i in range(r + 1)}
    glob[r + 1] = G.z
    K0 = certificat_K0(G)   # termes au format Lean (c, m, (etiq, u, v, a, b))
    lean2ax = lambda e, u, v, a, b: [('S', u), ('A', u, v, a), ('U', u, a, b), ('B', u, a)][e]
    T = []
    for (c, m, ax) in Tloc:
        mg = [(glob[w], col) for (w, col) in m]
        if ax[0] == 'X':
            for (c2, m2, e) in K0:
                T.append((c * c2, mg + list(m2), lean2ax(*e)))
        else:
            if ax[0] == 'S':
                axg = ('S', glob[ax[1]])
            elif ax[0] == 'A':
                axg = ('A', glob[ax[1]], glob[ax[2]], ax[3])
            else:
                axg = (ax[0], glob[ax[1]], ax[2], ax[3]) if ax[0] == 'U' else ('B', glob[ax[1]], ax[2])
            T.append((c, mg, axg))
    return T


def main():
    tout = True
    t0 = time.time()
    print("== 1. extraction des certificats locaux (Q exact)")
    certs = {}
    for r in (1, 2):
        nv, zz = r + 2, r + 1
        aretes = [(zz, r)]
        E = {frozenset(e) for e in aretes}
        K = K_local(r)
        d3 = certificat_appartenance(nv, aretes, [K], {(): 1}, 3)
        T = certificat_appartenance(nv, aretes, [K], {(): 1}, 4)
        okid, okd, okA = verifier(T, [K], {(): 1}, 4, E)
        print(f"r={r} : degré 3 -> {'réfutation' if d3 else 'aucune réfutation'} ; degré 4 -> certificat de "
              f"{len(T)} termes ; identité exacte {okid}, degré <= 4 {okd}, arêtes {okA}")
        tout &= (d3 is None) and okid and okd and okA
        K2m9 = padd(pmul(K, K), {(): -9})
        T2 = certificat_appartenance(nv, aretes, [], K2m9, 4)
        if T2 is None:
            print(f"r={r} : K^2 - 9 n'est pas dans I_4(P_loc)")
        else:
            ok = verifier(T2, [], K2m9, 4, E)
            ent = all(Fraction(c).denominator == 1 for c, _, _ in T2)
            print(f"r={r} : K^2 - 9 dans I_4(P_loc) : certificat de {len(T2)} termes, vérifié {ok}, "
                  f"coefficients entiers {ent} (max |c| = {max(abs(c) for c, _, _ in T2)})")
            with open(f"sorties/certificat_K2moins9_r{r}.txt", "w") as f:
                f.write(f"# r={r} : K^2 - 9 = somme des termes (entiers), étiquettes locales comme certificat_dcol\n")
                for t in T2:
                    f.write(f"{t[0]}\t{t[1]}\t{t[2]}\n")
            tout &= all(ok)
            # forme lisible : 1 = (1/9) K.K - (1/9)(K^2 - 9)
            T3 = [(Fraction(1, 9) * c, [(x // 3, x % 3) for x in m], ('X', 0)) for m, c in K.items()]
            T3 += [(-Fraction(1, 9) * c, mm, ax) for (c, mm, ax) in T2]
            ok3 = verifier(T3, [K], {(): 1}, 4, E)
            print(f"r={r} : 1 = (1/9) K.K - (1/9)(K^2-9) : {len(T3)} termes, vérifié {ok3}")
            tout &= all(ok3)
            T = T3
        certs[r] = T
        with open(f"sorties/certificat_dcol_r{r}.txt", "w") as f:
            f.write(f"# r={r} : niveaux 0..{r} = sommets 0..{r}, z = sommet {zz}, couleurs 0,1,2 ; "
                    f"terme = (coefficient, monôme [(sommet, couleur)], axiome) ; ('X',0) = K\n")
            f.write(f"# K = {sorted(K.items())}\n")
            for t in T:
                f.write(f"{t[0]}\t{t[1]}\t{t[2]}\n")
    print(f"[{time.time() - t0:.1f} s]")

    print("== 2. borne générale D_col(r) <= r + 4 (certificat de la preuve)")
    gen = {}
    for r in range(1, 5):
        K = K_local(r)
        T = certificat_general(r)
        E = {frozenset((r + 1, r))}
        ok = verifier(T, [K], {(): 1}, r + 4, E)
        print(f"r={r} : {len(T)} termes, identité exacte / degré <= {r + 4} / arêtes : {ok}", flush=True)
        tout &= all(ok)
        gen[r] = T
    print(f"[{time.time() - t0:.1f} s]")

    print("== 3. composition globale, vérifiée par développement complet dans Q[x]")
    cas = [((k, r), certs[r], 5) for (k, r) in ((1, 1), (2, 1), (3, 1), (5, 1), (1, 2), (2, 2), (3, 2), (4, 2))]
    cas += [((k, r), gen[r], r + 5) for (k, r) in ((2, 1), (3, 2), (2, 3), (4, 3), (3, 4))]
    for (k, r), Tloc, D in cas:
        t1 = time.time()
        G = Graphe(2 * k + 1, r)
        T = composer(G, Tloc, None)
        tot = somme(T, [])
        okid = tot == {(): 1}
        okd = max(deg_t(t, []) for t in T) <= D
        okA = all(G.adj(t[2][1], t[2][2]) for t in T if t[2][0] == 'A')
        tout &= okid and okd and okA
        print(f"G_({k},{r}) : réfutation sur Q de degré <= {D} : {len(T)} termes ; somme = 1 : {okid} ; "
              f"degré {max(deg_t(t, []) for t in T)} ; arêtes {okA}  [{time.time() - t1:.1f} s]", flush=True)
    print("TOUT VRAI" if tout else "ÉCHEC", f"[{time.time() - t0:.1f} s]")


if __name__ == "__main__":
    main()
