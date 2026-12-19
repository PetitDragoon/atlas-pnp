"""CYC-0087, auditeur : contrôles indépendants (bibliothèque standard, code écrit à neuf).

1. Codage des arêtes : la condition d'adjacence de la cible Lean (étiquette 1), recopiée
   littéralement, définit exactement M_r(C_{2k+1}) de l'énoncé (sommets (v, i) -> i(2k+1) + v,
   z -> (r+1)(2k+1)), pour 1 <= k, r <= 6.
2. Certificat exporté par le rédacteur (G_{2,1}, 575 termes) : relu ligne à ligne, conditions de
   la cible recodées ici, développement exact avec mes propres polynômes, égalité à 2T(C0) - n
   et réduction modulo 2 égale à 1.
3. Monotonie par homomorphisme : (a) C_{2k+1} -> C_{2k'+1} (k >= k') induit G_{k,r} -> G_{k',r} ;
   (b) repli de deux niveaux G_{k,r} -> G_{k,r-2} (r >= 3) ; vérifiés comme homomorphismes ;
   le certificat de degré 3 (généré par redacteur/certificat_lean.py, importé en lecture seule)
   est poussé par (b) et reste une réfutation valide modulo 2 au codage de la cible ;
   (c) recherche exhaustive d'un homomorphisme G_{k,r} -> G_{k,r-1} sur de petits cas.
4. Degré NS exact, par un solveur écrit ici (colorations partielles, élimination exacte) :
   G_{1,1} sur Q (fractions), F_2 et F_3 ; G_{2,1} sur F_2 et Q au degré 4 si le temps le permet.
Usage : python3 -B audit_cyc87.py
"""
import ast
import itertools
import os
import sys
import time
from fractions import Fraction

ICI = os.path.dirname(os.path.abspath(__file__))
RED = os.path.join(ICI, "..", "redacteur")


# ---------------------------------------------------------------- graphes
def mycielski_cycle(k, r):
    """Arêtes de M_r(C_{2k+1}) d'après l'énoncé, sur des sommets symboliques."""
    n = 2 * k + 1
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset({(v, 0), (w, 0)}))
        for i in range(r):
            E.add(frozenset({(v, i), (w, i + 1)}))
            E.add(frozenset({(w, i), (v, i + 1)}))
        E.add(frozenset({"z", (v, r)}))
    V = [(v, i) for i in range(r + 1) for v in range(n)] + ["z"]
    return V, E


def code(k, r, s):
    n = 2 * k + 1
    return (r + 1) * n if s == "z" else s[1] * n + s[0]


