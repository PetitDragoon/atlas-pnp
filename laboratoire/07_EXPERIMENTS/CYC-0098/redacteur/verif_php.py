# Vérification indépendante d'un témoin du système des pigeons homogène (rédacteur, CYC-0098).
# S = F_p[d_ik] / (d_ik d_jk, i != j), i pigeon dans [m], k trou dans [n] ; r_i = somme_k d_ik.
# Un témoin au degré e est une forme l sur les monômes de degré e de S telle que
#   l(mu * (r_i - r_1)) = 0 pour tout monôme mu de degré e - 1 et tout i,  et  l(r_1^e) != 0.
# Le relèvement L(x^A y^B s^c) = [B = A^T] l(d^A r_1^c) en fait un témoin s^e != 0 dans
# F_p[X, Y, s] / (XY - s I_m) (n termes, m lignes) : voir la démonstration, lemme 3.1.
# Usage : python3 -I verif_php.py temoin.txt n m p e
import gzip, sys
from itertools import product
from math import factorial

fichier, n, m, p, e = sys.argv[1], *map(int, sys.argv[2:6])

def lire(f):
    l = {}
    for ligne in (gzip.open(f, 'rt') if f.endswith('.gz') else open(f)):
        if ligne.startswith('#') or not ligne.strip():
            continue
        conf, val = ligne.split()
        cells = []
        for c in conf.split(','):
            i, a = map(int, c.split(':'))
            cells.append((i - 1, a) if a > 0 else None)  # pigeons 0..m-1
        cle = tuple(cells)
        assert sum(a for c in cells if c for _, a in [c]) == e, "degré"
        l[cle] = int(val) % p
    return l

L = lire(fichier)

def monomes(k, reste):
    """Monômes non nuls de S de degré `reste` sur les trous k..n-1."""
    if k == n:
        if reste == 0:
            yield ()
        return
    for suite in monomes(k + 1, reste):
        yield (None,) + suite
    for i in range(m):
        for a in range(1, reste + 1):
            for suite in monomes(k + 1, reste - a):
                yield ((i, a),) + suite

def fois(mu, i):
    """mu * r_i comme dictionnaire monôme -> coefficient."""
    out = {}
    for k in range(n):
        c = mu[k]
        if c is None:
            nv = (i, 1)
        elif c[0] == i:
            nv = (i, c[1] + 1)
        else:
            continue  # deux pigeons dans le trou k : nul dans S
        mono = mu[:k] + (nv,) + mu[k + 1:]
        out[mono] = out.get(mono, 0) + 1
    return out

def l_de(poly):
    return sum(L.get(mo, 0) * c for mo, c in poly.items()) % p

echecs = 0
nb = 0
for mu in monomes(0, e - 1):
    v1 = l_de(fois(mu, 0))
    for i in range(1, m):
        nb += 1
        if (l_de(fois(mu, i)) - v1) % p:
            echecs += 1
# cible r_1^e : somme sur les compositions de e en n parts, coefficient multinomial
cible = 0
for a in product(range(e + 1), repeat=n):
    if sum(a) != e:
        continue
    coef = factorial(e)
    for t in a:
        coef //= factorial(t)
    mono = tuple((0, t) if t else None for t in a)
    cible = (cible + coef * L.get(mono, 0)) % p
print(f"pigeons n={n} m={m} p={p} e={e} : support {len(L)}, relations contrôlées {nb}, "
      f"échecs {echecs}, l(r_1^e) = {cible} -> {'TÉMOIN VALIDE' if echecs == 0 and cible else 'REJETÉ'}")
