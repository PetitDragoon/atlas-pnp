"""Recontrôler le tore par propagation en parallèle et modèles du CaDiCaL livré avec Lean."""

from itertools import combinations, product
from pathlib import Path
from subprocess import run


ICI = Path(__file__).resolve().parent
CADICAL = ICI.parents[2] / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical"
H = set(range(11, 36))


def lire(chemin):
    return [tuple(int(x) for x in ligne.split()[:-1])
            for ligne in chemin.read_text().splitlines() if ligne and ligne[0] not in "pc"]


def conflit_par_bits(formule, sondes):
    """Le bit j d'un littéral vaut un si la sonde j le force."""
    requetes = sorted(sondes)
    plein = (1 << len(requetes)) - 1
    noms = {abs(l) for c in formule for l in c}
    etat = {l: 0 for x in noms for l in (x, -x)}
    for j, q in enumerate(requetes):
        for l in q:
            etat[-l] |= 1 << j
    while True:
        avant = etat.copy()
        for c in formule:
            for l in c:
                force = plein
                for autre in c:
                    if l != autre:
                        force &= etat[-autre]
                etat[l] |= force
        if etat == avant:
            break
    conflit = 0
    for x in noms:
        conflit |= etat[x] & etat[-x]
    return {q for j, q in enumerate(requetes) if (conflit >> j) & 1}


def modele_sat(formule, hypotheses, nb_noms):
    dimacs = [f"p cnf {nb_noms} {len(formule) + len(hypotheses)}"]
    dimacs.extend(" ".join(map(str, (*c, 0))) for c in formule)
    dimacs.extend(f"{l} 0" for l in hypotheses)
    retour = run([str(CADICAL), "-q"], input="\n".join(dimacs) + "\n",
                 capture_output=True, text=True)
    assert retour.returncode in (10, 20), retour.stderr
    if retour.returncode == 20:
        return None
    modele = {int(x) for ligne in retour.stdout.splitlines() if ligne.startswith("v ")
              for x in ligne.split()[1:]} - {0}
    assert {abs(l) for l in modele} == set(range(1, nb_noms + 1)) and len(modele) == nb_noms
    assert set(hypotheses) <= modele and all(modele.intersection(c) for c in formule)
    return modele


def alphabet():
    base = lire(ICI.parent / "CYC-0021/tore-ternaire.cnf")
    noms = set(range(1, 72))
    exterieur = noms - H
    sondes = {(l,) for x in noms for l in (x, -x)}
    sondes.update(tuple(sorted(p)) for c in base for p in combinations(c, 2))
    acquises = set()
    while True:
        nouvelles = conflit_par_bits(base + list(acquises), sondes - acquises)
        if not nouvelles:
            break
        acquises |= nouvelles
    assert len(acquises) == 761 and {p for p in acquises if len(p) == 1} == {(4,), (7,)}
    questions = {(l,) for x in exterieur for l in (x, -x)}
    questions.update(tuple(sorted((s * x, t * y))) for x, y in combinations(exterieur, 2)
                     for s, t in product((-1, 1), repeat=2))
    impliquees = conflit_par_bits(base + list(acquises), questions)
    assert len(questions) == 4232 and len(impliquees) == 966
    assert {p for p in impliquees if len(p) == 1} == {(4,), (7,)}
    possibles = questions - impliquees
    nb_modeles = 0
    while possibles:
        q = min(possibles)
        modele = modele_sat(base, tuple(-l for l in q), 71)
        assert modele is not None, q
        possibles = {p for p in possibles if modele.intersection(p)}
        nb_modeles += 1
    print(f"964 implicats binaires, deux unités, {nb_modeles} modèles couvrent les autres sondes.")


def ports():
    for taille, limite_bloc, nb_noms in ((1594, 298, 71), (1597, 301, 75)):
        formule = lire(ICI / f"tore-{taille}.cnf")
        assert len(formule) == taille
        for locale, brute in ((True, formule[:limite_bloc]), (False, formule)):
            residu = [c for c in brute if not H.intersection(map(abs, c))]
            for clauses in (brute, residu):
                for bits in product((0, 1), repeat=4):
                    fixes = [(2*b - 1) * i for i, b in enumerate(bits, 1)]
                    attendu = bool(bits[-1] or sum(bits[:3]) % 2 == 0) and (locale or sum(bits) >= 3)
                    assert (modele_sat(clauses, fixes, nb_noms) is not None) == attendu
    print("128 décisions sur les ports conformes pour les fichiers à 1 594 et 1 597 clauses.")


if __name__ == "__main__":
    alphabet()
    ports()
