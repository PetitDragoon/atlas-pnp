"""CYC-0078 · Contrôles exhaustifs des lemmes de la démonstration, aux petites arités.

S'appuie sur le calculateur laboratoire/07_EXPERIMENTS/promesses/r_nae4.py (énumération et petit solveur).
Un point de {0,1}^n est un entier ; f est sa table de vérité ; « normalisé » : f(0…0) = 0.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0078/lemmes.py
"""
import itertools, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "promesses"))
import r_nae4 as P


def forcants(t, n, taille_max=2):
    """Ensembles T, |T| ≤ taille_max, tels que tout sur-ensemble de T est vrai (masques de bits)."""
    N = 1 << n; res = []
    for k in range(1, taille_max + 1):
        for T in itertools.combinations(range(n), k):
            m = sum(1 << i for i in T)
            if all(t >> p & 1 for p in range(N) if p & m == m): res.append(m)
    return res


def vrais_minimaux(t, n):
    N = 1 << n; vrais = [p for p in range(N) if t >> p & 1]
    return [p for p in vrais if not any(q != p and q & p == q for q in vrais)]


def choix(t, n):
    """I(f) : réunion d'une famille maximale d'ensembles forçants de taille ≤ 2 deux à deux disjoints
    (la première dans l'ordre d'énumération)."""
    pris = 0; nombre = 0
    for m in forcants(t, n):
        if not m & pris: pris |= m; nombre += 1
    return pris, nombre


def mineur(t, n, pi, m):
    """f^π(Y) = f(π⁻¹(Y)) pour π : [n] -> [m]."""
    g = 0
    for y in range(1 << m):
        x = sum(1 << i for i in range(n) if y >> pi[i] & 1)
        g |= (t >> x & 1) << y
    return g


def controler(n, sols, tirages_mineurs=None, alea=None):
    bilan = dict(H=0, transversales=0, disjoints=0, choix_borne=0, mineurs=0, mineurs_testes=0, defauts=[])
    for t in sols:
        F2 = forcants(t, n)
        if not F2: bilan["defauts"].append(("H", t)); continue
        bilan["H"] += 1
        # toute paire transversale à deux supports vrais minimaux disjoints force 1
        mins = vrais_minimaux(t, n); ok = True
        for A, B in itertools.combinations(mins, 2):
            if A & B: continue
            for a in range(n):
                for b in range(n):
                    if A >> a & 1 and B >> b & 1 and ((1 << a) | (1 << b)) not in F2: ok = False
        bilan["transversales"] += ok
        if not ok: bilan["defauts"].append(("transversale", t))
        # jamais trois ensembles forçants deux à deux disjoints (toutes tailles)
        tous = forcants(t, n, n); ok = not any(not (a & b or a & c or b & c) for a, b, c in itertools.combinations(tous, 3))
        bilan["disjoints"] += ok
        I, nombre = choix(t, n); ok = 1 <= bin(I).count("1") <= 4 and nombre <= 2 and all(m & I for m in F2)
        bilan["choix_borne"] += ok
        # compatibilité avec les mineurs : π(I(f)) rencontre I(f^π)
        applications = [pi for m in range(1, n + 1) for pi in itertools.product(range(m), repeat=n) if len(set(pi)) == m]
        if tirages_mineurs is not None and len(applications) > tirages_mineurs: applications = alea.sample(applications, tirages_mineurs)
        for pi in applications:
            m = max(pi) + 1; g = mineur(t, n, pi, m); bilan["mineurs_testes"] += 1
            image = 0
            for i in range(n):
                if I >> i & 1: image |= 1 << pi[i]
            Ig, _ = choix(g, m)
            if P.est_polymorphisme(g, m) and not g & 1 and image & Ig: bilan["mineurs"] += 1
            else: bilan["defauts"].append(("mineur", t, pi))
    return bilan


def sans_singleton_vrai(n):
    """Polymorphismes normalisés dont aucun singleton n'est vrai : sont-ils tous « au moins deux parmi cinq coordonnées » ?"""
    base = P.clauses_polymorphisme(n) + [[(1 << i, 0)] for i in range(n)]
    sols = P.resoudre(1 << n, base, combien=10 ** 5); conformes = 0
    for s in sols:
        t = sum(b << i for i, b in enumerate(s)); C = P.essentielles(t, n)
        cm = sum(1 << i for i in C)
        conformes += len(C) == 5 and all((t >> p & 1) == (bin(p & cm).count("1") >= 2) for p in range(1 << n))
    return len(sols), conformes


def instance_sept():
    """Sept variables, un quadruplet par partie de taille quatre : NON pour NAE₄, acceptée par les deux relaxations."""
    non = all(any(len({s >> v & 1 for v in q}) == 1 for q in itertools.combinations(range(7), 4)) for s in range(1 << 7))
    mots = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 1, 1)]
    lin = [sum(w * m[j] for w, m in zip((2, 2, 1, 1, 1), mots)) for j in range(4)]       # marginales × 7
    aff = [sum(w * m[j] for w, m in zip((0, 0, 1, 1, -1), mots)) for j in range(4)]
    return non, lin, aff, sum((0, 0, 1, 1, -1))


if __name__ == "__main__":
    alea = random.Random(78)
    for n in (1, 2, 3, 4, 5):
        sols = P.polymorphismes(n); b = controler(n, sols, tirages_mineurs=None if n <= 4 else 40, alea=alea)
        print(f"arité {n} : {len(sols)} polymorphismes normalisés · H {b['H']} · paires transversales forçantes {b['transversales']} · jamais trois forçants disjoints {b['disjoints']}"
              f" · choix non vide de taille ≤ 4 rencontrant tout forçant {b['choix_borne']} · mineurs compatibles {b['mineurs']}/{b['mineurs_testes']} · défauts {len(b['defauts'])}", flush=True)
    for n in (5, 6, 7):
        total, conformes = sans_singleton_vrai(n)
        print(f"arité {n}, aucun singleton vrai : {total} polymorphismes, dont {conformes} de la forme « au moins deux parmi cinq » (attendu : {len(list(itertools.combinations(range(n), 5)))})", flush=True)
    non, lin, aff, somme = instance_sept()
    print(f"instance à sept variables : NON pour NAE₄ {non} · marginales linéaires ×7 {lin} · marginales affines {aff}, somme des poids {somme}")
