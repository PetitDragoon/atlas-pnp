"""CYC-0098 · expérimentateur · conversion des pièces des explorateurs au format canonique.

Format canonique d'un certificat (lu par vcert.c) :
    n N p D nb
    i j c d v1 ... vd
Format canonique d'un témoin (lu par temoin.py et brut.c) :
    n N p Dp taille          (Dp : le témoin est défini sur les monômes de degré <= Dp,
                               il interdit tout certificat de degré Dp)
    valeur d v1 ... vd
Variables : x_{i,k} -> i*n + k ; y_{k,j} -> N*n + k*N + j.

Les convertisseurs ne calculent rien : ils renomment les variables. Seule exception, le
certificat homogène de C (Z_11^e ∈ J) est traduit en certificat ordinaire par la formule
g_ij = a_ij (i != j), g_tt = b_t (t >= 2), g_11 = -(1 + Z_11 + ... + Z_11^(e-1)) - sum_t b_t,
et le témoin « pigeons » de C est relevé puis déshomogénéisé :
L(x^A y^B) = [B = A^T] * l(A) en bidegré (e, e), puis
L'(x^A y^A^T) = L(x^A y^A^T Z_11^(e-d)) pour un monôme de bidegré (d, d), d <= e.
(La normalisation par L(Z_11^e) est omise : le contrôle exige seulement L'(1) != 0.)
Ces deux traductions sont celles de l'exploration C (§ 1) ; le vérificateur les contrôle
ensuite dans le système d'origine, sans rien supposer.

Usage :
  python3 -I conv.py cert-A fichier.json sortie
  python3 -I conv.py cert-B fichier.cert.json[.gz] sortie
  python3 -I conv.py cert-C fichier.txt n p e sortie
  python3 -I conv.py tem-A fichier.json sortie
  python3 -I conv.py tem-B fichier.dual.json sortie        (D du fichier = degré interdit + ... voir B)
  python3 -I conv.py tem-Btxt fichier.txt sortie
  python3 -I conv.py tem-C fichier.txt n p e sortie
"""
import gzip
import json
import sys
from fractions import Fraction
from itertools import product
from math import factorial, lcm


def ouvrir(chemin):
    return gzip.open(chemin, "rt") if chemin.endswith(".gz") else open(chemin)


def indice(t, a, b, n, N):
    if t == "x":
        assert 0 <= a < N and 0 <= b < n, (t, a, b)
        return a * n + b
    assert t == "y" and 0 <= a < n and 0 <= b < N, (t, a, b)
    return N * n + a * N + b


def nom_A(s, n, N):
    t = s[0]
    if "." in s:
        a, b = s[1:].split(".")
    else:
        a, b = s[1], s[2]
    return indice(t, int(a), int(b), n, N)


def ecrire_cert(sortie, n, N, p, D, termes):
    with open(sortie, "w") as fh:
        fh.write(f"{n} {N} {p} {D} {len(termes)}\n")
        for i, j, c, m in termes:
            fh.write(f"{i} {j} {c} {len(m)}" + "".join(f" {v}" for v in m) + "\n")
    print(f"{sortie} : {len(termes)} termes, n={n} N={N} p={p} D={D}")


def ecrire_tem(sortie, n, N, p, Dp, vals):
    # vals : liste (monôme, Fraction) ; sur Q, mise à l'échelle entière
    if p == 0:
        den = 1
        for _, c in vals:
            den = lcm(den, Fraction(c).denominator)
        vals = [(m, int(Fraction(c) * den)) for m, c in vals]
    else:
        out = []
        for m, c in vals:
            c = Fraction(c)
            v = (c.numerator * pow(c.denominator, -1, p)) % p
            out.append((m, v))
        vals = out
    vals = [(m, c) for m, c in vals if c]
    with open(sortie, "w") as fh:
        fh.write(f"{n} {N} {p} {Dp} {len(vals)}\n")
        for m, c in vals:
            fh.write(f"{c} {len(m)}" + "".join(f" {v}" for v in m) + "\n")
    print(f"{sortie} : support {len(vals)}, n={n} N={N} p={p} Dp={Dp}")


def cert_A(chemin, sortie):
    d = json.load(ouvrir(chemin))
    n, N, p, D = d["n"], d["N"], d["p"], d["D"]
    termes = [(i, j, c, [nom_A(v, n, N) for v in mono]) for mono, i, j, c in d["certificat"]]
    ecrire_cert(sortie, n, N, p, D, termes)


def cert_B(chemin, sortie):
    d = json.load(ouvrir(chemin))
    n, p, D = d["n"], d["p"], d["D"]
    N = d.get("N", n + 1)
    termes = []
    for g in d["g"]:
        for mono, c in g["termes"]:
            if isinstance(c, list):
                c = Fraction(c[0], c[1])
                assert c.denominator == 1
                c = int(c)
            termes.append((g["i"], g["j"], c, [indice(t, a, b, n, N) for t, a, b in mono]))
    ecrire_cert(sortie, n, N, p, D, termes)


def compositions(t, k):
    if k == 1:
        yield (t,)
        return
    for v in range(t + 1):
        for r in compositions(t - v, k - 1):
            yield (v,) + r


def puissance_Z11(r, n, N):
    """Z_11^r développé : liste (coefficient multinomial, monôme)."""
    out = []
    for ks in compositions(r, n):
        c = factorial(r)
        m = []
        for k, a in enumerate(ks):
            c //= factorial(a)
            m += [0 * n + k] * a + [N * n + k * N + 0] * a
        out.append((c, sorted(m)))
    return out


def exposants_vers_monome(A, B, n, N):
    m = []
    for idx, a in enumerate(A):
        m += [idx] * a
    for idx, b in enumerate(B):
        m += [N * n + idx] * b
    return m


