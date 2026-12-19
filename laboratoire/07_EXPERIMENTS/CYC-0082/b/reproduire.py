"""O9 · Reproduction des résultats de l'explorateur B (CYC-0082). Bibliothèque standard, CaDiCaL et Kissat.

    python3 -B reproduire.py          # partie rapide (quelques minutes)
    python3 -B reproduire.py long     # ajoute l'arité 6 complète, les extrêmes SAT aux arités 7 et 8,
                                      # et les blocs (t, t+1) jusqu'à t = 14

Chaque témoin SAT est recontrôlé par un code distinct de celui qui a produit les clauses :
noyau.est_symetrie (parcours en profondeur sans clauses) pour les tables complètes ;
verifie_blocs.recontrole_multiensembles (énumération directe des multiensembles) pour les tables par blocs ;
pour un verdict UNSAT par blocs, chaque clause est rattachée à deux multiensembles reconstruits, et Kissat
résout à nouveau le même système.
"""
import os, subprocess, sys, time

ETAPES_RAPIDES = [
    ["recompte.py"],
    ["majorite_perdue.py"],
    ["exemples.py"],
    ["mesures.py", "5"],
    ["blocs.py", "sym", "3", "25"],
    ["verifie_blocs.py", "4", "5"],
    ["verifie_blocs.py", "6", "7"],
    ["verifie_blocs.py", "7", "8"],
    ["verifie_blocs.py", "7", "8", "nd"],
    ["verifie_blocs.py", "8", "9"],
    ["verifie_blocs.py", "9", "10"],
    ["verifie_blocs.py", "10", "11"],
    ["grille.py", "3", "10", "6"],
    ["majorites_signees.py", "15"],
    ["fixation.py", "7", "3"],
    ["extremes.py", "minmax", "6"],
    ["extremes.py", "maxtot", "6"],
]
ETAPES_LONGUES = [
    ["mesures.py", "6"],
    ["deux_a_un.py"],
    ["extremes.py", "minmax", "7"],
    ["extremes.py", "maxtot", "7"],
    ["cibles.py", "minmax", "8", "19"],
    ["fixation.py", "9", "4"],
    ["blocs.py", "deux", "11", "14"],
]

if __name__ == "__main__":
    etapes = ETAPES_RAPIDES + (ETAPES_LONGUES if len(sys.argv) > 1 and sys.argv[1] == "long" else [])
    for e in etapes:
        t0 = time.time()
        print(f"===== python3 -B {' '.join(e)}", flush=True)
        subprocess.run([sys.executable, "-B"] + e, cwd=os.path.dirname(os.path.abspath(__file__)))
        print(f"----- ({time.time() - t0:.0f} s)", flush=True)
