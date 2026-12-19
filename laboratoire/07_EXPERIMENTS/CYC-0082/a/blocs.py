"""Symétries bloc-symétriques à deux blocs du cas nº 16.

f(x) = g(k1, k2), k1 = poids de x sur le bloc 1 (taille L1), k2 = poids sur le bloc 2 (taille L2).
Pliée : g(L1-k1, L2-k2) = 1 - g(k1, k2) ; idempotente : g(0,0) = 0.
Symétrie ssi pour tout couple (w, v) de quintuplets de poids réalisables sur chaque bloc
(compositions en 6 classes de colonnes), les cinq g(w_j, v_j) ne sont pas tous nuls.

    python3 -B blocs.py L1 L2            # existence (CaDiCaL), témoin recontrôlé
    python3 -B blocs.py grille LMAX      # toutes les paires L1 <= L2 <= LMAX
"""
import os, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from symetriques import quintuplets_poids

DOSSIER = tempfile.mkdtemp(prefix="cyc82a-blocs-")


def variables(L1, L2):
    """Numérote les orbites {(k1,k2), (L1-k1, L2-k2)} ; renvoie lit(k1,k2) -> littéral, True, False ou None."""
    num = {}
    nv = 0
    for k1 in range(L1 + 1):
        for k2 in range(L2 + 1):
            c = (L1 - k1, L2 - k2)
            if (k1, k2) == c:
                continue
            if c in num:
                continue
            if (k1, k2) == (0, 0) or (k1, k2) == (L1, L2):
                continue
            nv += 1
            num[(k1, k2)] = nv

    def lit(k1, k2):
        if (k1, k2) == (0, 0):
            return False
        if (k1, k2) == (L1, L2):
            return True
        if (k1, k2) == (L1 - k1, L2 - k2):
            return None
        if (k1, k2) in num:
            return num[(k1, k2)]
        return -num[(L1 - k1, L2 - k2)]
    return nv, lit


def clauses(L1, L2):
    if L1 % 2 == 0 and L2 % 2 == 0:
        return None, None, None
    nv, lit = variables(L1, L2)
    Q1, Q2 = sorted(quintuplets_poids(L1)), sorted(quintuplets_poids(L2))
    cl = set()
    for w in Q1:
        for v in Q2:
            s = set()
            vraie = False
            for j in range(5):
                l = lit(w[j], v[j])
                if l is True:
                    vraie = True
                    break
                if l is not False:
                    s.add(l)
            if vraie or any(-l in s for l in s):
                continue
            cl.add(frozenset(s))
    return nv, lit, [sorted(c) for c in cl]


def resoudre(nv, cl, extra=(), solveur="cadical"):
    chemin = os.path.join(DOSSIER, "b.cnf")
    allc = list(cl) + list(extra)
    with open(chemin, "w") as fh:
        fh.write(f"p cnf {nv} {len(allc)}\n")
        for c in allc:
            fh.write(" ".join(map(str, c)) + " 0\n")
    r = subprocess.run([solveur, "-q", chemin], capture_output=True, text=True, timeout=600)
    if r.returncode == 20:
        return False
    vrais = set()
    for ligne in r.stdout.splitlines():
        if ligne.startswith("v "):
            vrais.update(int(t) for t in ligne[2:].split() if int(t) > 0)
    return vrais


def profil(L1, L2, lit, vrais):
    g = {}
    for k1 in range(L1 + 1):
        for k2 in range(L2 + 1):
            l = lit(k1, k2)
            g[(k1, k2)] = int(l) if isinstance(l, bool) else (1 if (l > 0) == (abs(l) in vrais) else 0)
    return g


def fonction(g, L1, L2):
    """Table de vérité complète : bloc 1 = coordonnées 0..L1-1."""
    n = L1 + L2
    m1 = (1 << L1) - 1
    return [g[(bin(x & m1).count("1"), bin(x >> L1).count("1"))] for x in range(1 << n)]


def controle_profil(g, L1, L2):
    """Recontrôle indépendant du codage : parcourt tous les couples de quintuplets."""
    Q1, Q2 = quintuplets_poids(L1), quintuplets_poids(L2)
    for w in Q1:
        for v in Q2:
            if all(g[(w[j], v[j])] == 0 for j in range(5)):
                return False
    if g[(0, 0)] != 0:
        return False
    return all(g[(k1, k2)] + g[(L1 - k1, L2 - k2)] == 1 for k1 in range(L1 + 1) for k2 in range(L2 + 1))


def binom_p(L, p):
    from math import comb
    return [comb(L, k) * p ** k * (1 - p) ** (L - k) for k in range(L + 1)]


def influences_blocs(g, L1, L2, p):
    """Influence Inf^(p) d'une coordonnée du bloc 1 et d'une du bloc 2 (p flottant)."""
    b1m, b2 = binom_p(L1 - 1, p), binom_p(L2, p)
    b1, b2m = binom_p(L1, p), binom_p(L2 - 1, p)
    i1 = sum(b1m[k1] * b2[k2] for k1 in range(L1) for k2 in range(L2 + 1) if g[(k1, k2)] != g[(k1 + 1, k2)])
    i2 = sum(b1[k1] * b2m[k2] for k1 in range(L1 + 1) for k2 in range(L2) if g[(k1, k2)] != g[(k1, k2 + 1)])
    return i1, i2


def shapley_blocs(g, L1, L2, pas=2000):
    """Valeur de Shapley d'une coordonnée de chaque bloc (intégrale de Owen, règle de Simpson)."""
    h = 1.0 / pas
    s1 = s2 = 0.0
    for t in range(pas + 1):
        p = t * h
        w = 1 if t in (0, pas) else (4 if t % 2 else 2)
        i1, i2 = influences_blocs(g, L1, L2, p)
        s1 += w * i1
        s2 += w * i2
    return s1 * h / 3, s2 * h / 3


def afficher(g, L1, L2):
    lignes = []
    for k2 in range(L2, -1, -1):
        lignes.append("      k2=%2d  " % k2 + "".join(str(g[(k1, k2)]) for k1 in range(L1 + 1)))
    return "\n".join(lignes)


if __name__ == "__main__":
    if sys.argv[1] == "grille":
        LMAX = int(sys.argv[2])
        for L1 in range(1, LMAX + 1):
            for L2 in range(L1, LMAX + 1):
                if L1 % 2 == 0 and L2 % 2 == 0:
                    continue
                t0 = time.time()
                nv, lit, cl = clauses(L1, L2)
                r = resoudre(nv, cl)
                ok = None
                if r is not False:
                    g = profil(L1, L2, lit, r)
                    ok = controle_profil(g, L1, L2)
                print(f"({L1},{L2}) : {'existe' if r is not False else 'aucune'}"
                      f"{' (recontrôle ' + str(ok) + ')' if ok is not None else ''} [{time.time() - t0:.1f} s]", flush=True)
    else:
        L1, L2 = int(sys.argv[1]), int(sys.argv[2])
        nv, lit, cl = clauses(L1, L2)
        r = resoudre(nv, cl)
        print(f"({L1},{L2}) : {len(cl)} clauses ; {'aucune' if r is False else 'existe'}")
        if r is not False:
            g = profil(L1, L2, lit, r)
            print(afficher(g, L1, L2))
            print("recontrôle profil :", controle_profil(g, L1, L2))
