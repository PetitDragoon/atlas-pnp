"""O4 · Symétries bloc-symétriques du cas nº 16 (CYC-0082, explorateur B).

Une fonction bloc-symétrique à deux blocs de tailles (s1, s2) ne dépend que du nombre de uns k1 dans le
premier bloc et k2 dans le second : table g[k1][k2]. Elle est pliée si g[k1][k2] = 1 - g[s1-k1][s2-k2],
idempotente si g[0][0] = 0 et g[s1][s2] = 1. Un seul bloc (s2 = 0) donne les fonctions symétriques.

Fait utilisé (démontré dans le rapport) : les six colonnes de A sont affinement indépendantes, et le
vecteur des comptes de lignes R = sum_a c_a·a d'un multiensemble c de s colonnes détermine c :
  c1 = s-R1-R2 (00111), c2 = s-R1-R3 (01011), c6 = R4+2R1+R2+R3-2s (10010), c5 = 2s-R1-R2-R3-R4 (10001),
  c4 = R5+3R1+2R2+2R3+R4-4s (01101), c3 = 3s-2R1-R2-R3-R4-R5 (01100).
V(s) = { R : ces six nombres sont >= 0 } est l'ensemble des vecteurs de lignes réalisables.

Condition de symétrie : pour tous R ∈ V(s1), S ∈ V(s2), il existe j avec g[R_j][S_j] = 1.

Méthode : génération paresseuse de clauses (CEGAR). On résout avec les clauses connues, on cherche une
violation par le vérificateur exact ci-dessous (boucles imbriquées sur S, élaguées par les formules de c),
on ajoute les clauses violées, et on recommence jusqu'à SAT vérifié ou UNSAT.

    python3 -B blocs.py sym 3 60          # fonctions symétriques, arités 3..60
    python3 -B blocs.py deux 3 12         # blocs (t, t+1), t = 3..12
    python3 -B blocs.py paire 7 8         # un couple de tailles précis
"""
import itertools, sys, time
import noyau as N


def comptes(R, s):
    R1, R2, R3, R4, R5 = R
    return (s - R1 - R2, s - R1 - R3, 3 * s - 2 * R1 - R2 - R3 - R4 - R5,
            R5 + 3 * R1 + 2 * R2 + 2 * R3 + R4 - 4 * s, 2 * s - R1 - R2 - R3 - R4, R4 + 2 * R1 + R2 + R3 - 2 * s)


def V(s):
    """Vecteurs de lignes réalisables par s colonnes (énumération directe des multiensembles)."""
    out = set()
    for c in itertools.combinations_with_replacement(range(6), s):
        R = tuple(sum(N.A[a][j] for a in c) for j in range(5))
        out.add(R)
    return sorted(out)


def cherche_S(aut, s2):
    """aut[j] : liste booléenne sur 0..s2 (valeurs permises pour S_j). Renvoie S ∈ V(s2) permis, ou None."""
    a1, a2, a3, a4, a5 = aut
    # sommes préfixes de a5 pour tester un intervalle
    pre = [0]
    for b in a5:
        pre.append(pre[-1] + b)
    for x1 in range(s2 + 1):
        if not a1[x1]:
            continue
        for x2 in range(s2 - x1 + 1):
            if not a2[x2]:
                continue
            c1 = s2 - x1 - x2
            for x3 in range(s2 - x1 + 1):
                if not a3[x3]:
                    continue
                c2 = s2 - x1 - x3
                lo4 = c1 + c2
                for x4 in range(lo4, min(lo4 + x1, s2) + 1):
                    if not a4[x4]:
                        continue
                    c6 = x4 - c1 - c2
                    c5 = x1 - c6
                    base = c1 + c2 + c5
                    reste = s2 - base - c6
                    if reste < 0:
                        continue
                    lo5, hi5 = base, min(base + reste, s2)
                    if lo5 <= hi5 and pre[hi5 + 1] - pre[lo5] > 0:
                        for x5 in range(lo5, hi5 + 1):
                            if a5[x5]:
                                return (x1, x2, x3, x4, x5)
    return None


def violations(g, s1, s2, VS1, maxi=5000):
    """Couples (R, S) violants pour la table g (g[k1][k2], ou g[k1] si s2 = 0)."""
    out = []
    if s2 == 0:
        for R in VS1:
            if all(g[R[j]] == 0 for j in range(5)):
                out.append((R, None))
                if len(out) >= maxi:
                    break
        return out
    for R in VS1:
        aut = [[g[R[j]][k] == 0 for k in range(s2 + 1)] for j in range(5)]
        S = cherche_S(aut, s2)
        if S is not None:
            out.append((R, S))
            if len(out) >= maxi:
                break
    return out


