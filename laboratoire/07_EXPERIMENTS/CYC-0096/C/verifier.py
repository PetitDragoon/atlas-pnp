#!/usr/bin/env python3
"""Vérificateur indépendant de ns.py (CYC-0096, C).

  verifier.py cert  fichier.json   : développe sum g_a f_a avec ses propres
        polynômes (dict monôme -> coefficient) et vérifie = 1 exactement sur
        le corps indiqué ; affiche le degré max de g_a f_a et, sur Q, le
        p.p.c.m. des dénominateurs (premiers où le certificat se réduit).
  verifier.py dual  fichier.json   : vérifie lambda(1) = 1 et lambda(mu f_a) = 0
        pour TOUS les monômes mu de degré <= D-1-d (D = 3d par défaut,
        ou (K+2)d-1-d avec K le niveau du témoin), sans aucune réduction par
        graduation : énumération brute de tous les monômes.
"""
import sys, json, itertools, math
from fractions import Fraction

def parse(c):
    return Fraction(c)

def build_f(dims, T, var, r):
    d = len(dims)
    fs = {}
    for a in itertools.product(*[range(n) for n in dims]):
        poly = {}
        for i in range(r):
            m = tuple(sorted(var[(t, a[t], i)] for t in range(d)))
            poly[m] = poly.get(m, 0) + 1
        ta = T.get(a, 0)
        if ta:
            poly[()] = poly.get((), 0) - ta
        fs[a] = poly
    return fs

def load(path):
    D = json.load(open(path))
    var = {tuple(v): int(k) for k, v in D['variables'].items()}
    dims = D['dims']
    if 'T' in D:
        T = {tuple(int(x) for x in k.strip('()').split(',') if x.strip() != ''): int(v)
             for k, v in D['T'].items()}
    else:
        sys.path.insert(0, '.')
        from ns import witness
        T = witness(D['tenseur'])[1]
    p = 0 if D['corps'] == 'Q' else int(D['corps'].split('_')[1])
    return D, var, dims, T, p, D.get('r', 2)

def red(x, p):
    if p == 0:
        return x
    return (x.numerator * pow(x.denominator, p - 2, p)) % p

def cert(path):
    D, var, dims, T, p, r = load(path)
    fs = build_f(dims, T, var, r)
    tot = {}
    deg = 0
    den = 1
    for item in D['certificat']:
        a = tuple(item['a']); mu = tuple(item['mu']); c = parse(item['coef'])
        den = den * c.denominator // math.gcd(den, c.denominator)
        for m, v in fs[a].items():
            mm = tuple(sorted(mu + m))
            tot[mm] = tot.get(mm, 0) + c * v
        deg = max(deg, len(mu) + max(len(m) for m in fs[a]))
    tot = {m: red(Fraction(v), p) for m, v in tot.items()}
    tot = {m: v for m, v in tot.items() if v != 0}
    ok = tot == {(): 1}
    print(path, 'corps', D['corps'], 'sum g f = 1 :', ok, 'degre', deg,
          'termes', len(D['certificat']),
          ('ppcm denominateurs %d' % den) if p == 0 else '')
    return ok

def dual(path):
    D, var, dims, T, p, r = load(path)
    d = len(dims)
    K = D['niveau_K']
    fs = build_f(dims, T, var, r)
    lam = {tuple(it['mono']): red(parse(it['val']), p) for it in D['lambda']}
    if lam.get((), 0) != 1:
        print(path, 'lambda(1) != 1'); return False
    maxdeg_mu = (K + 2) * d - 1 - d        # refute D <= (K+2)d - 1
    nv = len(var)
    count = 0
    for k in range(maxdeg_mu + 1):
        for mu in itertools.combinations_with_replacement(range(nv), k):
            for a, f in fs.items():
                s = 0
                for m, v in f.items():
                    mm = tuple(sorted(mu + m))
                    if mm in lam:
                        s += lam[mm] * v
                if (s if p == 0 else s % p) != 0:
                    print(path, 'ECHEC en', mu, a); return False
                count += 1
    print(path, 'corps', D['corps'], 'temoin dual valide : refute tout certificat de degre <=',
          (K + 2) * d - 1, '(%d produits mu*f_a testes, enumeration brute)' % count)
    return True

if __name__ == '__main__':
    mode = sys.argv[1]
    ok = all((cert if mode == 'cert' else dual)(f) for f in sys.argv[2:])
    sys.exit(0 if ok else 1)
