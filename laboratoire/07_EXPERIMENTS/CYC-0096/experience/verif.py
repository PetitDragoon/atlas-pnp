"""CYC-0096 · expérience : vérification indépendante du solveur.

- Les tenseurs sont redéfinis ici, sans passer par ns.py.
- Les variables sont nommées (t, a, i) et numérotées autrement que dans ns.py : k = (n_1+...+n_{t-1} + a) * r + i.
- verifier_certificat : développe sum g_alpha f_alpha monôme par monôme en arithmétique exacte
  (Fraction sur Q, entiers mod p sinon), exige la somme 1 et max deg(g_alpha f_alpha) <= D.
- ecrire_dual : écrit le fichier lu par verif_dual.c, qui énumère TOUS les monômes m de degré
  <= D-1-d en toutes les variables, pour toutes les équations, sans graduation ni symétrie.
"""

from fractions import Fraction
from itertools import product
import json
import subprocess
import os

ICI = os.path.dirname(os.path.abspath(__file__))


def tenseur_v(nom):
    def diag(n, d):
        return (n,) * d, {(a,) * d: 1 for a in range(n)}
    if nom == "I3":
        return diag(3, 2)
    if nom == "I4":
        return diag(4, 2)
    if nom == "I5":
        return diag(5, 2)
    if nom == "U3":
        return diag(3, 3)
    if nom in ("W", "Wc"):
        fmt = (2, 2, 2) if nom == "W" else (2, 2, 3)
        return fmt, {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if nom == "S":
        # e1e1e1 + e2e2e2 + (e1+e2)(e1+e2)e3, calculé entrée par entrée
        T = {}
        for a in range(2):
            for b in range(2):
                v = (1 if (a, b) == (0, 0) else 0, 1 if (a, b) == (1, 1) else 0, 1)
                for c in range(3):
                    if v[c]:
                        T[(a, b, c)] = v[c]
        return (2, 2, 3), T
    if nom[0] == "W" and nom[1:].isdigit():
        d = int(nom[1:])
        return (2,) * d, {tuple(1 if s == t else 0 for s in range(d)): 1 for t in range(d)}
    raise ValueError(nom)


class Numerotation:
    def __init__(self, fmt, r):
        self.fmt, self.r, self.d = tuple(fmt), r, len(fmt)
        self.N = r * sum(fmt)

    def k(self, t, a, i):
        return (sum(self.fmt[:t]) + a) * self.r + i


def reduire(x, p):
    if p == 0:
        return Fraction(x)
    return x % p


def lire_coef(s, p):
    if p == 0:
        return Fraction(s)
    return int(s) % p


def equations(fmt, T, p, r):
    """f_alpha comme dict (monôme en tuple trié d'indices -> coeff)."""
    nu = Numerotation(fmt, r)
    eqs = {}
    for al in product(*[range(n) for n in fmt]):
        f = {}
        for i in range(r):
            mon = tuple(sorted(nu.k(t, a, i) for t, a in enumerate(al)))
            f[mon] = reduire(1, p)
        c = reduire(T.get(al, 0), p)
        if c:
            f[()] = -c
        eqs[al] = f
    return nu, eqs


def mul(m1, m2):
    return tuple(sorted(m1 + m2))


def verifier_certificat(nom_ou_fmtT, p, r, D, cert_json):
    """cert_json : {"alpha": [[coef, [[t,a,i],...]], ...]} (monômes en listes de variables avec répétition)."""
    if isinstance(nom_ou_fmtT, str):
        fmt, T = tenseur_v(nom_ou_fmtT)
    else:
        fmt, T = nom_ou_fmtT
    nu, eqs = equations(fmt, T, p, r)
    total = {}
    degmax = 0
    nterm = 0
    for cle, termes in cert_json.items():
        al = tuple(int(x) for x in cle.split(","))
        g = {}
        for coef, vars_ in termes:
            mon = tuple(sorted(nu.k(t, a, i) for t, a, i in vars_))
            g[mon] = g.get(mon, 0) + lire_coef(coef, p)
        for mg, cg in g.items():
            if p:
                cg %= p
            if not cg:
                continue
            nterm += 1
            for mf, cf in eqs[al].items():
                u = mul(mg, mf)
                degmax = max(degmax, len(u))
                v = total.get(u, 0) + cg * cf
                if p:
                    v %= p
                if v:
                    total[u] = v
                else:
                    total.pop(u, None)
    ok = (total == {(): reduire(1, p)}) and degmax <= D
    return ok, degmax, nterm


def ecrire_dual(nom_ou_fmtT, p, r, Dm1, L_json, chemin):
    """Écrit le fichier d'entrée de verif_dual.c. Dm1 = D-1 : on contrôle deg m <= Dm1 - d.
    L_json : liste de [valeur, [[t,a,i],...]]."""
    if isinstance(nom_ou_fmtT, str):
        fmt, T = tenseur_v(nom_ou_fmtT)
    else:
        fmt, T = nom_ou_fmtT
    nu, eqs = equations(fmt, T, 0, r)  # coefficients entiers ; réduits mod p par le programme C
    d = len(fmt)
    K = Dm1 - d
    vals = []
    for v, vars_ in L_json:
        e = [0] * nu.N
        for t, a, i in vars_:
            e[nu.k(t, a, i)] += 1
        vals.append((lire_coef(v, p), e))
    if p == 0:
        den = 1
        for v, _ in vals:
            den = den * v.denominator // gcd(den, v.denominator)
        ivals = [(int(v * den), e) for v, e in vals]
    else:
        ivals = [(int(v), e) for v, e in vals]
    with open(chemin, "w") as fh:
        fh.write(f"{nu.N} {K} {p}\n{len(eqs)}\n")
        for al, f in eqs.items():
            fh.write(f"{len(f)}\n")
            for mon, c in f.items():
                e = [0] * nu.N
                for k in mon:
                    e[k] += 1
                fh.write(str(int(c)) + " " + " ".join(map(str, e)) + "\n")
        fh.write(f"{len(ivals)}\n")
        for v, e in ivals:
            fh.write(str(v) + " " + " ".join(map(str, e)) + "\n")


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lancer_dual(chemin):
    exe = os.path.join(ICI, "bin", "verif_dual")
    out = subprocess.run([exe, chemin], capture_output=True, text=True)
    return out.returncode == 0, out.stdout.strip()