def cert_C(chemin, n, p, e, sortie):
    N = n + 1
    termes = []
    somme_b = []
    for ligne in open(chemin):
        if ligne.startswith("#") or not ligne.strip():
            continue
        A, B, i, j, c = ligne.strip().split(";")
        A = list(map(int, A.split(",")))
        B = list(map(int, B.split(",")))
        i, j, c = int(i), int(j), int(c)
        assert len(A) == N * n and len(B) == n * N
        m = exposants_vers_monome(A, B, n, N)
        if i == j == 0:
            continue  # G_11 = 0
        termes.append((i, j, c, m))
        if i == j:
            somme_b.append((c, m))
    # g_11 = -(1 + Z_11 + ... + Z_11^(e-1)) - sum_t b_t
    for r in range(e):
        for c, m in puissance_Z11(r, n, N):
            termes.append((0, 0, -c, m))
    for c, m in somme_b:
        termes.append((0, 0, -c, m))
    ecrire_cert(sortie, n, N, p, 2 * e, termes)


def tem_A(chemin, sortie):
    d = json.load(ouvrir(chemin))
    n, N, p, D = d["n"], d["N"], d["p"], d["D"]
    vals = []
    for mono, c in d["temoin"]:
        if isinstance(c, list):
            c = Fraction(c[0], c[1])
        elif isinstance(c, str):
            c = Fraction(c)
        vals.append((sorted(nom_A(v, n, N) for v in mono), Fraction(c)))
    ecrire_tem(sortie, n, N, p, D, vals)


def tem_B(chemin, sortie):
    # B : « D » du fichier .dual.json = degré de certificat interdit ; le témoin vit en degré <= D.
    d = json.load(ouvrir(chemin))
    n, p, D = d["n"], d["p"], d["D"]
    N = d.get("N", n + 1)
    vals = []
    for mono, c in d["L"]:
        c = Fraction(c[0], c[1]) if isinstance(c, list) else Fraction(c)
        vals.append((sorted(indice(t, a, b, n, N) for t, a, b in mono), c))
    ecrire_tem(sortie, n, N, p, D, vals)


def tem_Btxt(chemin, sortie):
    # B, texte : en-tête « n p Dm taille [N] », Dm = degré maximal des multiplicateurs ; Dp = Dm + 2.
    fh = open(chemin)
    tete = fh.readline().split()
    n, p, Dm, t = map(int, tete[:4])
    N = int(tete[4]) if len(tete) > 4 else n + 1
    vals = []
    for ligne in fh:
        x = ligne.split()
        if not x:
            continue
        v, d = int(x[0]), int(x[1])
        m = sorted(map(int, x[2:2 + d]))
        assert len(m) == d
        vals.append((m, Fraction(v)))
    assert len(vals) == t
    ecrire_tem(sortie, n, N, p, Dm + 2, vals)


def tem_C(chemin, n, p, e, sortie):
    """Relève le témoin « pigeons » l de C et le déshomogénéise (voir l'en-tête)."""
    N = n + 1
    ell = {}
    for ligne in open(chemin):
        if ligne.startswith("#") or not ligne.strip():
            continue
        conf, val = ligne.split()
        A = [0] * (N * n)
        for k, c in enumerate(conf.split(",")):
            i, a = map(int, c.split(":"))
            if i:
                A[(i - 1) * n + k] = a
        v = int(val) % p if p else int(val)
        if v:
            ell[tuple(A)] = v
    # L'(x^A y^{A^T}) = sum_{a : |a| = e - d} multinome(a) * l(A + a sur la ligne 1)
    vals = {}
    for A, v in ell.items():
        # A est de degré e ; chaque décomposition A = A' + (a sur la ligne 0) donne une contribution à A'
        ligne0 = A[0:n]
        for a in product(*[range(x + 1) for x in ligne0]):
            r = sum(a)
            c = factorial(r)
            for x in a:
                c //= factorial(x)
            A2 = list(A)
            for k in range(n):
                A2[k] -= a[k]
            cle = tuple(A2)
            vals[cle] = vals.get(cle, 0) + c * v
    out = []
    for A, v in vals.items():
        if p:
            v %= p
        if not v:
            continue
        m = []
        for i in range(N):
            for k in range(n):
                a = A[i * n + k]
                m += [i * n + k] * a + [N * n + k * N + i] * a
        out.append((sorted(m), Fraction(v)))
    ecrire_tem(sortie, n, N, p, 2 * e, out)


if __name__ == "__main__":
    mode = sys.argv[1]
    a = sys.argv[2:]
    if mode == "cert-A":
        cert_A(a[0], a[1])
    elif mode == "cert-B":
        cert_B(a[0], a[1])
    elif mode == "cert-C":
        cert_C(a[0], int(a[1]), int(a[2]), int(a[3]), a[4])
    elif mode == "tem-A":
        tem_A(a[0], a[1])
    elif mode == "tem-B":
        tem_B(a[0], a[1])
    elif mode == "tem-Btxt":
        tem_Btxt(a[0], a[1])
    elif mode == "tem-Cformule":
        # témoin « application [n] -> [n+1] » de C (§ 3), écrit au format pigeons puis relevé
        n, p, sortie = int(a[0]), int(a[1]), a[2]
        N = n + 1
        tmp = sortie + ".php"
        with open(tmp, "w") as fh:
            for f in product(range(1, N + 1), repeat=n):
                fh.write(",".join(f"{i}:1" for i in f) + " 1\n")
        tem_C(tmp, n, p, n, sortie)
    elif mode == "tem-C":
        tem_C(a[0], int(a[1]), int(a[2]), int(a[3]), a[4])
    else:
        sys.exit("mode inconnu")
