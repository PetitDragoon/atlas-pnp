"""Forme logique sur les cercles de lampes : que voit le raffinement de Weisfeiler et Leman ? (reconnaissance)

Structure d'une formule : un élément par lampe, un par règle ; une arête lampe–règle étiquetée par le signe ;
selon le codage, soit une arête entre lampes voisines (« ordre » : le cercle est fourni), soit deux règles
par fenêtre de trois voisines (« fenetres » : le cercle n'est donné que par ses contraintes).

1-WL : couleurs sur les éléments (logique à comptage à deux variables).
2-WL : couleurs sur les couples d'éléments (logique à comptage à trois variables).

    python3 -B wl.py jumeaux           # U et S du cycle 32
    python3 -B wl.py tournantes NMAX   # formules invariantes par rotation : paires confondues par 1-WL
    python3 -B wl.py identifie N       # 2-WL reconnaît-il chaque formule à une ou deux orbites, à symétrie du cercle près ?
"""
import hashlib, itertools, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "certificats"))
import degre as G
import construction as C


def nom(x):
    return hashlib.blake2b(repr(x).encode(), digest_size=8).hexdigest()


def structure(n, clauses, codage="ordre"):
    """Renvoie (genres, etiquettes) ; éléments 0..n-1 = lampes, puis les règles."""
    regles = list(clauses)
    if codage == "fenetres":
        for i in range(n):
            tr = [(i + j) % n + 1 for j in range(3)]
            regles += [tuple(tr), tuple(-v for v in tr)]
    genres = ["lampe"] * n + ["regle"] * len(regles); et = {}
    if codage == "ordre":
        for i in range(n): et[(i, (i + 1) % n)] = et[((i + 1) % n, i)] = "voisine"
    for k, c in enumerate(regles):
        for l in c:
            s = "plus" if l > 0 else "moins"
            et[(abs(l) - 1, n + k)] = et[(n + k, abs(l) - 1)] = s
    return genres, et


def wl1(st, tours):
    """Histogrammes des couleurs après chaque tour ; les noms de couleurs ne dépendent pas de la structure."""
    genres, et = st; N = len(genres)
    vois = [[] for _ in range(N)]
    for (u, v), e in et.items(): vois[u].append((e, v))
    col = [nom(g) for g in genres]; hist = []
    for _ in range(tours):
        col = [nom((col[u], sorted((e, col[v]) for e, v in vois[u]))) for u in range(N)]
        hist.append(tuple(sorted(col)))
    return hist


def wl2(st, tours):
    genres, et = st; N = len(genres)
    col = [[nom((genres[u], genres[v], u == v, et.get((u, v), "-"))) for v in range(N)] for u in range(N)]
    hist = []
    for _ in range(tours):
        col = [[nom((col[u][v], sorted((col[u][w], col[w][v]) for w in range(N)))) for v in range(N)] for u in range(N)]
        hist.append(tuple(sorted(c for ligne in col for c in ligne)))
    return hist


def premier_ecart(h1, h2):
    """Premier tour où les histogrammes diffèrent, ou None si les deux structures sont confondues."""
    for t, (a, b) in enumerate(zip(h1, h2), 1):
        if a != b: return t
    return None


def stable(hist):
    """Vrai si le nombre de couleurs ne change plus sur les deux derniers tours."""
    return len(hist) >= 2 and len(set(hist[-1])) == len(set(hist[-2]))


def comparer(n1, F1, n2, F2, codage):
    s1, s2 = structure(n1, F1, codage), structure(n2, F2, codage)
    if len(s1[0]) != len(s2[0]): return "tailles différentes", "tailles différentes"
    N = len(s1[0])
    a, b = wl1(s1, N), wl1(s2, N)
    r1 = premier_ecart(a, b)
    tours2 = max(4, N.bit_length() + 3)
    c, d = wl2(s1, tours2), wl2(s2, tours2)
    r2 = premier_ecart(c, d)
    if r2 is None and not (stable(c) and stable(d)): r2 = "non stabilisé"
    return r1, r2


def solutions(n, F, mots):
    return sum(1 for w in mots if not any(G.faux(c, w) for c in F))


def orbite(n, a, b, signes):
    return sorted({tuple(sorted((s * ((i + o) % n + 1) for s, o in zip(signes, (0, a, b))), key=abs)) for i in range(n)})


