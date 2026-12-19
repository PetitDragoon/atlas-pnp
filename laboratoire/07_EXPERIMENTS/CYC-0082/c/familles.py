"""Essais de familles explicites : compositions de majorités, seuils pondérés, littéraux niés.
Contrôle par le codage SAT « matrice » de cegar.py (et par énumération directe quand n ≤ 8)."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import *
import cegar as G


def table(n, g):
    return [g([(x >> i) & 1 for i in range(n)]) for x in range(1 << n)]


def maj(v): return int(2 * sum(v) > len(v))


def arbre(forme):
    """forme : liste d'arités, de la racine aux feuilles ; ex. [3, 3] = Maj3(Maj3, Maj3, Maj3)."""
    def g(v, f=forme):
        if not f: return v[0]
        k = f[0]; t = len(v) // k
        return maj([g(v[i * t:(i + 1) * t], f[1:]) for i in range(k)])
    n = 1
    for k in forme: n *= k
    return n, g


def controle(f, n):
    cols = G.matrice_violee(f, n)
    ok_sat = cols is None
    if n <= 8:
        ok_dir = est_symetrie_rapide(f, n)[0]
        assert ok_dir == ok_sat
    return ok_sat, cols


if __name__ == "__main__":
    for forme in ([3], [5], [7], [3, 3], [3, 5], [5, 3], [3, 3, 3], [7, 3], [3, 7]):
        n, g = arbre(forme)
        if n > 21: continue
        f = table(n, g); ok, cols = controle(f, n)
        print(f"Maj{'∘Maj'.join(map(str, forme))} (arité {n}) : {'symétrie' if ok else 'non, matrice ' + ' '.join(A_MOTS[k] for k in cols)}", flush=True)
