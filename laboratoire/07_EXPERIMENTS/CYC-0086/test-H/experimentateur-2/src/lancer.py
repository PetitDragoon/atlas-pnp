"""Pilote des tirages du proxy Q et de la mesure de saturation P0+R.

Usage : python3 -B lancer.py q|p0 n k1,k2,...  [budget_s]
Graine de chaque point : 20261207 + 1000 n + k (écrite dans la sortie).
Nombre de tirages : un essai pilote estime la part gardée f et le coût d'un
tirage ; on vise 20 000 échantillons gardés, plafonnés par le budget de
temps du point (défaut 90 s).
"""
import json
import subprocess
import sys
import time
import os

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIES = os.path.join(ICI, '..', 'sorties')
BIN = os.path.join(ICI, 'proxy')
BURN, THIN, NT = 50, 1, 12


def run(mode, n, k, ns, seed):
    tab = os.path.join(ICI, '..', 'tables', 'n%d' % n) if n <= 6 else 'none'
    c4 = os.path.join(ICI, '..', 'tables', 'n4')
    cmd = [BIN, mode, str(n), str(k), str(ns), str(seed), str(NT), str(BURN), str(THIN), tab, c4]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    d['commande'] = ' '.join(os.path.relpath(c, ICI) if c.startswith('/') else c for c in cmd)
    return d


def main():
    mode, n = sys.argv[1], int(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(',')]
    budget = float(sys.argv[4]) if len(sys.argv) > 4 else 90.0
    fout = open(os.path.join(SORTIES, 'proxy_%s.jsonl' % mode), 'a')
    for k in ks:
        seed = 20261207 + 1000 * n + k
        t0 = time.time()
        if mode == 'q':
            pilot = run(mode, n, k, 2400, seed + 500000)
            f = max(pilot['n_irr'], 1) / pilot['n_tous']
            per = max(pilot['secondes'], 0.01) / pilot['n_tous']
            ns = int(min(20000 / f * 1.05, budget / per))
            ns = max(ns, 2400)
        else:
            ns = 6000
        d = run(mode, n, k, ns, seed)
        d['mur_s'] = round(time.time() - t0, 2)
        fout.write(json.dumps(d) + '\n')
        fout.flush()
        print(mode, n, k, 'tirages', d['n_tous'], 'gardés', d.get('n_irr'), 'kprime', d['kprime_moy'],
              '%.1f s' % d['secondes'], flush=True)


if __name__ == '__main__':
    main()
