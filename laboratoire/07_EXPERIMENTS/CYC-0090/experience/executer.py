# -*- coding: utf-8 -*-
"""Lance la recherche exhaustive exacte pour une cible de l'énoncé et imprime chaque écriture
trouvée, vérifiée point par point, avec ses termes nommés quand c'est possible.

  python3 -B executer.py C2xC2 3     (E2, E3)
  python3 -B executer.py Psi 3       (E4)
  python3 -B executer.py E5 3        (E5)
  python3 -B executer.py E6 3        (E6)
  python3 -B executer.py E7 4        (E7)
"""
import sys
import time

import recherche
from nommer import nommer
from termes import cible, representer, texte_q, verifier_somme

if __name__ == "__main__":
    nom, rmax = sys.argv[1], int(sys.argv[2])
    n, f = cible(nom)
    print("Cible %s sur F_2^%d ; valeurs aux points 0..%d : %s" % (nom, n, (1 << n) - 1,
                                                                [z[0] if z[1] == 0 else z for z in f]))
    sys.stdout.flush()
    t0 = time.time()
    res = recherche.lancer(n, f, rmax, procs=12, journal=lambda s: (print(s), sys.stdout.flush()))
    E, V = recherche.E, recherche.V
    for r in sorted(res):
        print("Niveau r=%d : %d ecriture(s)" % (r, len(res[r])))
        for idxs, co in res[r]:
            G = [V[i] for i in idxs]
            if co is None:
                st, co = representer(f, G)
            ok = verifier_somme(f, G, co)
            morceaux = []
            for c, i in zip(co, idxs):
                nm = nommer(E[i], c) if n == 4 else None
                brut = "".join("." if e < 0 else str(e) for e in E[i])
                if nm:
                    morceaux.append("%s * %s  [terme %d = %s]" % (texte_q(nm[1]), nm[0], i, brut))
                else:
                    morceaux.append("%s * [terme %d = %s]" % (texte_q(c), i, brut))
            print("   f = " + "  +  ".join(morceaux) + "   ; verification sur les %d points : %s"
                  % (len(f), "OK" if ok else "ECHEC"))
    print("Temps total %.1f s" % (time.time() - t0))