class Codage:
    """Variables pliées : un représentant par paire {(k1,k2), (s1-k1, s2-k2)}."""

    def __init__(self, s1, s2):
        self.s1, self.s2 = s1, s2
        self.var = {}
        pts = [(a, b) for a in range(s1 + 1) for b in range(s2 + 1)]
        self.nv = 0
        for p in pts:
            q = (s1 - p[0], s2 - p[1])
            if p in self.var or q in self.var and p != q:
                continue
            if p == q:
                raise ValueError("point fixe : pliage impossible (s1 et s2 pairs)")
            self.nv += 1
            self.var[p] = self.nv
        self.lit = {}
        for p in pts:
            q = (s1 - p[0], s2 - p[1])
            self.lit[p] = self.var[p] if p in self.var else -self.var[q]

    def clause(self, pts):
        c = set(self.lit[p] for p in pts)
        if any(-l in c for l in c):
            return None
        return sorted(c)

    def table(self, modele):
        s1, s2 = self.s1, self.s2
        g = [[0] * (s2 + 1) for _ in range(s1 + 1)]
        for (a, b), l in self.lit.items():
            v = modele.get(abs(l), False)
            g[a][b] = int(v) if l > 0 else int(not v)
        return g


def realisable(R, s):
    """Reconstruit le multiensemble de colonnes à partir de R et recompte les lignes (contrôle indépendant
    des formules de comptes)."""
    c = comptes(R, s)
    if min(c) < 0 or sum(c) != s:
        return False
    return tuple(sum(c[a] * N.A[a][j] for a in range(6)) for j in range(5)) == tuple(R)


DERNIER = {}


def cherche(s1, s2, extra=(), solveur="cadical", verbeux=False, VS1=None, temps=600, non_degeneree=False):
    """Cherche une symétrie bloc-symétrique pliée idempotente de blocs (s1, s2). extra : clauses en plus
    (sur les points). non_degeneree : exige que g dépende de k2. Renvoie (statut, table, nombre de clauses,
    tours). DERNIER garde les clauses finales et leur provenance (R, S) pour contrôle."""
    s2e = max(s2, 0)
    cod = Codage(s1, s2e)
    idem = [[cod.lit[(s1, s2e)]]]                       # g(s1,s2) = 1, donc g(0,0) = 0 par pliage
    if non_degeneree and s2 > 0:
        ou = []
        for a in range(s1 + 1):
            for b in range(s2):
                x, y = cod.lit[(a, b)], cod.lit[(a, b + 1)]
                cod.nv += 1
                d = cod.nv
                idem += [[-d, x, y], [-d, -x, -y]]       # d -> x != y
                ou.append(d)
        idem.append(ou)
    clauses = set()
    prov = {}
    for e in extra:
        c = cod.clause(e)
        if c is not None:
            clauses.add(tuple(c))
    VS1 = VS1 or V(s1)
    tours = 0
    while True:
        tours += 1
        st, mod = N.resoudre(cod.nv, idem + [list(c) for c in clauses], solveur, temps=temps)
        if st != "SAT":
            DERNIER.clear()
            DERNIER.update(cnf=idem + [list(c) for c in clauses], nv=cod.nv, prov=dict(prov))
            return st, None, len(clauses), tours
        g2 = cod.table(mod)
        g = [row[0] for row in g2] if s2 == 0 else g2
        viol = violations(g, s1, s2, VS1)
        if verbeux:
            print(f"   tour {tours} : {len(clauses)} clauses, {len(viol)} violations", flush=True)
        if not viol:
            return "SAT", g, len(clauses), tours
        for R, S in viol:
            pts = [(R[j], 0) for j in range(5)] if s2 == 0 else [(R[j], S[j]) for j in range(5)]
            c = cod.clause(pts)
            if c is not None:
                clauses.add(tuple(c))
                prov.setdefault(tuple(c), (R, S))


def deplie(g, s1, s2):
    """Table complète de la fonction d'arité s1 + s2 (premier bloc : coordonnées 0..s1-1)."""
    n = s1 + s2
    m1 = (1 << s1) - 1
    t = []
    for x in range(1 << n):
        k1 = bin(x & m1).count("1")
        k2 = bin(x >> s1).count("1")
        t.append(g[k1] if s2 == 0 else g[k1][k2])
    return t


def dessin(g, s1, s2):
    """Lignes k2 = s2..0, colonnes k1 = 0..s1."""
    return "\n".join("      " + "".join("#" if g[a][b] else "." for a in range(s1 + 1)) + f"  k2={b}"
                     for b in range(s2, -1, -1))


if __name__ == "__main__":
    mode = sys.argv[1]
    t0 = time.time()
    if mode == "sym":
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        for n in range(lo, hi + 1, 2):
            st, g, nc, tr = cherche(n, 0)
            extra = ""
            if st == "SAT":
                extra = " table " + "".join(map(str, g))
            print(f"symétrique, arité {n} : {st} ({nc} clauses, {tr} tours, {time.time() - t0:.0f} s){extra}", flush=True)
    elif mode == "deux":
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        for t in range(lo, hi + 1):
            st, g, nc, tr = cherche(t, t + 1)
            print(f"blocs ({t}, {t + 1}) : {st} ({nc} clauses, {tr} tours, {time.time() - t0:.0f} s)", flush=True)
            if st == "SAT":
                print(dessin(g, t, t + 1), flush=True)
    elif mode == "paire":
        s1, s2 = int(sys.argv[2]), int(sys.argv[3])
        st, g, nc, tr = cherche(s1, s2, verbeux=True)
        print(f"blocs ({s1}, {s2}) : {st} ({nc} clauses, {tr} tours, {time.time() - t0:.0f} s)")
        if st == "SAT":
            print(dessin(g, s1, s2))
