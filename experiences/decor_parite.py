"""Montages aveugles du témoin CYC-0012 et corrigés réservés au banc."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random


SOURCE = (Path(__file__).resolve().parents[1] / "laboratoire" / "07_EXPERIMENTS"
          / "CYC-0012" / "contre-exemple-3-donnees.cnf")
PORTS = (1, 2, 3, 4)


def historique():
    """Lire les occurrences du témoin DIMACS tel qu'il a été déposé."""
    clauses = []
    for ligne in SOURCE.read_text(encoding="utf-8").splitlines():
        if not ligne.strip() or ligne.startswith(("c", "p")):
            continue
        *litteraux, fin = map(int, ligne.split())
        assert fin == 0 and 0 not in litteraux
        clauses.append(tuple(litteraux))
    assert len(clauses) == 74
    return clauses


def noms_de(clauses):
    return {abs(lit) for clause in clauses for lit in clause}


def decor_irregulier(rng):
    """Tirer 55 clauses connexes autour de quatre portes à supports disjoints."""
    centres = list(range(26, 34))
    # Ce même témoin extérieur doit convenir pour les seize mots des ports.
    temoin = {v: v % 3 != 0 for v in range(18, 41)}

    def vrai(v):
        return v if temoin[v] else -v

    def clause_satisfaite(support):
        clause = [v if rng.getrandbits(1) else -v for v in support]
        exterieurs = [i for i, v in enumerate(support) if v in temoin]
        if not any(clause[i] == vrai(support[i]) for i in exterieurs):
            i = rng.choice(exterieurs)
            clause[i] = vrai(support[i])
        return tuple(clause)

    decor = []
    portes = []
    for i, port in enumerate(PORTS):
        entree, sortie = 18 + 2 * i, 19 + 2 * i
        x = port if rng.getrandbits(1) else -port
        y, z = vrai(entree), vrai(sortie)
        # z <-> (x OU y) sur des littéraux signés. y = z = 1 libère x.
        decor.extend(((-x, z), (-y, z), (x, y, -z)))
        portes.append((port, entree, sortie))

    # Un arbre sur les centres raccorde les quatre portes. Aucune binaire
    # supplémentaire ne relie deux noms d'une même porte.
    rng.shuffle(centres)
    liaisons = [(v, rng.choice(centres[:i])) for i, v in enumerate(centres) if i]
    for port, entree, sortie in portes:
        for v in (port, rng.choice((entree, sortie))):
            liaisons.append((v, rng.choice(centres)))
    base = [*PORTS, *range(18, 34)]
    utilisees = {tuple(sorted(paire)) for paire in liaisons}
    disponibles = [p for p in combinations(base, 2)
                   if p not in utilisees and any(v in centres for v in p)]
    liaisons.extend(rng.sample(disponibles, 23 - len(liaisons)))
    decor.extend(clause_satisfaite(p) for p in liaisons)

    # Chaque nom de 34 à 40 touche le réseau et apparaît uniquement dans des
    # ternaires. Une porte OU/ET complète exige des binaires sur ses trois noms.
    terminaux = range(34, 41)
    effectifs = Counter([*terminaux, *rng.choices(terminaux, k=13)])
    paires = list(combinations(base, 2))
    for terminal, effectif in effectifs.items():
        for a, b in rng.sample(paires, effectif):
            decor.append(clause_satisfaite((a, b, terminal)))

    verifier_decor(decor, portes, temoin)
    return decor


def verifier_decor(decor, portes, temoin):
    assert len({frozenset(c) for c in decor}) == len(decor) == 55
    assert Counter(map(len, decor)) == {2: 31, 3: 24}
    assert noms_de(decor) == set(PORTS) | set(temoin)
    for bits in product((False, True), repeat=len(PORTS)):
        valeurs = {**temoin, **dict(zip(PORTS, bits))}
        assert all(any(valeurs[abs(lit)] == (lit > 0) for lit in c) for c in decor)

    # Vérifier aussi la condition nécessaire d'une porte en ignorant les signes.
    supports = [frozenset(map(abs, c)) for c in decor]
    binaires = {s for s in supports if len(s) == 2}
    candidats = {s for s in supports if len(s) == 3
                 and sum(frozenset(p) in binaires for p in combinations(s, 2)) >= 2}
    assert candidats == set(map(frozenset, portes))
    assert len(set.union(*(set(p) for p in portes))) == 3 * len(portes)

    atteints = {PORTS[0]}
    while True:
        suite = atteints.union(*(s for s in supports if s & atteints))
        if suite == atteints:
            break
        atteints = suite
    assert atteints == noms_de(decor)


def montage(cas: str, graine: int):
    """Renvoyer clauses, indices du bloc, bord, garde, valeur active et parité.

    Les indices commencent à zéro. Les deux ensembles et les trois paramètres
    sont le corrigé. Seules les clauses constituent l'entrée de la détection.
    """
    rng = Random(graine)
    rng_decor = Random(rng.getrandbits(128))
    clauses = historique()
    if cas == "irregulier":
        clauses = clauses[:19] + decor_irregulier(rng_decor)
    elif cas != "historique":
        raise ValueError(f"Cas de montage inconnu : {cas!r}")
    assert noms_de(clauses[:19]) & noms_de(clauses[19:]) == set(PORTS)

    noms = sorted(noms_de(clauses))
    images = list(range(1, len(noms) + 1))
    rng.shuffle(images)
    image = {v: w if rng.getrandbits(1) else -w for v, w in zip(noms, images)}
    ordre = list(range(len(clauses)))
    rng.shuffle(ordre)
    brutes = []
    for i in ordre:
        clause = [image[abs(lit)] if lit > 0 else -image[-lit] for lit in clauses[i]]
        rng.shuffle(clause)
        brutes.append(tuple(clause))
    indices = frozenset(i for i, origine in enumerate(ordre) if origine < 19)
    bord = frozenset(abs(image[v]) for v in PORTS)
    garde = abs(image[4])
    active = int(image[4] < 0)
    parite = sum(image[v] < 0 for v in PORTS[:-1]) % 2
    return brutes, indices, bord, garde, active, parite
