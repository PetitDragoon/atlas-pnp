"""CYC-0082, explorateur A : expérience reproductible (R6).

Reproduit, avec la bibliothèque standard et les solveurs installés :
  1. R2 : recompte aux arités 3 à 6, unates, majorité (r2_recompte.py) ;
  2. R3 : influences de toutes les symétries aux arités 5 et 6, mineurs 2-à-1, exemples limites
     (r3_mesures.py) ;
  3. symétries symétriques (fonctions du poids) aux arités impaires 3 à 33 (symetriques.py) ;
  4. lemme de la diagonale et lemme de la partition en trois, contrôlés sur toutes les symétries
     d'arité 5 et 6 ;
  5. requêtes SAT d'influence maximale et totale aux arités 7 et 8 (témoins recontrôlés par
     noyau.est_symetrie, parcours direct des 6^n matrices).

    python3 -B experience.py            # étapes 1 à 4 (environ 3 minutes)
    python3 -B experience.py --sat      # ajoute l'étape 5 (environ 10 minutes)
"""
import os, subprocess, sys, itertools
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import noyau as K


def lancer(*args):
    print(f"\n### python3 -B {' '.join(args)}", flush=True)
    subprocess.run([sys.executable, "-B", *args], cwd=ICI, check=False)


def lemmes():
    """Contrôle des deux lemmes démontrés sur toutes les symétries d'arité 5 et 6."""
    from r2_recompte import enumerer_brut, enumerer_propagation
    _, f5 = enumerer_brut(5)
    _, _, s6 = enumerer_propagation(6)
    f6 = [K.valeurs_depuis_modele(s, 6) for s in s6]
    for n, fs in ((5, f5), (6, f6)):
        plein = (1 << n) - 1
        # partition en trois : aucune partition de [n] en trois parties de valeur 1
        viol = 0
        for f in fs:
            for c in itertools.product(range(3), repeat=n):
                S = [sum(1 << i for i in range(n) if c[i] == t) for t in range(3)]
                if all(f[s] for s in S):
                    viol += 1
                    break
        # tranches : densité de f sur la tranche k >= 1/5 pour 4n/9 <= k < n/2
        tr = []
        for k in range(n + 1):
            if 9 * k >= 4 * n and 2 * k < n:
                pts = [x for x in range(1 << n) if bin(x).count("1") == k]
                tr.append((k, min(sum(f[x] for x in pts) / len(pts) for f in fs)))
        print(f"arité {n} : symétries violant le lemme de la partition en trois : {viol} ; "
              f"plus petite densité sur les tranches [4n/9, n/2) : {tr}", flush=True)


if __name__ == "__main__":
    lancer("r2_recompte.py")
    lancer("r3_mesures.py")
    lancer("symetriques.py", "33")
    print("\n### lemmes", flush=True)
    lemmes()
    if "--sat" in sys.argv:
        lancer("sat_influence.py", "7")
        lancer("requete_influence.py", "8", "19", "kissat", "1200")
        lancer("sat_influence_totale.py", "7", "96", "kissat", "1200")
