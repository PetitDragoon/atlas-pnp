import sys, time, json
from ns import resoudre
cas = [tuple(map(int, c.split(','))) for c in sys.argv[1].split(';')]
primes = list(map(int, sys.argv[2].split(',')))
dmax = int(sys.argv[3]); lim = float(sys.argv[4])
for (k, r) in cas:
    for p in primes:
        res = []
        for d in range(3, dmax + 1):
            try:
                ok, info = resoudre(k, r, p, d, limite_temps=lim)
            except TimeoutError:
                res.append((d, 'temps')); break
            res.append((d, 'OUI' if ok else 'non', info['lignes'], info['colonnes'], info['rang'], info['temps'], info['groupe']))
            if ok: break
        print(json.dumps({'k': k, 'r': r, 'p': p, 'res': res}), flush=True)