def adj_cible(k, r, u, v):
    """Condition de la cible pour l'étiquette 1 (sans la borne v < N, testée à part)."""
    n = 2 * k + 1
    Z = (r + 1) * n
    return ((u < Z and v < Z and
             (v % n == (u % n + 1) % n or u % n == (v % n + 1) % n) and
             ((u // n == 0 and v // n == 0) or u // n + 1 == v // n or v // n + 1 == u // n))
            or (u == Z and v < Z and v // n == r)
            or (v == Z and u < Z and u // n == r))


def controle_codage(kmax=6, rmax=6):
    ok = True
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            V, E = mycielski_cycle(k, r)
            N = (r + 1) * (2 * k + 1) + 1
            codes = {code(k, r, s) for s in V}
            ok &= codes == set(range(N))
            Ec = {frozenset({code(k, r, a) for a in e}) for e in E}
            ok &= all(len(e) == 2 for e in Ec)
            ok &= len(Ec) == (2 * k + 1) * (2 * r + 2)
            # paires ordonnées acceptées par la cible, y compris hors des sommets (jusqu'à N + 5)
            acc = set()
            for u in range(N + 5):
                for v in range(N + 5):
                    if adj_cible(k, r, u, v):
                        ok &= u < N and v < N and u != v
                        acc.add(frozenset({u, v}))
                        ok &= adj_cible(k, r, v, u)  # symétrie
            ok &= acc == Ec
    return ok


# ---------------------------------------------------------------- polynômes
def padd(p, q, c=1):
    r = dict(p)
    for m, x in q.items():
        y = r.get(m, 0) + c * x
        if y:
            r[m] = y
        else:
            r.pop(m, None)
    return r


def pmul(p, q):
    r = {}
    for m1, a in p.items():
        for m2, b in q.items():
            m = tuple(sorted(m1 + m2))
            y = r.get(m, 0) + a * b
            if y:
                r[m] = y
            else:
                r.pop(m, None)
    return r


def X(u, a):
    return {((u, a % 3),): 1}


def axiome(e, u, v, a, b):
    if e == 0:
        return padd(padd(padd(X(u, 0), X(u, 1)), X(u, 2)), {(): -1})
    if e == 1:
        return pmul(X(u, a), X(v, a))
    if e == 2:
        return pmul(X(u, a), X(u, b))
    return padd(pmul(X(u, a), X(u, a)), X(u, a), -1)


def valide_cible(t, k, r):
    n = 2 * k + 1
    N = (r + 1) * n + 1
    c, m, (e, u, v, a, b) = t
    return (e <= 3 and len(m) + (1 if e == 0 else 2) <= 3 and u < N and
            (e != 1 or (v < N and adj_cible(k, r, u, v))) and
            (e != 2 or a != b) and all(0 <= col < 3 for (_, col) in m))


def evalue(T):
    tot = {}
    for (c, m, ax) in T:
        p = {(): c}
        for (w, col) in m:
            p = pmul(p, X(w, col))
        tot = padd(tot, pmul(p, axiome(*ax)))
    return tot


def membre_droit(k):
    n = 2 * k + 1
    p = {(): -n}
    for v in range(n):
        for a in range(3):
            p = padd(p, pmul(X(v, a), X((v + 1) % n, a + 1)), 2)
    return p


def mod2(p):
    return {m: c % 2 for m, c in p.items() if c % 2}


def controle_certificat_exporte():
    chemin = os.path.join(RED, "sorties", "certificat_lean_k2_r1.txt")
    T = []
    with open(chemin) as f:
        for ligne in f:
            if ligne.startswith("#") or not ligne.strip():
                continue
            T.append(ast.literal_eval(ligne.strip()))
    k, r = 2, 1
    val = all(valide_cible(t, k, r) for t in T)
    etiq = sorted({t[2][0] for t in T})
    tot = evalue(T)
    degmax = max((len(m) for m in tot), default=0)
    ident = tot == membre_droit(k)
    deg_termes = max(len(t[1]) + (1 if t[2][0] == 0 else 2) for t in T)
    return len(T), val, etiq, ident, mod2(tot) == {(): 1}, degmax, deg_termes


# ---------------------------------------------------------------- homomorphismes
def graphe_code(k, r):
    V, E = mycielski_cycle(k, r)
    return {frozenset({code(k, r, a) for a in e}) for e in E}, (r + 1) * (2 * k + 1) + 1


def phi_cycle(k, kp):
    """C_{2k+1} -> C_{2k'+1} : 0..2k' identité, puis va-et-vient sur l'arête (2k', 2k'-1)... """
    n, m = 2 * k + 1, 2 * kp + 1
    f = {}
    for v in range(n):
        if v < m:
            f[v] = v
        else:
            # v - m pair -> 0 ... on alterne entre m-1 et 0 : le pas (m-1) -> 0 est une arête
            f[v] = (m - 1) if (v - m) % 2 == 1 else 0
    return f


def est_hom_cycle(f, n, m):
    return all(((f[(v + 1) % n] - f[v]) % m) in (1, m - 1) for v in range(n))


def hom_k(k, kp, r):
    f = phi_cycle(k, kp)
    n, m = 2 * k + 1, 2 * kp + 1
    h = {}
    for i in range(r + 1):
        for v in range(n):
            h[i * n + v] = i * m + f[v]
    h[(r + 1) * n] = (r + 1) * m
    return h


def hom_repli(k, r):
    """(v, i) -> (v, i) si i <= r-2 ; (v, r-1) -> (v, r-3) ; (v, r) -> (v, r-2) ; z -> z."""
    n = 2 * k + 1
    h = {}
    for i in range(r + 1):
        j = i if i <= r - 2 else (r - 3 if i == r - 1 else r - 2)
        for v in range(n):
            h[i * n + v] = j * n + v
    h[(r + 1) * n] = (r - 1) * n
    return h


def est_hom(h, E_src, E_dst):
    return all(frozenset({h[a] for a in e}) in E_dst and len({h[a] for a in e}) == 2 for e in E_src)


def pousse(T, h):
    out = []
    for (c, m, (e, u, v, a, b)) in T:
        out.append((c, [(h[w], col) for (w, col) in m], (e, h[u], h[v] if e == 1 else v, a, b)))
    return out


def cherche_hom(E_src, Ns, E_dst, Nd, limite=3_000_000):
    """Recherche exhaustive (retour arrière) d'un homomorphisme ; renvoie un témoin ou None."""
    voisins = {u: set() for u in range(Ns)}
    for e in E_src:
        a, b = tuple(e)
        voisins[a].add(b)
        voisins[b].add(a)
    vd = {u: set() for u in range(Nd)}
    for e in E_dst:
        a, b = tuple(e)
        vd[a].add(b)
        vd[b].add(a)
    # ordre : parcours en largeur depuis le sommet de plus haut degré
    debut = max(range(Ns), key=lambda u: len(voisins[u]))
    ordre, vu = [], {debut}
    file = [debut]
    while file:
        u = file.pop(0)
        ordre.append(u)
        for w in sorted(voisins[u]):
            if w not in vu:
                vu.add(w)
                file.append(w)
    h = {}
    noeuds = [0]

    def rec(i):
        if noeuds[0] > limite:
            raise TimeoutError
        if i == len(ordre):
            return True
        u = ordre[i]
        cand = None
        for w in voisins[u]:
            if w in h:
                s = vd[h[w]]
                cand = set(s) if cand is None else cand & s
        if cand is None:
            cand = set(range(Nd))
        for x in sorted(cand):
            noeuds[0] += 1
            h[u] = x
            if rec(i + 1):
                return True
            del h[u]
        return False

    try:
        trouve = rec(0)
    except TimeoutError:
        return "indécidé", noeuds[0]
    return (dict(h) if trouve else None), noeuds[0]


# ---------------------------------------------------------------- solveur NS
def ns_refute(Esym, Vn, d, p):
    """1 est-il dans I_d ? Colorations partielles propres de taille <= d (quotient par B, U, A).
    p = 0 : rationnels exacts (Fraction) ; sinon F_p. Renvoie (réfute ?, nb colonnes, rang)."""
    E = Esym
    voisins = {u: set() for u in range(Vn)}
    for e in E:
        a, b = tuple(e)
        voisins[a].add(b)
        voisins[b].add(a)

    def propre_ajout(mu, v, a):
        return all(not (w in mu and mu[w] == a) for w in voisins[v])

    # énumération des colorations partielles propres de taille <= d-1 (multiplicateurs)
    cols = {}

    def idx(mu_items):
        key = tuple(sorted(mu_items))
        if key not in cols:
            cols[key] = len(cols)
        return cols[key]

    idx(())
    piv = {}
    rang = 0

    def reduire(row):
        while row:
            c = min(row)
            if c not in piv:
                return row
            f = row[c]
            for cc, val in piv[c].items():
                y = row.get(cc, 0) - f * val
                if p:
                    y %= p
                if y:
                    row[cc] = y
                else:
                    row.pop(cc, None)
        return row

    def ajoute(row):
        nonlocal rang
        row = reduire(row)
        if row:
            c = min(row)
            f = row[c]
            inv = (Fraction(1) / f) if not p else pow(f, p - 2, p)
            piv[c] = {cc: (val * inv if not p else (val * inv) % p) for cc, val in row.items()}
            rang += 1

    def partielles(taille):
        for S in itertools.combinations(range(Vn), taille):
            for cs in itertools.product(range(3), repeat=taille):
                mu = dict(zip(S, cs))
                if all(not (b in mu and mu[b] == mu[a]) for a in S for b in voisins[a]):
                    yield mu

    for t in range(0, d):
        for mu in partielles(t):
            base = tuple(sorted(mu.items()))
            for v in range(Vn):
                if v in mu:
                    continue
                row = {idx(base): (-1 if not p else p - 1)}
                for a in range(3):
                    if propre_ajout(mu, v, a):
                        c = idx(base + ((v, a),))
                        row[c] = row.get(c, 0) + 1
                row = {c: (Fraction(x) if not p else x % p) for c, x in row.items() if x}
                ajoute(row)
    e0 = {cols[()]: (Fraction(1) if not p else 1)}
    reste = reduire(dict(e0))
    return (not reste), len(cols), rang


def degre_ns(E, Vn, p, dmax):
    for d in range(1, dmax + 1):
        t0 = time.time()
        ok, nc, rg = ns_refute(E, Vn, d, p)
        yield d, ok, nc, rg, time.time() - t0
        if ok:
            return


# ---------------------------------------------------------------- principal
def main():
    t0 = time.time()
    tout = True
    print("1. codage des arêtes de la cible = M_r(C_{2k+1}) pour 1 <= k, r <= 6 :", end=" ")
    c = controle_codage()
    tout &= c
    print(c)

    print("2. certificat exporté G_{2,1} :", end=" ")
    nb, val, etiq, ident, m2, degmax, dt = controle_certificat_exporte()
    print(f"{nb} termes, conditions de la cible {val}, étiquettes {etiq}, identité 2T(C0) - n {ident}, "
          f"mod 2 = 1 {m2}, degré du total {degmax}, degré max des termes {dt}")
    tout &= val and ident and m2 and dt <= 3

    print("3a. C_{2k+1} -> C_{2k'+1} et G_{k,r} -> G_{k',r} (1 <= k' <= k <= 6, 1 <= r <= 6) :", end=" ")
    ok = True
    for k in range(1, 7):
        for kp in range(1, k + 1):
            ok &= est_hom_cycle(phi_cycle(k, kp), 2 * k + 1, 2 * kp + 1)
            for r in range(1, 7):
                Es, _ = graphe_code(k, r)
                Ed, _ = graphe_code(kp, r)
                ok &= est_hom(hom_k(k, kp, r), Es, Ed)
    print(ok)
    tout &= ok

    print("3b. repli G_{k,r} -> G_{k,r-2} (1 <= k <= 6, 3 <= r <= 8) :", end=" ")
    ok = True
    for k in range(1, 7):
        for r in range(3, 9):
            Es, _ = graphe_code(k, r)
            Ed, _ = graphe_code(k, r - 2)
            ok &= est_hom(hom_repli(k, r), Es, Ed)
    print(ok)
    tout &= ok

    sys.path.insert(0, RED)
    from outils import Graphe  # lecture seule
    from certificat_lean import certificat  # lecture seule
    for (k, r) in [(2, 3), (3, 4), (2, 5), (4, 4), (1, 3)]:
        G = Graphe(2 * k + 1, r)
        T, _ = certificat(G)
        h = hom_repli(k, r)
        Tp = pousse(T, h)
        val = all(valide_cible(t, k, r - 2) for t in Tp)
        tot = evalue(Tp)
        ok = val and mod2(tot) == {(): 1} and tot == membre_droit(k)
        print(f"3b'. certificat de G_{{{k},{r}}} poussé par le repli vers G_{{{k},{r-2}}} : "
              f"{len(Tp)} termes, conditions de la cible (G_{{{k},{r-2}}}) {val}, "
              f"somme = 2T(C0) - n {tot == membre_droit(k)}, mod 2 = 1 {mod2(tot) == {(): 1}}")
        tout &= ok

    print("3c. recherche exhaustive d'un homomorphisme G_{k,r} -> G_{k,r-1} :")
    for (k, r) in [(1, 2), (2, 2), (1, 3), (2, 3), (3, 3), (3, 4)]:
        Es, Ns = graphe_code(k, r)
        Ed, Nd = graphe_code(k, r - 1)
        t1 = time.time()
        h, nds = cherche_hom(Es, Ns, Ed, Nd)
        if h == "indécidé":
            res = "indécidé (plafond de 3 000 000 noeuds atteint)"
        elif h:
            assert est_hom(h, Es, Ed)
            res = "existe (témoin vérifié)"
            if (k, r) == (2, 2):
                n = 2 * k + 1
                nom = lambda x: "z" if x == (r + 1) * n else f"({x % n},{x // n})"
                nom2 = lambda x: "z" if x == r * n else f"({x % n},{x // n})"
                res += " ; témoin : " + ", ".join(f"{nom(a)}->{nom2(b)}" for a, b in sorted(h.items()))
        else:
            res = "n'existe pas (recherche exhaustive)"
        print(f"    G_{{{k},{r}}} -> G_{{{k},{r-1}}} : {res} ({nds} noeuds, {time.time() - t1:.1f} s)")

    print("4. degré NS exact, solveur de l'auditeur :")
    cas = [((1, 1), 2, 4), ((1, 1), 3, 5), ((1, 1), 0, 5), ((2, 1), 2, 4), ((3, 2), 2, 4)]
    for (k, r), p, dmax in cas:
        E, N = graphe_code(k, r)
        corps = "Q" if p == 0 else f"F_{p}"
        for d, okd, nc, rg, dt in degre_ns(E, N, p, dmax):
            print(f"    G_{{{k},{r}}} sur {corps}, degré {d} : réfutation {okd} "
                  f"(colonnes {nc}, rang {rg}, {dt:.1f} s)")
    if len(sys.argv) > 1 and sys.argv[1] == "long":
        E, N = graphe_code(2, 1)
        for d in (4, 5):
            t1 = time.time()
            okd, nc, rg = ns_refute(E, N, d, 0)
            print(f"    G_{{2,1}} sur Q, degré {d} : réfutation {okd} (colonnes {nc}, rang {rg}, "
                  f"{time.time() - t1:.1f} s)")
    print("TOUT VRAI" if tout else "ÉCHEC", f"({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
