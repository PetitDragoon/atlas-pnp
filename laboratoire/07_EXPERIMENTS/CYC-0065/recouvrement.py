"""Rejouer les branchements de la partition et du recouvrement en largeur trois."""

import argparse
import itertools
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


Clause = frozenset[int]
Formule = frozenset[Clause]


@dataclass(frozen=True)
class Cas:
    nom: str
    seuil: int
    n: int
    clauses: tuple
    noyau: tuple
    feuilles_prevues: tuple[int, int]


def noyau_complet(debut):
    variables = tuple(range(debut, debut + 3))
    return tuple(tuple(s * v for s, v in zip(signes, variables))
                 for signes in itertools.product((-1, 1), repeat=3))


def biparti(m, copies, avec_noyau):
    clauses = []
    for bloc in range(copies):
        debut = 1 + 2 * m * bloc
        for u in range(debut, debut + m):
            for v in range(debut + m, debut + 2 * m):
                clauses.append((u, v))
    n = 2 * m * copies
    noyau = noyau_complet(n + 1) if avec_noyau else ()
    feuilles = (m + 1) ** copies
    return Cas(f"biparti_M{m}_t{copies}_{'NON' if noyau else 'OUI'}",
               m, n + (3 if noyau else 0), tuple(clauses) + noyau,
               noyau, (feuilles, feuilles))


def temoin(m, avec_noyau):
    x, b = 1, m + 2
    clauses = tuple((x, 2 + i) for i in range(m))
    clauses += tuple((-x, b, b + 1 + i) for i in range(m))
    n = 2 * m + 2
    noyau = noyau_complet(n + 1) if avec_noyau else ()
    return Cas(f"gardes_M{m}_{'NON' if noyau else 'OUI'}",
               m, n + (3 if noyau else 0), clauses + noyau, noyau, (3, 4))


def normaliser(clauses):
    famille = {frozenset(c) for c in clauses}
    famille = {c for c in famille if all(-v not in c for v in c)}
    return frozenset(c for c in famille if not any(
        frozenset(s) in famille
        for i in range(len(c)) for s in itertools.combinations(c, i)
    ))


def choisir(formule, seuil, stats):
    degres = Counter()
    for c in formule:
        for i in range(1, len(c)):
            for s in itertools.combinations(c, i):
                degres[len(c), frozenset(s)] += 1
                stats["increments_de_degre"] += 1
    eligibles = [(c, h) for (c, h), d in degres.items()
                 if d >= seuil ** (c - len(h))]
    if not eligibles:
        return None

    def priorite(candidat):
        c, h = candidat
        return c, -len(h), sorted((abs(v), v < 0) for v in h)

    return min(eligibles, key=priorite)


def enfants(formule, choix, partition, stats):
    c, h = choix
    selection = {cl for cl in formule if len(cl) == c and h <= cl}
    reste = formule - selection
    petales = {cl - h for cl in selection}
    gardes = {frozenset((-v,)) for v in h} if partition else set()
    stats["gardes_nouvelles"] += len(gardes - reste)
    return normaliser(reste | {h}), normaliser(reste | petales | gardes)


class Cube:
    """Une position binaire par affectation, sans utiliser le branchement."""

    def __init__(self, n):
        self.tout = (1 << (1 << n)) - 1
        self.litteral = {}
        for i in range(n):
            demi_periode = 1 << i
            bloc = ((1 << demi_periode) - 1) << demi_periode
            largeur = 2 * demi_periode
            while largeur < 1 << n:
                bloc |= bloc << largeur
                largeur *= 2
            self.litteral[i + 1] = bloc
            self.litteral[-i - 1] = self.tout ^ bloc

    def evaluer(self, formule):
        satisfaits = self.tout
        for clause in formule:
            acceptes = 0
            for v in clause:
                acceptes |= self.litteral[v]
            satisfaits &= acceptes
        return satisfaits


def verifier_rejet_par_noyau(formule, noyau):
    """Exhiber une clause fausse par restriction, pour les huit restrictions."""
    clauses = [frozenset(c) for c in noyau]
    assert len(clauses) == 8 and all(c in formule for c in clauses)
    variables = sorted({abs(v) for c in clauses for v in c})
    assert len(variables) == 3
    tests = 0
    for bits in itertools.product((False, True), repeat=3):
        vrais = {v if b else -v for v, b in zip(variables, bits)}
        for clause in clauses:
            tests += 1
            if clause.isdisjoint(vrais):
                break
        else:
            raise AssertionError("Restriction du noyau acceptée")
    return tests


