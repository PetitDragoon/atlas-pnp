"""Symétries du cas nº 16 qui ne dépendent que du poids (fonctions symétriques), à toute arité n.

Une fonction symétrique pliée idempotente est un profil g : {0..n} -> {0,1}, g(0)=0, g(n-k)=1-g(k).
C'est une symétrie ssi, pour toute composition (s_1..s_6) de n (tailles des classes de colonnes),
les cinq poids de lignes w_j = somme des s_a avec A[a][j] = 1 ne vérifient pas g(w_j) = 0 pour tout j.

    python3 -B symetriques.py NMAX      # liste, par arité, tous les profils admissibles (SAT si besoin)
"""
import os, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for r in compositions(n - a, k - 1):
            yield (a,) + r


def quintuplets_poids(n):
    """Ensemble des quintuplets (w_1..w_5) réalisables à l'arité n."""
    res = set()
    for s in compositions(n, 6):
        res.add(tuple(sum(s[a] for a in range(6) if K.LETTRE[a][j]) for j in range(5)))
    return res


def var_profil(k, n):
    """Littéral de « g(k) = 1 » : variables 1..floor((n-1)/2) pour k < n/2 ; g(n/2) impossible si n pair
    (pliage : g(n/2) = 1 - g(n/2)) -> renvoie None (contradiction)."""
    if k == 0:
        return False
    if k == n:
        return True
    if 2 * k == n:
        return None
    if 2 * k < n:
        return k
    return -(n - k)


def profils(n, tous=True):
    """Profils admissibles (liste de listes g[0..n]). Arité impaire seulement (pliage symétrique)."""
    if n % 2 == 0:
        return []
    m = (n - 1) // 2
    cl = set()
    for w in quintuplets_poids(n):
        lits = set()
        vraie = False
        for k in w:
            l = var_profil(k, n)
            if l is True:
                vraie = True
                break
            if l is not False:
                lits.add(l)
        if vraie or any(-l in lits for l in lits):
            continue
        cl.add(frozenset(lits))
    sols = []
    for masque in range(1 << m):
        vrai = {k for k in range(1, m + 1) if masque >> (k - 1) & 1}
        if all(any((l > 0 and l in vrai) or (l < 0 and -l not in vrai) for l in c) for c in cl):
            g = [0] * (n + 1)
            for k in range(n + 1):
                if 2 * k < n:
                    g[k] = 1 if k in vrai else 0
                else:
                    g[k] = 1 - (1 if (n - k) in vrai else 0) if k != n else 1
            g[0] = 0
            sols.append(g)
            if not tous:
                break
    return sols


def profil_admissible(g, n):
    """Contrôle direct d'un profil par toutes les compositions."""
    for w in quintuplets_poids(n):
        if all(g[k] == 0 for k in w):
            return False
    return True


if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 31
    for n in range(3, NMAX + 1, 2):
        t0 = time.time()
        if (n - 1) // 2 > 22:
            print(f"arité {n} : trop de profils pour l'énumération brute", flush=True)
            continue
        ps = profils(n)
        print(f"arité {n} : {len(ps)} profils symétriques admissibles ({time.time() - t0:.1f} s)", flush=True)
        for g in ps[:6]:
            print("    ", "".join(map(str, g)), "contrôle :", profil_admissible(g, n), flush=True)


def existe_profil_sat(n, solveur="cadical"):
    """Même question par un solveur externe (arités où l'énumération des 2^m profils est trop longue).
    Renvoie None (aucun profil) ou le profil trouvé, recontrôlé par profil_admissible."""
    import subprocess, tempfile
    m = (n - 1) // 2
    cl = set()
    for w in quintuplets_poids(n):
        lits = set(); vraie = False
        for k in w:
            l = var_profil(k, n)
            if l is True: vraie = True; break
            if l is not False: lits.add(l)
        if vraie or any(-l in lits for l in lits): continue
        cl.add(frozenset(lits))
    chemin = os.path.join(tempfile.mkdtemp(prefix="cyc82a-sym-"), "s.cnf")
    with open(chemin, "w") as fh:
        fh.write(f"p cnf {m} {len(cl)}\n")
        for c in cl:
            fh.write(" ".join(map(str, c)) + " 0\n")
    r = subprocess.run([solveur, "-q", chemin], capture_output=True, text=True)
    if r.returncode == 20:
        return None
    vrai = set()
    for ligne in r.stdout.splitlines():
        if ligne.startswith("v "):
            vrai.update(int(t) for t in ligne[2:].split() if int(t) > 0)
    g = [0] * (n + 1)
    for k in range(1, n + 1):
        g[k] = (1 if k in vrai else 0) if 2 * k < n else (1 - (1 if (n - k) in vrai else 0) if k < n else 1)
    assert profil_admissible(g, n)
    return g
