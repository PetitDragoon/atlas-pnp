"""CYC-0091, expérimentateur, E4 : le dual G* de la quadrangulation et Tseitin modulo 2.

  python3 -B e4_dual.py coupes KMAX RMAX     -> E4(a), coupes équilibrées exactes (e4_coupe)
  python3 -B e4_dual.py tseitin k r [limite] [relache] -> E4(b), degré de Tseitin (e4_tseitin)
  python3 -B e4_dual.py algebre k r p dmax   -> E4(b), contrôle par élimination de Gauss
                                                générique sur F_p (petits cas)

Charges. On oriente chaque arête de G de son plus petit indice vers son plus grand. Une
3-coloration c donne y_e = +1 si le pas c(v) - c(u) (mod 3) le long de l'orientation de
référence vaut +1, -1 sinon. Le long d'une face Q parcourue dans l'ordre de C, le produit
des quatre pas vaut +1 (deux montants, deux descendants) ; donc prod_{e in Q} y_e =
(-1)^{charge_Q}, charge_Q = nombre de côtés de Q parcourus contre la référence. La somme des
charges est congrue au nombre d'arêtes cohérentes (une arête cohérente est parcourue une fois
contre la référence, une incohérente zéro ou deux fois), soit n(2r-1), impair.
"""
import os
import subprocess
import sys
from itertools import combinations

from faces import faces, cotes_orientes

ICI = os.path.dirname(os.path.abspath(__file__))


def dual(k, r):
    n, N, E, F = faces(k, r)
    eid = {e: i for i, e in enumerate(E)}
    fe = []          # arêtes de chaque face
    charge = []
    for (_, _, _, cyc) in F:
        ids, ch = [], 0
        for (u, v) in cotes_orientes(cyc):
            ids.append(eid[tuple(sorted((u, v)))])
            if u > v:
                ch += 1
        fe.append(ids)
        charge.append(ch % 2)
    deux = {}
    for q, ids in enumerate(fe):
        for e in ids:
            deux.setdefault(e, []).append(q)
    aretes_duales = [tuple(deux[e]) for e in range(len(E))]
    assert all(len(t) == 2 for t in aretes_duales)
    return n, F, E, fe, charge, aretes_duales


def ordre_colonnes(k, r, F):
    """Colonne j = (B_j, D_{1,j}, ..., T_j) ; on commence par la colonne 0."""
    n = 2 * k + 1
    pos = {(t, i, j): q for q, (t, i, j, _) in enumerate(F)}
    ordre = []
    for j in range(n):
        ordre.append(pos[("B", 0, j)])
        for i in range(1, r):
            ordre.append(pos[("D", i, j)])
        ordre.append(pos[("T", r, j)])
    return ordre


def ordre_niveaux(k, r, F):
    """Niveau par niveau (B, puis D_1, ..., puis T), j croissant."""
    return list(range(len(F)))


def coupes(kmax, rmax):
    exe = os.path.join(ICI, "bin", "e4_coupe")
    print("| (k,r) | |V(G*)| | min(k,r) | g | coupe équilibrée min (|S|, |S^c| > V/4) | bissection min | frontière DP |")
    print("|---|---|---|---|---|---|---|")
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            n, F, E, fe, charge, ad = dual(k, r)
            V = len(F)
            best = None
            for ordf in (ordre_colonnes, ordre_niveaux):
                ordre = ordf(k, r, F)
                entree = f"{V} {len(ad)}\n" + "\n".join(f"{a} {b}" for a, b in ad) + "\n" + " ".join(map(str, ordre)) + "\n"
                pr = subprocess.run([exe], input=entree, capture_output=True, text=True)
                if pr.returncode != 0:
                    continue
                lignes = pr.stdout.split("\n")
                fm = int(lignes[0].split()[1])
                cut = {}
                for l in lignes[1:]:
                    if l.strip():
                        s, c = map(int, l.split())
                        cut[s] = c
                if best is None or fm < best[0]:
                    best = (fm, cut)
                break  # le premier ordre qui passe suffit (résultat exact)
            fm, cut = best
            eq = min(c for s, c in cut.items() if 4 * s > V and 4 * (V - s) > V)
            arg = [s for s, c in cut.items() if 4 * s > V and 4 * (V - s) > V and c == eq]
            bis = cut[V // 2]
            g = min(2 * k + 1, 2 * r + 3)
            print(f"| ({k},{r}) | {V} | {min(k, r)} | {g} | {eq} (|S| = {arg[0]}..{arg[-1]}) | {bis} | {fm} |", flush=True)


def tseitin(k, r, limite=300000000, seul=None):
    n, F, E, fe, charge, ad = dual(k, r)
    assert sum(charge) % 2 == 1, "somme des charges paire"
    exe = os.path.join(ICI, "bin", "e4_tseitin")
    entree = f"{len(F)} {len(E)}\n" + "\n".join(" ".join(map(str, ids)) for ids in fe) + "\n"
    pr = subprocess.run([exe, str(limite)] + ([seul] if seul else []), input=entree, capture_output=True, text=True)
    print(f"G*_{{{k},{r}}} : {len(F)} faces, {len(E)} arêtes, somme des charges = {sum(charge)} (impaire)")
    print(pr.stdout.strip())
    if pr.stderr:
        print(pr.stderr.strip())


def algebre(k, r, p, dmax):
    """Élimination de Gauss générique sur F_p, sans la réduction aux chemins.
    Monômes multilinéaires = ensembles d'arêtes (entiers). Lignes : pour |M| <= d-4 et chaque
    face Q, chi_{M xor Q} - s_Q chi_M  (s_Q = (-1)^charge mod p). Réfutation ssi 1 est engendré."""
    n, F, E, fe, charge, ad = dual(k, r)
    nE = len(E)
    fmask = []
    for ids in fe:
        m = 0
        for e in ids:
            m ^= 1 << e
        fmask.append(m)
    sgn = [(p - 1) if c else 1 for c in charge]
    for d in range(4, dmax + 1):
        piv = {}  # colonne de tête (la plus grande selon (popcount, valeur)) -> ligne dict normalisée
        trouve = False
        cle = lambda m: (bin(m).count("1"), m)
        nlig = 0
        for t in range(0, d - 3):
            for comb in combinations(range(nE), t):
                M = 0
                for e in comb:
                    M |= 1 << e
                for q in range(len(fe)):
                    row = {}
                    a = M ^ fmask[q]
                    row[a] = (row.get(a, 0) + 1) % p
                    row[M] = (row.get(M, 0) - sgn[q]) % p
                    row = {c: v for c, v in row.items() if v}
                    nlig += 1
                    while row:
                        h = max(row, key=cle)
                        if h in piv:
                            f = row[h]
                            for c, v in piv[h].items():
                                row[c] = (row.get(c, 0) - f * v) % p
                                if row[c] == 0:
                                    del row[c]
                        else:
                            inv = pow(row[h], p - 2, p)
                            piv[h] = {c: v * inv % p for c, v in row.items()}
                            if h == 0:
                                trouve = True
                            break
                    if trouve:
                        break
                if trouve:
                    break
            if trouve:
                break
        print(f"G*_{{{k},{r}}} F_{p} degré {d} (convention stricte) : lignes={nlig} rang={len(piv)} réfutation={'OUI' if trouve else 'non'}", flush=True)
        if trouve:
            return d
    return None


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "coupes":
        coupes(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "tseitin":
        tseitin(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 300000000,
                sys.argv[5] if len(sys.argv) > 5 else None)
    elif mode == "algebre":
        algebre(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
