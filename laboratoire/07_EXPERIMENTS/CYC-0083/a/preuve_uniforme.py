"""CYC-0083, explorateur A : contrôle, à une arité n donnée, de chaque pas de la preuve uniforme
qui dépend de n, puis certificat d'insatisfiabilité de bout en bout.

Usage :
    python3 -B preuve_uniforme.py controle N        # contrôle des pas (sans solveur)
    python3 -B preuve_uniforme.py certificat N      # CNF + CaDiCaL (LRAT) + vérificateur du cycle 71
    python3 -B preuve_uniforme.py balayage N1 N2    # contrôle de tous les n impairs de N1 à N2

Conventions. Un mot x de {0,1}^n est l'ensemble de ses positions à 1 dans Z_n ; bit i = position i.
Colonnes de A (lignes 1 à 5 de haut en bas) : a1 = 00111, a2 = 01011, a3 = 01100, a4 = 01101,
a5 = 10001, a6 = 10010. Une matrice s'écrit comme un mot de n lettres 1..6 (lettre k = colonne a_k).
Bibliothèque standard seulement. Aucune lecture des programmes X et Y.
"""
import sys, os, subprocess, pathlib, hashlib

COLS = ["00111", "01011", "01100", "01101", "10001", "10010"]
A_SET = set(COLS)


# ---------------------------------------------------------------- outils sur Z_n
class Zn:
    def __init__(self, n):
        assert n % 2 == 1 and n >= 3
        self.n = n
        self.m = (n - 1) // 2
        self.full = (1 << n) - 1

    def rot(self, x, s):
        n = self.n; s %= n
        return ((x << s) | (x >> (n - s))) & self.full if s else x

    def canon(self, x):
        return min(self.rot(x, s) for s in range(self.n))

    def setof(self, positions):
        x = 0
        for p in positions:
            x |= 1 << (p % self.n)
        return x

    def interval(self, start, length):
        return self.setof(range(start, start + length))

    def ip(self, L, g1, g2):
        """[L, g1 | g2] : intervalle [0, L), g1 zéros, un point, g2 zéros (L + 1 + g1 + g2 = n)."""
        assert L + 1 + g1 + g2 == self.n, (L, g1, g2, self.n)
        return self.interval(0, L) | (1 << (L + g1))

    def same_orbit(self, x, y):
        return self.canon(x) == self.canon(y)

    def comp(self, x):
        return self.full ^ x


def rows_of(Z, word):
    """Lignes d'une matrice donnée par un mot de lettres 1..6 ; contrôle que chaque colonne est dans A."""
    assert len(word) == Z.n
    rows = [0] * 5
    for i, ch in enumerate(word):
        col = COLS[int(ch) - 1]
        assert col in A_SET
        for j in range(5):
            if col[j] == "1":
                rows[j] |= 1 << i
    return rows


def word_from_blocks(blocks):
    """blocks = liste (lettre, longueur) dans l'ordre cyclique à partir de la position 0."""
    return "".join(str(t) * L for t, L in blocks if L > 0)


def word_from_parts(Z, parts):
    """parts : dict lettre -> ensemble de positions (partition de Z_n)."""
    w = [None] * Z.n
    for t, pos in parts.items():
        for p in pos:
            assert w[p % Z.n] is None
            w[p % Z.n] = str(t)
    assert all(c is not None for c in w)
    return "".join(w)


# ---------------------------------------------------------------- les matrices de la preuve
def matrice_regle(Z, A, B, C, D, E):
    """Matrice de la règle G : S1 = A, S2 = B, S5 = C, S3 = D, S6 = E, S4 = le reste."""
    used = set()
    for X in (A, B, C, D, E):
        assert not (used & set(X)), "ensembles non disjoints"
        used |= set(X)
    rest = [p for p in range(Z.n) if p not in used]
    return word_from_parts(Z, {1: A, 2: B, 5: C, 3: D, 6: E, 4: rest})


