"""CYC-0098 · B · recherche d'un témoin dual INVARIANT sous G = S_{n+1} x S_n x <tau>.

G permute simultanément les lignes de X et les colonnes de Y (S_{n+1}), les colonnes de X et les
lignes de Y (S_n), et tau : (X, Y) -> (Y^T, X^T). G permute les équations : sigma(f_{i,j}) =
f_{sigma(i), sigma(j)}, tau(f_{i,j}) = f_{j,i}. Un témoin L invariant (constant sur les orbites de
monômes) vérifie L(m f_{ij}) = 0 pour tout couple dès qu'il le vérifie pour un représentant de
chaque orbite de couples. Tout témoin invariant trouvé est un témoin (aucune condition sur p) ;
l'absence de témoin invariant ne prouve rien quand p divise |G|. Le témoin est ensuite déplié
sur tous ses monômes et contrôlé par dual.c, sans symétrie.

Représentation d'un monôme : liste de colonnes intérieures non nulles, chacune (A, B) où A est le
multi-ensemble des lignes i des x_{i,k} et B celui des colonnes j des y_{k,j}.
Usage : python3 -I orbites.py n p Dw [--deplier fichier.txt]
  Dw : degré maximal du support ; le témoin interdit tout certificat de degré Dw (D >= Dw + 2).
"""
import sys
import time
from itertools import permutations, combinations_with_replacement


def partitions(s, maxpart=None):
    if maxpart is None:
        maxpart = s
    if s == 0:
        yield ()
        return
    for a in range(min(s, maxpart), 0, -1):
        for rest in partitions(s - a, a):
            yield (a,) + rest


def canon(cols, marks=None, N=None):
    """Forme canonique sous permutations des lignes, des colonnes et tau.
    cols : liste de (A, B) (tuples de lignes). marks : (i, j) ou None.
    Renvoie un tuple hachable."""
    c = len(cols)
    best = None
    rows = set()
    for (A, B) in cols:
        rows.update(A)
        rows.update(B)
    if marks is not None:
        rows.update(marks)
    rows = sorted(rows)
    # comptes par ligne et par colonne
    cntA = [{} for _ in range(c)]
    cntB = [{} for _ in range(c)]
    for k, (A, B) in enumerate(cols):
        for a in A:
            cntA[k][a] = cntA[k].get(a, 0) + 1
        for b in B:
            cntB[k][b] = cntB[k].get(b, 0) + 1
    for sw in (0, 1):
        for perm in permutations(range(c)):
            sig = []
            for r in rows:
                if sw == 0:
                    t = tuple((cntA[k].get(r, 0), cntB[k].get(r, 0)) for k in perm)
                    mk = (int(marks is not None and marks[0] == r), int(marks is not None and marks[1] == r)) if marks else ()
                else:
                    t = tuple((cntB[k].get(r, 0), cntA[k].get(r, 0)) for k in perm)
                    mk = (int(marks is not None and marks[1] == r), int(marks is not None and marks[0] == r)) if marks else ()
                sig.append(t + (mk,))
            sig.sort()
            key = tuple(sig)
            if best is None or key < best:
                best = key
    return (c, best)


def poids_nul(cols, N):
    w = [0] * N
    for (A, B) in cols:
        for a in A:
            w[a] += 1
        for b in B:
            w[b] -= 1
    return all(v == 0 for v in w)


def generer(n, s):
    """Représentants (un par orbite) des monômes de poids nul de degré 2s."""
    N = n + 1
    reps = {}
    for part in partitions(s):
        if len(part) > n:
            continue
        def rec(k, cols, used):
            if k == len(part):
                if poids_nul(cols, N):
                    key = canon(cols)
                    if key not in reps:
                        reps[key] = tuple(cols)
                return
            d = part[k]
            lim = min(N, used + 2 * d)
            for A in combinations_with_replacement(range(lim), d):
                uA = max(used, max(A) + 1)
                limB = min(N, uA + d)
                for B in combinations_with_replacement(range(limB), d):
                    uB = max(uA, max(B) + 1)
                    rec(k + 1, cols + [(A, B)], uB)
        rec(0, [], 0)
    return reps


def ajoute_xy(cols, i, k_idx, j, n):
    """Multiplie par x_{i,k} y_{k,j} ; k_idx = indice dans cols, ou -1 pour une colonne neuve."""
    cols = list(cols)
    if k_idx < 0:
        cols.append(((i,), (j,)))
    else:
        A, B = cols[k_idx]
        cols[k_idx] = (tuple(sorted(A + (i,))), tuple(sorted(B + (j,))))
    return cols


