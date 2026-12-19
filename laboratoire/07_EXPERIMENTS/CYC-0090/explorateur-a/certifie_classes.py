"""Certificat complet du rang (<= 4 trouvé, ou > 4 prouvé) pour les classes
de contractions Psi_s de C_2^{(x)3} que scan_contr3.py n'a pas résolues dans
son budget.  Recherche exhaustive de rang4_3bits.rank_gt4 (aucune symétrie)."""
import ast
import sys
import time
from stab import to_gauss
from scan_contr3 import psi_of
import rang4_3bits as R4

if __name__ == "__main__":
    src = open(sys.argv[1]).read().splitlines()
    line = next(l for l in src if l.startswith("classes à certifier :"))
    classes = ast.literal_eval(line.split(":", 1)[1].strip())
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    print(f"{len(classes)} classes à certifier", flush=True)
    for s in classes:
        psi = psi_of(to_gauss(s))
        t0 = time.time()
        r, w = R4.rank_gt4(psi, procs, log=lambda m: None)
        lab = f"RANG {r}" if r <= 4 else "RANG >= 5 (certifié)"
        print(f"s = {s} : Psi_s = {psi} : {lab} ; écriture {w} ; {time.time()-t0:.0f} s", flush=True)