def parcourir(cas, partition):
    stats = dict.fromkeys((
        "noeuds", "feuilles", "feuilles_positives", "feuilles_rejetees",
        "profondeur_max", "choix_droits_max", "occurrences_max_feuille",
        "clauses_max_feuille", "increments_de_degre", "gardes_nouvelles",
        "bifurcations_verifiees_sur_cube", "bifurcations_avec_intersection",
        "restrictions_de_noyau_verifiees", "tests_de_presence_des_clauses_du_noyau",
        "unites_evaluation_toutes_feuilles", "unites_evaluation_max_feuille",
    ), 0)
    cube = Cube(cas.n) if cas.n <= 16 else None
    union = multiples = somme = 0
    pile = [(normaliser(cas.clauses), 0, 0)]
    while pile:
        f, profondeur, droits = pile.pop()
        stats["noeuds"] += 1
        stats["profondeur_max"] = max(profondeur, stats["profondeur_max"])
        stats["choix_droits_max"] = max(droits, stats["choix_droits_max"])
        choix = choisir(f, cas.seuil, stats)
        if choix:
            gauche, droite = enfants(f, choix, partition, stats)
            if cube:
                a, b = cube.evaluer(gauche), cube.evaluer(droite)
                assert (a | b) == cube.evaluer(f)
                assert not partition or (a & b) == 0
                stats["bifurcations_verifiees_sur_cube"] += 1
                stats["bifurcations_avec_intersection"] += bool(a & b)
            pile.extend([(droite, profondeur + 1, droits + 1),
                         (gauche, profondeur + 1, droits)])
            continue

        stats["feuilles"] += 1
        degres = Counter(abs(lit) for cl in f for lit in cl)
        maximum = max(degres.values(), default=0)
        assert maximum <= 2 * (1 + cas.seuil + cas.seuil ** 2)
        stats["occurrences_max_feuille"] = max(maximum, stats["occurrences_max_feuille"])
        stats["clauses_max_feuille"] = max(len(f), stats["clauses_max_feuille"])
        if cube:
            modeles = cube.evaluer(f)
            unites = sum(1 + len(cl) for cl in f)
            multiples |= union & modeles
            union |= modeles
            somme += modeles.bit_count()
            positif = bool(modeles)
        else:
            unites = verifier_rejet_par_noyau(f, cas.noyau)
            stats["restrictions_de_noyau_verifiees"] += 8
            stats["tests_de_presence_des_clauses_du_noyau"] += 8
            positif = False
        stats["unites_evaluation_toutes_feuilles"] += unites
        stats["unites_evaluation_max_feuille"] = max(stats["unites_evaluation_max_feuille"], unites)
        stats["feuilles_positives" if positif else "feuilles_rejetees"] += 1

    if cube:
        assert cube.evaluer(cas.clauses) == union
        assert not partition or multiples == 0
    assert stats["feuilles"] == cas.feuilles_prevues[0 if partition else 1]
    assert stats["noeuds"] == 2 * stats["feuilles"] - 1
    if cas.noyau:
        assert stats["feuilles_rejetees"] == stats["feuilles"]
    stats.update({
        "controle": "cube exhaustif" if cube else "8 restrictions par feuille",
        "unite_evaluation": "OU et ET de masques" if cube else "tests de clause contre une restriction",
        "affectations_du_cube": 1 << cas.n if cube else None,
        "modeles_distincts": union.bit_count(),
        "modeles_dans_plusieurs_feuilles": multiples.bit_count(),
        "somme_des_comptes": somme,
    })
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="destination du relevé JSON")
    args = parser.parse_args()
    cas = [
        Cas("etoile_M3_OUI", 3, 4, ((1, 2), (1, 3), (1, 4)), (), (2, 2)),
        temoin(3, False), temoin(3, True),
        biparti(3, 1, False), biparti(3, 2, True), biparti(4, 3, True),
    ]
    resultats = {}
    for c in cas:
        resultats[c.nom] = {
            "n": c.n, "m": len(c.clauses), "M": c.seuil,
            "partition": parcourir(c, True),
            "recouvrement": parcourir(c, False),
        }
    contenu = json.dumps(resultats, ensure_ascii=False, indent=2) + "\n"
    if args.archive:
        args.archive.write_text(contenu, encoding="utf-8")
    else:
        print(contenu, end="")


if __name__ == "__main__":
    main()