def systeme(n, p, Dw, verbose=True):
    N = n + 1
    t0 = time.time()
    inconnues = {}  # clé canonique -> indice
    reps = []
    for s in range(Dw // 2 + 1):
        for key, cols in generer(n, s).items():
            inconnues[key] = len(reps)
            reps.append(cols)
    if verbose:
        print(f"n={n} p={p} Dw={Dw} : {len(reps)} orbites de monômes ({time.time()-t0:.1f} s)", flush=True)
    # orbites de couples (m, i, j) : depuis chaque représentant u de degré >= 2, retirer x_{i,k} y_{k,j}
    couples = {}
    for cols in reps:
        deg = sum(len(A) for A, B in cols)
        # m = u, i = j
        if deg <= Dw // 2 - 1:
            rows = set()
            for A, B in cols:
                rows.update(A)
            cand_i = sorted(rows) + ([max(rows) + 1] if rows and max(rows) + 1 < N else ([0] if not rows else []))
            for i in cand_i:
                kk = canon(list(cols), (i, i))
                couples.setdefault(kk, (tuple(cols), i, i))
        for kc, (A, B) in enumerate(cols):
            for i in set(A):
                for j in set(B):
                    A2 = list(A); A2.remove(i)
                    B2 = list(B); B2.remove(j)
                    m = list(cols)
                    if A2:
                        m[kc] = (tuple(A2), tuple(B2))
                    else:
                        m.pop(kc)
                    kk = canon(m, (i, j))
                    couples.setdefault(kk, (tuple(m), i, j))
    if verbose:
        print(f"  {len(couples)} orbites de couples ({time.time()-t0:.1f} s)", flush=True)
    lignes = []
    for (m, i, j) in couples.values():
        row = {}
        # sum_k L(m x_ik y_kj) : k dans les colonnes de m, ou colonne neuve (n - len(m) choix équivalents)
        for kc in range(len(m)):
            u = ajoute_xy(m, i, kc, j, n)
            key = canon(u)
            idx = inconnues.get(key)
            if idx is not None:
                row[idx] = (row.get(idx, 0) + 1)
        libres = n - len(m)
        if libres > 0:
            u = ajoute_xy(m, i, -1, j, n)
            key = canon(u)
            idx = inconnues.get(key)
            if idx is not None:
                row[idx] = row.get(idx, 0) + libres
        if i == j:
            idx = inconnues[canon(list(m))]
            row[idx] = row.get(idx, 0) - 1
        row = {a: b % p for a, b in row.items() if b % p}
        if row:
            lignes.append(row)
    if verbose:
        print(f"  système : {len(lignes)} contraintes, {len(reps)} inconnues ({time.time()-t0:.1f} s)", flush=True)
    return reps, inconnues, lignes


def resoudre(n, p, Dw, verbose=True):
    t0 = time.time()
    reps, inconnues, lignes = systeme(n, p, Dw, verbose)
    un = inconnues[canon([])]
    # élimination : on cherche l avec contraintes et l[un] = 1
    piv = {}  # colonne pivot -> ligne normalisée (pivot = plus grand indice)
    for row in lignes:
        r = dict(row)
        while r:
            c = max(r)
            if c in piv:
                f = r[c]
                for a, b in piv[c].items():
                    v = (r.get(a, 0) - f * b) % p
                    if v:
                        r[a] = v
                    else:
                        r.pop(a, None)
            else:
                inv = pow(r[c], p - 2, p)
                r = {a: b * inv % p for a, b in r.items()}
                piv[c] = r
                break
    # solution : variables libres = 0 sauf un = 1 ; si un est pivot d'une ligne réduite à {un}, impossible
    sol = {}
    for c in sorted(set(range(len(reps)))):
        if c in piv:
            s = 0
            for a, b in piv[c].items():
                if a != c:
                    s += b * sol.get(a, 0)
            sol[c] = (-s) % p
        else:
            sol[c] = 1 if c == un else 0
    if sol[un] != 1:
        if verbose:
            print(f"  aucun témoin invariant (L(1) forcé à 0) ({time.time()-t0:.1f} s)")
        return None, reps
    # contrôle au niveau des orbites
    for row in lignes:
        assert sum(b * sol[a] for a, b in row.items()) % p == 0
    supp = {c: v for c, v in sol.items() if v}
    if verbose:
        print(f"  témoin invariant trouvé : {len(supp)} orbites dans le support ({time.time()-t0:.1f} s)")
    return supp, reps


def deplier(n, p, Dw, supp, reps, chemin):
    """Écrit le témoin sur tous les monômes de son support (format de dual.c)."""
    N = n + 1
    lignes = []
    vus = set()
    for c, v in supp.items():
        cols = reps[c]
        key0 = canon(list(cols))
        # orbite : images par permutations de lignes, de colonnes intérieures et tau
        c_n = len(cols)
        from itertools import permutations as P
        orb = set()
        for sw in (0, 1):
            base = [((B, A) if sw else (A, B)) for (A, B) in cols]
            for colsel in P(range(n), c_n):
                for rp in P(range(N)):
                    mon = []
                    for kk, (A, B) in enumerate(base):
                        k = colsel[kk]
                        mon += [rp[a] * n + k for a in A]
                        mon += [N * n + k * N + rp[b] for b in B]
                    orb.add(tuple(sorted(mon)))
        for mon in orb:
            if mon in vus:
                raise SystemExit("orbites non disjointes")
            vus.add(mon)
            lignes.append((v, mon))
    with open(chemin, "w") as fh:
        fh.write(f"{n} {p} {Dw - 2} {len(lignes)}\n")
        for v, mon in lignes:
            fh.write(f"{v} {len(mon)} " + " ".join(map(str, mon)) + "\n")
    print(f"  déplié : {len(lignes)} monômes -> {chemin}")


if __name__ == "__main__":
    n, p, Dw = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    supp, reps = resoudre(n, p, Dw)
    if supp is not None and len(sys.argv) > 5 and sys.argv[4] == "--deplier":
        deplier(n, p, Dw, supp, reps, sys.argv[5])
