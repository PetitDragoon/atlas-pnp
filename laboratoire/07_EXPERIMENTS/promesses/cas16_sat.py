"""Cas nº 16 par un solveur SAT externe (CaDiCaL ou Kissat) : même codage que cas16.py, écrit au
format DIMACS. Question posée : existe-t-il un polymorphisme plié et idempotent de (A, OU_5), d'arité n,
sans affectation fixante de taille t ?

    python3 -B laboratoire/07_EXPERIMENTS/promesses/cas16_sat.py 8 4 [cadical|kissat] [dossier]

Variable DIMACS p // 2 pour chaque point pair non nul p (pliage sur le premier bit).
"""
import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cas16 as C


def dimacs(n, t):
    base = C.clauses_polymorphisme(n)
    toutes = base + C.clauses_sans_fixation(n, t)
    lignes = [f"p cnf {(1 << (n - 1)) - 1} {len(toutes)}"]
    for c in toutes:
        lignes.append(" ".join(str(v // 2 if b else -(v // 2)) for v, b in c) + " 0")
    return len(base), len(toutes), "\n".join(lignes) + "\n"


def lire_modele(sortie, n):
    vrai = set()
    for ligne in sortie.splitlines():
        if ligne.startswith("v "):
            vrai.update(int(x) for x in ligne[2:].split() if int(x) > 0)
    return {2 * k: int(k in vrai) for k in range(1, 1 << (n - 1))}


def verifier(sol, n, t):
    """Contrôle du témoin par le code de cas16.py, sans le solveur."""
    return all(any(sol[v] == b for v, b in c) for c in C.clauses_polymorphisme(n) + C.clauses_sans_fixation(n, t))


if __name__ == "__main__":
    n, t = int(sys.argv[1]), int(sys.argv[2])
    solveur = sys.argv[3] if len(sys.argv) > 3 else "cadical"
    dossier = sys.argv[4] if len(sys.argv) > 4 else "."
    t0 = time.time(); nb, total, texte = dimacs(n, t); t1 = time.time()
    chemin = os.path.join(dossier, f"cas16-n{n}-t{t}.cnf")
    with open(chemin, "w") as f: f.write(texte)
    r = subprocess.run([solveur, "-q", chemin], capture_output=True, text=True)
    verdict = {10: "TÉMOIN", 20: "aucun"}.get(r.returncode, f"code {r.returncode}")
    print(f"arité {n}, taille {t}, {solveur} : {nb} clauses de préservation, {total} en tout ({t1 - t0:.0f} s) ; "
          f"polymorphisme sans affectation fixante de taille {t} : {verdict} ({time.time() - t1:.0f} s)", flush=True)
    if r.returncode == 10:
        sol = lire_modele(r.stdout, n)
        par_poids = {}
        for p in range(1 << n): par_poids.setdefault(bin(p).count("1"), set()).add(C.valeur(sol, p, n))
        print("   témoin recontrôlé :", verifier(sol, n, t), "· symétrique :", all(len(v) == 1 for v in par_poids.values()),
              "· valeurs par poids :", {k: sorted(v) for k, v in sorted(par_poids.items())}, flush=True)