def matrices_lemme3(Z):
    """Pour 2 <= k <= m : A={0}, B={k}, C=[1,k), D=[k+1,2k+1), E=vide.
    Clause : I_{k-1} ∨ ¬I_k ∨ P_k."""
    out = []
    for k in range(2, Z.m + 1):
        w = matrice_regle(Z, [0], [k], list(range(1, k)), list(range(k + 1, 2 * k + 1)), [])
        out.append((k, w))
    return out


def matrices_cinq(Z):
    m = Z.m
    Ta = word_from_blocks([(1, m - 4), (5, 1), (6, 4), (2, m - 4), (3, 1), (4, 3)])
    Tb = word_from_blocks([(1, 2), (6, m - 2), (5, 1), (2, 2), (4, m - 3), (3, 1)])
    Tc = word_from_blocks([(1, 1), (6, 1), (5, m - 1), (3, 4), (2, m - 4)])
    Td = word_from_blocks([(1, 2), (3, m - 2), (6, m - 1), (5, 1), (2, 1)])
    K = word_from_blocks([(1, 1), (6, 3), (5, m - 3), (2, 1), (3, m - 1)])
    return {"Ta": Ta, "Tb": Tb, "Tc": Tc, "Td": Td, "K": K}


def transitivite(Z, x, z, y):
    """Règle G avec C={z}, A={x}, B={y}, D = translaté de {x,z} disjoint de {x,y,z}, E = vide."""
    n = Z.n
    for t in range(1, n):
        D = [(x + t) % n, (z + t) % n]
        if not set(D) & {x, y, z}:
            return matrice_regle(Z, [x], [y], [z], D, []), t
    raise AssertionError("pas de translaté disjoint")


def sous_groupes(n):
    """Ordres h > 1 des sous-groupes de Z_n (h | n) ; H_h = (n/h) Z_n."""
    return [h for h in range(2, n + 1) if n % h == 0]


def matrice_parite(Z, h):
    """Pour H d'ordre h >= 5 : dans chaque classe a + H, un point de chacun des types 1,2,3,4,6
    et le type 5 ailleurs. Chaque ligne coupe chaque classe en un nombre impair de points."""
    n = Z.n; q = n // h
    parts = {t: [] for t in range(1, 7)}
    for a in range(q):
        coset = [a + q * j for j in range(h)]
        for t, p in zip((1, 2, 3, 4, 6), coset[:5]):
            parts[t].append(p)
        parts[5].extend(coset[5:])
    return word_from_parts(Z, parts)


def chaine_paires(Z, h, X):
    """X : ensemble (bitmask) dont chaque classe modulo H_h a une intersection paire, non vide.
    Rend la liste des matrices de 3-partition (S, paire, reste) qui construisent X par réunions
    successives de paires d'une même classe ; chaque clause s'écrit ¬f(S) ∨ ¬f(paire) ∨ f(S ∪ paire)."""
    n = Z.n; q = n // h
    pts = [p for p in range(n) if (X >> p) & 1]
    paires = []
    for a in range(q):
        cl = [p for p in pts if p % q == a]
        assert len(cl) % 2 == 0
        paires += [(cl[i], cl[i + 1]) for i in range(0, len(cl), 2)]
    assert paires
    out = []
    S = set(paires[0])
    for (u, v) in paires[1:]:
        reste = [p for p in range(n) if p not in S and p not in (u, v)]
        assert reste
        w = word_from_parts(Z, {1: sorted(S), 2: [u, v], 3: reste})
        out.append(w)
        S |= {u, v}
    return out


