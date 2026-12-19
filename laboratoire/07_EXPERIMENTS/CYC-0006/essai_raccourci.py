"""Rejouer le raccourci sur deux compteurs où le premier ordre dépasse k."""

import argparse
from pathlib import Path
import random
import subprocess
import sys

from raccourci import selection_certifiee
from regle import selectionner

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0004"))
from encodage_hwb import instance


def essayer(n: int, graine: int, original: bool) -> None:
    _, _, r, s, ext = instance(n)
    f = r + s + ext
    if graine:
        noms = sorted({abs(x) for c in f for x in c})
        rng = random.Random(graine)
        p = dict(zip(noms, rng.sample(noms, len(noms))))
        f = [tuple(p[abs(v)] if v > 0 else -p[abs(v)] for v in rng.sample(c, len(c))) for c in f]
        rng.shuffle(f)
    plan = (selectionner if original else selection_certifiee)(f)
    print(n, graine, len(f), plan.methode, plan.seuil, plan.largeur_induite,
          f"{plan.duree_choix_s:.3f} s", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comparer", action="store_true", help="Tester aussi la règle initiale, plafond 20 s par cas.")
    parser.add_argument("--initial", type=int, nargs=2, metavar=("N", "GRAINE"))
    args = parser.parse_args()
    if args.initial:
        essayer(*args.initial, original=True)
    else:
        for n, graine in ((128, 406), (256, 0)):
            essayer(n, graine, original=False)
            if args.comparer:
                try:
                    subprocess.run([sys.executable, "-B", __file__, "--initial", str(n), str(graine)],
                                   timeout=20, check=True)
                except subprocess.TimeoutExpired:
                    print(n, graine, "règle initiale : plafond de 20 s atteint", flush=True)
