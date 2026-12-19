"""Réaliser les deux enfants et leur frontière dans un arbre de clauses 3-CNF."""

from itertools import chain
import json


class Circuit:
    """Portes avec sortie fraîche, clauses de largeur au plus trois."""

    def __init__(self, premier):
        self.suivant = premier
        self.clauses = []
        self.zero = self.frais()
        self.clauses.append((-self.zero,))

    def frais(self):
        z = self.suivant
        self.suivant += 1
        return z

    def et(self, a, b):
        z = self.frais()
        self.clauses.extend([(-a, -b, z), (a, -z), (b, -z)])
        return z

    def xor(self, a, b):
        z = self.frais()
        self.clauses.extend([(a, b, -z), (a, -b, z), (-a, b, z), (-a, -b, -z)])
        return z

    def choix(self, s, bas, haut):
        z = self.frais()
        self.clauses.extend([(s, -bas, z), (s, bas, -z), (-s, -haut, z), (-s, haut, -z)])
        return z


def instance(n):
    x = list(range(1, n + 1))
    q = n.bit_length()
    k = list(range(n + 1, n + q + 1))
    r = Circuit(n + q + 1)
    somme = [r.zero] * q
    for bit in x:
        retenue = bit
        for i, precedent in enumerate(somme):
            somme[i] = r.xor(precedent, retenue)
            if i + 1 < q:
                retenue = r.et(precedent, retenue)
    for a, b in zip(somme, k):
        r.clauses.extend([(-a, b), (a, -b)])

    s = Circuit(r.suivant)
    niveaux = [s.zero, *x] + [s.zero] * ((1 << q) - n - 1)
    for selecteur in k:
        niveaux = [s.choix(selecteur, niveaux[i], niveaux[i + 1]) for i in range(0, len(niveaux), 2)]
    s.clauses.append((niveaux[0],))
    dehors = [(v, s.suivant + i) for i, v in enumerate(x)]
    return x, k, r.clauses, s.clauses, dehors


def variables(clauses):
    return {abs(v) for clause in clauses for v in clause}


def sat(clauses, affectation):
    """Oracle SAT par propagation unitaire et branchement, indépendant des portes."""
    valeurs = affectation.copy()
    courantes = clauses
    while True:
        restantes = []
        unites = []
        for clause in courantes:
            if any(valeurs.get(abs(v)) == (v > 0) for v in clause):
                continue
            ouverte = tuple(v for v in clause if abs(v) not in valeurs)
            if not ouverte:
                return False
            restantes.append(ouverte)
            if len(ouverte) == 1:
                unites.append(ouverte[0])
        if not restantes:
            return True
        if not unites:
            choix = min(restantes, key=len)[0]
            return any(sat(restantes, valeurs | {abs(choix): b}) for b in (False, True))
        for v in unites:
            if abs(v) in valeurs and valeurs[abs(v)] != (v > 0):
                return False
            valeurs[abs(v)] = v > 0
        courantes = restantes


def bits(variables_, masque):
    return {v: bool(masque & (1 << i)) for i, v in enumerate(variables_)}


def verifier(n):
    x, k, r, s, dehors = instance(n)
    vr, vs, vd = map(variables, (r, s, dehors))
    assert vr & (vs | vd) == vs & (vr | vd) == set(x+k)
    assert (vr | vs) & vd == set(x)
    assert max(map(len, chain(r, s, dehors))) <= 3
    for mot in range(1 << n):
        bx = bits(x, mot)
        poids = mot.bit_count()
        for indice in range(1 << len(k)):
            bk = bx | bits(k, indice)
            assert sat(r, bk) == (poids == indice)
            assert sat(s, bk) == (1 <= indice <= n and bx[x[indice - 1]])
        attendu = poids > 0 and bx[x[poids - 1]]
        assert sat(r + s, bx) == attendu
        assert sat(dehors, bx)
    return dict(n=n, variables=len(vr | vs | vd), clauses=len(r+s+dehors),
                couples_x_k=(1 << (n + len(k))), projections_x=(1 << n))


if __name__ == "__main__":
    print(json.dumps([verifier(n) for n in range(1, 7)], indent=2))