# ---------------------------------------------------------------- contrôle des pas
def controle(n, verbeux=True):
    Z = Zn(n); m = Z.m
    rapport = []
    ok = True

    def check(cond, msg):
        nonlocal ok
        if not cond:
            ok = False
            rapport.append("ÉCHEC : " + msg)

    I = lambda L: Z.interval(0, L)
    # Lemme 2 : existence du translaté (n >= 7) ; sous-groupes d'ordre 3 exclus si 3 ∤ n
    check(n >= 7, "n >= 7 requis pour le translaté du lemme 2")
    for h in sous_groupes(n):
        if h == 3:
            rapport.append("note : 3 | n, le lemme 2 ne conclut pas (sous-groupe d'ordre 3)")
            ok = False
            continue
        w = matrice_parite(Z, h)
        rows = rows_of(Z, w)
        q = n // h
        for j, r in enumerate(rows):
            for a in range(q):
                c = sum(1 for p in range(n) if (r >> p) & 1 and p % q == a)
                check(c % 2 == 1, f"parité h={h} ligne {j+1} classe {a}")
            check(r != Z.full, f"ligne pleine h={h}")
    # Lemme 3
    for k, w in matrices_lemme3(Z):
        R = rows_of(Z, w)
        check(R[0] == Z.interval(1, k - 1), f"L3 k={k} R1")
        check(R[1] == Z.comp(Z.interval(0, k)), f"L3 k={k} R2")
        check(R[2] == Z.comp(Z.interval(1, k)), f"L3 k={k} R3")
        check(R[3] == Z.setof([0, k]), f"L3 k={k} R4")
        check(R[4] == Z.comp(Z.interval(k + 1, k)), f"L3 k={k} R5")
    # Les cinq matrices (m >= 5)
    check(m >= 5, "m >= 5 requis pour les cinq matrices")
    if m >= 5:
        M = matrices_cinq(Z)
        Xa, Xb, Xc, Xd = Z.ip(4, m - 4, m), Z.ip(m - 2, m, 2), Z.ip(4, m - 3, m - 1), Z.ip(m - 2, m - 1, 3)
        def is_int(r, L):  # intervalle de longueur L (à rotation près)
            return Z.same_orbit(r, I(L))
        R = rows_of(Z, M["Ta"])
        check(is_int(R[0], 5) and is_int(R[1], m) and is_int(R[2], m), "Ta intervalles")
        check(Z.same_orbit(Z.comp(R[3]), Xa) and Z.same_orbit(Z.comp(R[4]), Xa), "Ta : R4, R5 = compléments de Xa")
        R = rows_of(Z, M["Tb"])
        check(is_int(R[0], m - 1) and is_int(R[1], m) and is_int(R[2], m), "Tb intervalles")
        check(Z.same_orbit(Z.comp(R[3]), Xb) and Z.same_orbit(Z.comp(R[4]), Xb), "Tb : R4, R5 = compléments de Xb")
        R = rows_of(Z, M["Tc"])
        check(is_int(R[0], m) and is_int(R[1], m) and is_int(R[3], m - 2), "Tc intervalles")
        check(Z.same_orbit(R[2], Xa), "Tc : R3 = Xa")
        check(Z.same_orbit(Z.comp(R[4]), Xc), "Tc : R5 = complément de Xc")
        R = rows_of(Z, M["Td"])
        check(is_int(R[0], m) and is_int(R[2], m) and is_int(R[4], 4), "Td intervalles")
        check(Z.same_orbit(R[1], Xb), "Td : R2 = Xb")
        check(Z.same_orbit(Z.comp(R[3]), Xd), "Td : R4 = complément de Xd")
        R = rows_of(Z, M["K"])
        check(is_int(R[0], m) and is_int(R[1], m) and is_int(R[2], m), "K intervalles")
        check(Z.same_orbit(R[3], Xc) and Z.same_orbit(R[4], Xd), "K : R4 = Xc, R5 = Xd")
        # poids : les intervalles utilisés à valeur 0 ont une longueur <= m
        for L in (4, 5, m - 2, m - 1, m):
            check(1 <= L <= m, f"longueur {L} hors de [1, m]")
    if verbeux:
        print(f"n = {n} : {'contrôle réussi' if ok else 'contrôle en échec'}")
        for l in rapport:
            print("  " + l)
    return ok


