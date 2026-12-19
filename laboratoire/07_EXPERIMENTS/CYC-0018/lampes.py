"""Écrire une 3-CNF à deux lampes équilibrées et recompter ses modèles."""

from itertools import product
import json


def reduire(n, formule):
    """Les n variables d'entrée ont pour noms 1 à n, y compris les noms inutilisés."""
    if n < 0:
        raise ValueError("Nombre de variables négatif.")
    if any(len(c) > 3 or any(not 1 <= abs(lit) <= n for lit in c) for c in formule):
        raise ValueError("Clause hors du domaine déclaré.")
    u, v, vrai = n + 1, n + 2, n + 3
    dernier = vrai
    sorties = [(vrai,)]
    utilises = {abs(lit) for clause in formule for lit in clause}
    sorties.extend((x, -x) for x in range(1, n + 1) if x not in utilises)

    def porte(a, b, *, et):
        nonlocal dernier
        dernier += 1
        z = dernier
        if et:
            sorties.extend(((a, -z), (b, -z), (-a, -b, z)))
        else:
            sorties.extend(((-a, z), (-b, z), (a, b, -z)))
        return z

    valeurs = []
    for clause in formule:
        t = clause[0] if clause else -vrai
        for lit in clause[1:]:
            t = porte(t, lit, et=False)
        valeurs.append(t)
    f = valeurs[0] if valeurs else vrai
    for t in valeurs[1:]:
        f = porte(f, t, et=True)
    sorties.extend(((f, u, v), (f, -u, -v), (-f, u, -v), (-f, -u, v)))
    return dernier, sorties, u, v


def nombre_modeles(n, clauses, fixes):
    """Oracle sur clauses brutes, par propagation des unités et partition des modèles."""
    valeurs = dict(fixes)
    while True:
        unites = set()
        residu = []
        for clause in clauses:
            if any(valeurs.get(abs(lit)) == (lit > 0) for lit in clause):
                continue
            libres = tuple(lit for lit in clause if abs(lit) not in valeurs)
            if not libres:
                return 0
            if len(libres) == 1:
                unites.add(libres[0])
            residu.append(libres)
        if not residu:
            return 1 << (n - len(valeurs))
        if not unites:
            v = min(abs(lit) for clause in residu for lit in clause)
            return sum(nombre_modeles(n, residu, {**valeurs, v: bit}) for bit in (0, 1))
        if any(-lit in unites for lit in unites):
            return 0
        valeurs.update((abs(lit), lit > 0) for lit in unites)
        clauses = residu


def satisfait(formule, bits):
    return all(any(bits[abs(lit) - 1] == (lit > 0) for lit in c) for c in formule)


def controler(n, formule):
    k, b, u, v = reduire(n, formule)
    assert all(len(c) <= 3 for c in b)
    assert {abs(lit) for c in b for lit in c} == set(range(1, k + 1))
    histo = [nombre_modeles(k, b, {u: i, v: j}) for i, j in product((0, 1), repeat=2)]
    s = 0
    for x in product((0, 1), repeat=n):
        f = satisfait(formule, x)
        s += f
        for i in (0, 1):
            fixes = dict(enumerate(x, 1))
            fixes[u] = i
            assert nombre_modeles(k, b, fixes) == 1
            fixes[v] = i if f else 1 - i
            assert nombre_modeles(k, b, fixes) == 1
    assert histo == [s, 2**n - s, 2**n - s, s]
    if k <= 10:
        brut = [0, 0, 0, 0]
        for bits in product((0, 1), repeat=k):
            if satisfait(b, bits):
                brut[2 * bits[u - 1] + bits[v - 1]] += 1
        assert brut == histo
    return histo


def campagne():
    total = fibres = 0
    for n in range(4):
        # Non-présence ou présence de la clause excluant chacun des 2^n mots.
        interdites = [tuple(-v if bit else v for v, bit in enumerate(mot, 1))
                      for mot in product((0, 1), repeat=n)]
        for masque in range(1 << len(interdites)):
            formule = [c for i, c in enumerate(interdites) if masque & (1 << i)]
            controler(n, formule)
            total += 1
            fibres += 2 ** (n + 1)
    cas = {
        "contradiction": (3, [(1,), (2,), (3,), (-1,)]),
        "solution_unique": (3, [(1,), (2,), (3,), (1,)]),
        "clause_vide_et_variables_libres": (2, [()]),
        "conjonction_vide_et_variables_libres": (3, []),
        "repetitions_et_tautologies": (2, [(1, 1, -1), (-2, -2), (-2, -2)]),
        "sortie_negative": (2, [(-2,)]),
    }
    temoins = {nom: controler(n, f) for nom, (n, f) in cas.items()}
    return dict(ordre=["00", "01", "10", "11"], familles_exhaustives=total,
                autres_formules=len(cas), fibres_verifiees=fibres + sum(2**(n+1) for n, _ in cas.values()),
                temoins=temoins)


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
