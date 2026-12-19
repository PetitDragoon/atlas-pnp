"""CYC-0090, rédaction : test « multiple non nul d'un terme élémentaire » pour un vecteur à valeurs dans Q(i).

Caractérisation employée (démontrée dans la démonstration, lemme 1 et sa réciproque) :
v est un multiple non nul d'un terme élémentaire ssi
 (1) son support A est un sous-espace affine non vide ;
 (2) en coordonnées affines t de A (point base a0 = plus petit point, base échelonnée de la direction),
     v(a0 + Bt) / v(a0) = i^{e(t)} avec e(t) dans {0,1,2,3}, et
 (3) l(t) = e(t) mod 2 est une forme linéaire de t, et q(t) = (e(t) - l(t))/2 mod 2 est de degré <= 2.
Le test est contrôlé contre l'énumération littérale de termes.py pour n <= 4 (controles_3bits.py).
"""
from fractions import Fraction


def _quotient_unite(x, a):
    """x / a pour x, a entiers de Gauss ou rationnels de Gauss (couples) ; renvoie l'exposant e si c'est i^e, sinon None."""
    (xr, xi), (ar, ai) = x, a
    n = Fraction(ar * ar + ai * ai)
    re = (xr * ar + xi * ai) / n
    im = (xi * ar - xr * ai) / n
    return {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}.get((re, im))


def _base_direction(A):
    a0 = min(A)
    D = sorted(a ^ a0 for a in A)
    base = []
    espace = {0}
    for d in D:
        if d not in espace:
            base.append(d)
            espace |= {s ^ d for s in espace}
    return a0, base, espace


def _degre_anf(f, k):
    """Degré de la forme normale algébrique de f : F_2^k -> F_2 (liste de 2^k bits)."""
    c = list(f)
    for i in range(k):
        for z in range(2 ** k):
            if (z >> i) & 1:
                c[z] ^= c[z ^ (1 << i)]
    deg = -1
    for z in range(2 ** k):
        if c[z]:
            deg = max(deg, bin(z).count("1"))
    return deg


def est_multiple_de_terme(vec, reel=False):
    """vec : liste de couples (re, im) (entiers ou Fractions), indexée par les points de F_2^n."""
    A = [z for z, x in enumerate(vec) if x != (0, 0) and x != (Fraction(0), Fraction(0))]
    A = [z for z in A if not (vec[z][0] == 0 and vec[z][1] == 0)]
    if not A:
        return False
    Aset = set(A)
    a0, base, espace = _base_direction(A)
    if len(espace) != len(A) or any((a0 ^ d) not in Aset for d in espace):
        return False
    k = len(base)
    e = []
    for t in range(2 ** k):
        z = a0
        for i in range(k):
            if (t >> i) & 1:
                z ^= base[i]
        ex = _quotient_unite(vec[z], vec[a0])
        if ex is None:
            return False
        e.append(ex)
    l = [x & 1 for x in e]
    # l linéaire : l(t) = somme des l(e_i) t_i
    for t in range(2 ** k):
        s = 0
        for i in range(k):
            if (t >> i) & 1:
                s ^= l[1 << i]
        if s != l[t]:
            return False
    if reel and any(l):
        return False
    q = [((x - y) // 2) & 1 for x, y in zip(e, l)]
    if k > 0 and _degre_anf(q, k) > 2:
        return False
    if reel:
        # coefficient réel : v(a0) réel
        if vec[a0][1] != 0:
            return False
    return True