def forme_canonique(n, F):
    """Plus petite écriture de la formule sous les 2n symétries du cercle (rotations et retournements)."""
    meilleures = None
    for retourne in (False, True):
        for r in range(n):
            def image(l):
                i = abs(l) - 1; j = ((-i if retourne else i) + r) % n
                return (j + 1) * (1 if l > 0 else -1)
            ecrit = tuple(sorted(tuple(sorted((image(l) for l in c), key=abs)) for c in F))
            if meilleures is None or ecrit < meilleures: meilleures = ecrit
    return meilleures


def invariant_wl2(st):
    N = len(st[0]); hist = wl2(st, 3)
    while not stable(hist) and len(hist) < 2 * N: hist = wl2(st, len(hist) + 2)
    return hist[-1], len(hist)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "jumeaux":
        ici = os.path.dirname(os.path.abspath(__file__))
        cas = json.load(open(os.path.join(ici, "..", "CYC-0032", "mesures.json")))["cas"]
        U = [tuple(c) for c in cas["jumeau_unsat"]["clauses"]]; S = [tuple(c) for c in cas["jumeau_sat"]["clauses"]]
        mots = C.cercle(6)
        print("U :", U, "· solutions :", solutions(6, U, mots)); print("S :", S, "· solutions :", solutions(6, S, mots))
        for codage in ("ordre", "fenetres"):
            r1, r2 = comparer(6, U, 6, S, codage)
            print(f"codage « {codage} » : 1-WL sépare au tour {r1} · 2-WL sépare au tour {r2}")
    elif mode == "tournantes":
        nmax = int(sys.argv[2])
        for n in range(6, nmax + 1):
            mots = C.cercle(n); classes = {}
            for a, b in itertools.combinations(range(1, n), 2):
                for signes in itertools.product((1, -1), repeat=3):
                    F = orbite(n, a, b, signes)
                    if len(F) != n: continue
                    cle = wl1(structure(n, F, "ordre"), 2 * n)[-1]
                    classes.setdefault(cle, {}).setdefault(tuple(F), solutions(n, F, mots))
            paires = []
            for cle, formules in classes.items():
                sans = [F for F, s in formules.items() if s == 0]; avec = [F for F, s in formules.items() if s > 0]
                if sans and avec: paires.append((sans, avec))
            nb = sum(len(f) for f in classes.values())
            print(f"n={n} : {nb} formules à une orbite, {len(classes)} classes pour 1-WL, {len(paires)} classes mêlant sans et avec solution", flush=True)
            for sans, avec in paires[:2]:
                F1, F2 = list(sans[0]), list(avec[0])
                res = {cod: comparer(n, F1, n, F2, cod) for cod in ("ordre", "fenetres")}
                print(f"   sans solution : {F1[0]} et ses rotations · avec ({solutions(n, F2, mots)} solutions) : {F2[0]} et ses rotations")
                print(f"   tour de séparation (1-WL, 2-WL) — ordre fourni : {res['ordre']} · fenêtres seules : {res['fenetres']}", flush=True)
            # contrôle : 2-WL sépare-t-il toutes les paires sans/avec confondues par 1-WL ?
            echecs = total = 0
            for sans, avec in paires:
                for F1 in sans[:3]:
                    for F2 in avec[:3]:
                        total += 1
                        if comparer(n, list(F1), n, list(F2), "ordre")[1] is None: echecs += 1
            if paires: print(f"   paires contrôlées : {total} · confondues aussi par 2-WL : {echecs}", flush=True)
    elif mode == "identifie":
        n = int(sys.argv[2])
        orbites = [tuple(orbite(n, a, b, sg)) for a, b in itertools.combinations(range(1, n), 2) for sg in itertools.product((1, -1), repeat=3)]
        orbites = sorted({o for o in orbites if len(o) == n})
        formules = {forme_canonique(n, o) for o in orbites} | {forme_canonique(n, tuple(sorted(set(o1) | set(o2)))) for o1, o2 in itertools.combinations(orbites, 2)}
        par_invariant = {}; tours_max = 0
        for F in sorted(formules):
            inv, tours = invariant_wl2(structure(n, list(F), "ordre")); tours_max = max(tours_max, tours)
            par_invariant.setdefault((len(F), inv), []).append(F)
        confondues = sum(1 for v in par_invariant.values() if len(v) > 1)
        inv1 = {}
        for F in formules: inv1.setdefault((len(F), wl1(structure(n, list(F), "ordre"), 2 * n)[-1]), []).append(F)
        print(f"n={n} : {len(formules)} formules distinctes à symétrie près (une ou deux orbites) · classes pour 1-WL : {len(inv1)}"
              f" · classes pour 2-WL : {len(par_invariant)} · classes de 2-WL contenant plusieurs formules : {confondues} · tours au plus : {tours_max}", flush=True)