# ---------------------------------------------------------------- certificat de bout en bout
def toutes_matrices(n):
    """Toutes les matrices de la preuve à l'arité n (3 ∤ n, n >= 11)."""
    Z = Zn(n); m = Z.m
    mats = []
    # Lemme 1 : 3-partitions ([0,k), {k}, [k+1, n))
    for k in range(1, n - 1):
        mats.append(word_from_parts(Z, {1: range(0, k), 2: [k], 3: range(k + 1, n)}))
    # Lemme 2 : transitivité pour tous x=0, z=d, y=d+e
    for d in range(1, n):
        for e in range(1, n):
            y = (d + e) % n
            if y in (0, d):
                continue
            w, _ = transitivite(Z, 0, d, y)
            mats.append(w)
    # Lemme 2 : parité pour chaque sous-groupe d'ordre h >= 5, avec les chaînes de réunions de paires
    for h in sous_groupes(n):
        assert h >= 5
        w = matrice_parite(Z, h)
        mats.append(w)
        for r in rows_of(Z, w):
            mats += chaine_paires(Z, h, Z.comp(r))
    # Lemme 3
    mats += [w for _, w in matrices_lemme3(Z)]
    # Cinq matrices
    mats += list(matrices_cinq(Z).values())
    return mats


def cnf_de(n, mats):
    """Codage indépendant : une variable par paire {orbite, orbite complémentaire} ; f(vide) = 0 et
    f(plein) = 1 sont appliqués directement (littéral faux omis, clause vraie supprimée)."""
    Z = Zn(n)
    var = {}
    clauses = []
    gardees = []
    for w in mats:
        lits = set(); vraie = False
        for r in rows_of(Z, w):
            if r == 0:
                continue
            if r == Z.full:
                vraie = True; break
            a, b = Z.canon(r), Z.canon(Z.comp(r))
            rep = min(a, b)
            v = var.setdefault(rep, len(var) + 1)
            lits.add(v if a == rep else -v)
        if vraie or any(-l in lits for l in lits):
            continue
        clauses.append(sorted(lits)); gardees.append(w)
    return len(var), clauses, gardees


def certificat(n, dossier):
    dossier = pathlib.Path(dossier); dossier.mkdir(parents=True, exist_ok=True)
    mats = toutes_matrices(n)
    nv, clauses, gardees = cnf_de(n, mats)
    cnf = dossier / f"preuve_n{n}.cnf"
    with cnf.open("w") as f:
        f.write(f"p cnf {nv} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")
    (dossier / f"preuve_n{n}.matrices").write_text("\n".join(gardees) + "\n")
    lrat = dossier / f"preuve_n{n}.lrat"
    r = subprocess.run(["cadical", "-q", "--lrat", "--no-binary", "--factor=0", str(cnf), str(lrat)],
                       capture_output=True, text=True)
    verdict = "UNSAT" if r.returncode == 20 else ("SAT" if r.returncode == 10 else f"code {r.returncode}")
    ajouts = None
    if verdict == "UNSAT":
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[0]))
        racine = pathlib.Path(__file__).resolve().parents[2] / "CYC-0071"  # copie CYC-0083 : chemin relatif (était absolu)
        import importlib.util
        spec = importlib.util.spec_from_file_location("vl71", racine / "verifier_lrat.py")
        vl = importlib.util.module_from_spec(spec); spec.loader.exec_module(vl)
        ajouts = vl.verifier_lrat([tuple(c) for c in clauses], lrat)
    h = hashlib.sha256(cnf.read_bytes()).hexdigest()
    print(f"n = {n} : {len(mats)} matrices, {len(clauses)} clauses, {nv} variables ; CaDiCaL : {verdict}"
          + (f" ; LRAT contrôlée par le vérificateur du cycle 71 ({ajouts} ajouts)" if ajouts is not None else "")
          + f" ; CNF SHA-256 {h[:16]}…")
    return verdict


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "controle":
        sys.exit(0 if controle(int(sys.argv[2])) else 1)
    elif cmd == "certificat":
        certificat(int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else "certificats")
    elif cmd == "balayage":
        a, b = int(sys.argv[2]), int(sys.argv[3])
        bons, autres = [], []
        for n in range(a | 1, b + 1, 2):
            (bons if controle(n, verbeux=False) else autres).append(n)
        print("contrôle réussi :", bons)
        print("non couverts par le schéma (3 | n ou n < 11) :", autres)
