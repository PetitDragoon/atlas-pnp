"""Spécialiser la sortie du relèvement publié sur le cube. Aucun plan d'interpolation requis."""
from math import comb


def multiplier(a, b, limite):
    c = [0] * limite
    for i, x in enumerate(a):
        for j in range(min(len(b), limite-i)):
            c[i+j] += x * b[j]
    return c


def coefficients(ell):
    """Développement entier de p_ell en base h(Y)=Y²−Y, par divisions moniques."""
    a = [(-1)**i * comb(ell, i) for i in range(ell + 1)]
    b = [comb(ell+i-1, i) for i in range(ell)]
    reste = multiplier(a, b, 2*ell)
    blocs = []
    for _ in range(ell):
        quotient = [0] * (len(reste) - 2)
        for d in range(len(reste)-1, 1, -1):
            quotient[d-2] = reste[d]
            reste[d-1] += reste[d]
        blocs.append(tuple(reste[:2]))
        reste = quotient
    return blocs


def anf_violation(clause):
    """Masques des monômes dans le quotient booléen sur F2."""
    termes = {0}
    for literal in clause:
        v = 1 << (abs(literal)-1)
        nouveaux = set(termes) if literal > 0 else set()
        for s in termes:
            nouveaux.symmetric_difference_update((s | v,))
        termes = nouveaux
    return termes


def specialise(clauses, lignes, n, ell):
    violations = [anf_violation(c) for c in clauses]
    equations = []
    for ligne in lignes:
        termes = set()
        for j, v in enumerate(violations):
            if ligne >> j & 1:
                termes.symmetric_difference_update(v)
        equations.append(termes)
    base = coefficients(ell)
    total = 0
    plus_grand = 0
    for x in range(2**n):
        pol = [1] + [0]*(ell-1)
        valide = True
        for termes in equations:
            y = sum((x & m) == m for m in termes)
            valide &= y % 2 == 0
            h = y*(y-1)
            facteur = [(a+b*y)*h**j for j, (a,b) in enumerate(base)]
            pol = multiplier(pol, facteur, ell)
        poids = sum(pol)
        assert poids % (2**ell) == int(valide)
        plus_grand = max(plus_grand,abs(poids).bit_length())
        total += poids
    return total % (2**ell), plus_grand
