"""Contrôles indépendants de CYC-0029. Exécuter avec Python sans l'option -O."""

from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
from random import Random
import sys

from cercle import resoudre

RACINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RACINE / "experiences"))
from solveur_quotas import resoudre as resoudre_0024  # noqa: E402


def variables(clauses):
    return sorted({abs(lit) for clause in clauses for lit in clause})


def cercle(ordre):
    voisins = tuple(ordre) + tuple(ordre[:2])
    supports = [voisins[i:i + 3] for i in range(len(ordre))]
    return supports + [tuple(-lit for lit in clause) for clause in supports]


def satisfait(clauses, modele):
    return all(any(lit in modele for lit in clause) for clause in clauses)


def valuations(noms):
    for signes in product((1, -1), repeat=len(noms)):
        yield {nom * signe for nom, signe in zip(noms, signes)}


def modeles_exhaustifs(clauses):
    return [modele for modele in valuations(variables(clauses)) if satisfait(clauses, modele)]


def contient_ordre(clauses_signees, ordre):
    return all(frozenset(c) in clauses_signees for c in cercle(ordre))


def oracle_geometrie(clauses):
    # Quotienter uniquement par les rotations et le renversement. Aucun degré
    # ni couplage d'occurrences ne sert à sélectionner ou rejeter un ordre.
    noms = variables(clauses)
    disponibles = {frozenset(c) for c in clauses}
    essais = 0
    for suite in permutations(noms[1:]):
        if suite[0] > suite[-1]:
            continue
        essais += 1
        if contient_ordre(disponibles, (noms[0], *suite)):
            return True, essais
    return False, essais


def melanger(clauses, graine):
    hasard = Random(graine)
    noms = variables(clauses)
    images = hasard.sample(noms, len(noms))
    substitution = dict(zip(noms, images))
    sortie = []
    for clause in clauses:
        ligne = [substitution[abs(lit)] * (1 if lit > 0 else -1) for lit in clause]
        hasard.shuffle(ligne)
        sortie.append(tuple(ligne))
    hasard.shuffle(sortie)
    return sortie


def signes(support):
    return [tuple(v * s for v, s in zip(support, ligne))
            for ligne in product((1, -1), repeat=3)]


def verifier_tables_courtes(clauses, ordre, preuve):
    """Reconstituer chaque couche par tous les mots, sans la récurrence de A."""
    transversales = list(map(frozenset, preuve["transversales"]))
    attendues = {frozenset(c) for c in clauses} - {frozenset(c) for c in cercle(ordre)}
    assert preuve["methode"] == "tables" and set(transversales) == attendues
    assert len(transversales) == len(attendues) and len(preuve["couches"]) == len(ordre) - 1
    for longueur, couche in enumerate(preuve["couches"], start=2):
        exacts = set()
        for bits in product((0, 1), repeat=longueur):
            if any(a == b == c for a, b, c in zip(bits, bits[1:], bits[2:])):
                continue
            vrais = {v if b else -v for v, b in zip(ordre, bits)}
            masque = sum(1 << i for i, c in enumerate(transversales) if vrais & c)
            exacts.add((bits[0], bits[1], bits[-2], bits[-1], masque))
        fournis = {(a, b, x, y, int(m, 16)) for a, b, x, y, m in couche}
        assert fournis == exacts and len(couche) == len(exacts)
    plein = (1 << len(transversales)) - 1
    assert all(m != plein or x == y == a or y == a == b for a, b, x, y, m in exacts)
    return len(preuve["couches"])


def verifier(clauses, *, oracle_ordre=True, oracle_sat=True, attendu=None):
    noms = variables(clauses)
    sortie = resoudre(clauses, preuve=True)
    statut = sortie["statut"]
    assert statut in {"SAT", "UNSAT", "HORS_CLASSE"}
    ligne = {"n": len(noms), "clauses_brutes": len(clauses), "statut": statut,
             "stats": sortie["stats"]}
    recon = statut != "HORS_CLASSE"
    if attendu is not None:
        assert statut == attendu, (clauses, sortie, attendu)
    if oracle_ordre:
        geometrie, essais = oracle_geometrie(clauses)
        assert geometrie == recon, (clauses, sortie, geometrie)
        ligne["ordres_essayes"] = essais
    if oracle_sat:
        nombre = len(modeles_exhaustifs(clauses))
        if recon:
            assert (nombre > 0) == (statut == "SAT"), (clauses, sortie, nombre)
        ligne["modeles_exhaustifs"] = nombre
        ligne["valuations_essayees"] = 2 ** len(noms)
    if recon:
        ordre = sortie["ordre"]
        brutes = {frozenset(c) for c in clauses}
        assert sorted(ordre) == noms and contient_ordre(brutes, ordre), sortie
        attendu_t = len(brutes - {frozenset(c) for c in cercle(ordre)})
        assert attendu_t == sortie["t"], sortie
        ligne["t"] = attendu_t
    if statut == "SAT":
        modele = sortie["modele"]
        assert sorted(abs(lit) for lit in modele) == noms and satisfait(clauses, set(modele)), sortie
    if statut == "UNSAT" and 5 <= len(noms) <= 10:
        ligne["couches_verifiees_par_mots"] = verifier_tables_courtes(clauses, ordre, sortie["preuve"])
    return ligne


def controle_reduction():
    source = signes((1, 2, 3))
    statuts = Counter()
    projections = 0
    totaux = Counter()
    for masque in range(256):
        clauses = [c for j, c in enumerate(source) if masque & (1 << j)]
        # Les trois variables de la source sont déclarées même si elle est vide.
        attendues = {frozenset(m) for m in valuations((1, 2, 3)) if satisfait(clauses, m)}
        image = [tuple((2 * abs(lit) - 1) * (1 if lit > 0 else -1) for lit in c) for c in clauses]
        cible = cercle(range(1, 7)) + image
        projetees = {frozenset((abs(lit) + 1) // 2 * (1 if lit > 0 else -1)
                               for lit in m if abs(lit) % 2)
                     for m in modeles_exhaustifs(cible)}
        assert projetees == attendues, masque
        projections += len(projetees)
        ligne = verifier(melanger(cible, 29000 + masque),
                         attendu="SAT" if attendues else "UNSAT")
        statuts[ligne["statut"]] += 1
        totaux.update(ligne["stats"])
        totaux["ordres_essayes"] += ligne["ordres_essayes"]
        totaux["valuations_cible_essayees"] += ligne["valuations_essayees"]
    return {"sous_familles": 256, "statuts": statuts, "projections_doubles_verifiees": projections,
            "affectations_source_essayees": 256 * 8,
            "valuations_cible_pour_projection": 256 * 64, "totaux": totaux}


def campagne_geometrique():
    hasard = Random(290619)
    statuts = Counter()
    totaux = Counter()
    for n in (5, 6, 7):
        noms = tuple(range(1, n + 1))
        base = cercle(noms)
        tous = list(combinations(noms, 3))
        for i in range(36):
            if i % 3 == 0:
                # Distribution hors promesse. Un cercle accidentel reste valable.
                triples = hasard.sample(tous, min(len(tous), n + i % 5))
                clauses = triples + [tuple(-x for x in c) for c in triples]
            else:
                clauses = list(base)
                if i % 3 == 1:
                    clauses.pop(hasard.randrange(len(clauses)))
                for c in hasard.sample(tous, k=i % 5):
                    clauses.extend((c, tuple(-x for x in c)))
            clauses.append(hasard.choice(signes(hasard.choice(tous))))
            ligne = verifier(melanger(clauses, 290619 + i))
            statuts[ligne["statut"]] += 1
            totaux.update(ligne["stats"])
            totaux["ordres_essayes"] += ligne["ordres_essayes"]
            totaux["valuations_essayees"] += ligne["valuations_essayees"]
    return {"graine": 290619, "tailles": [5, 6, 7], "par_taille": 36,
            "statuts": statuts, "totaux": totaux}


def tous_supports_cinq():
    supports = list(combinations(range(1, 6), 3))
    statuts = Counter()
    noms_absents = 0
    for masque in range(1 << len(supports)):
        choix = [s for i, s in enumerate(supports) if masque & (1 << i)]
        if len(variables(choix)) < 5:
            noms_absents += 1
            continue
        clauses = choix + [tuple(-v for v in c) for c in choix]
        statuts[verifier(clauses)["statut"]] += 1
    return {"systemes_avec_cinq_variables": sum(statuts.values()), "statuts": statuts,
            "systemes_a_variables_absentes": noms_absents}


def masques_independants():
    resultats = []
    for t in range(1, 7):
        n = 6 * t
        extras = [(debut, debut + 2, debut + 4) for debut in range(1, n, 6)]
        formule = cercle(range(1, n + 1)) + extras
        masques = set()
        for bits in product((0, 1), repeat=t):
            modele = set()
            for ports, bit in zip(extras, bits):
                for port in ports:
                    modele.update((port, -port - 1) if bit else (-port, port + 1))
            assert satisfait(formule[:-t], modele)
            masques.add(tuple(satisfait((clause,), modele) for clause in extras))
        assert len(masques) == 2 ** t
        ligne = verifier(formule, oracle_ordre=False, oracle_sat=False, attendu="SAT")
        ligne["masques_finaux_distincts_certifies"] = len(masques)
        resultats.append(ligne)
    return resultats


def campagne():
    original = cercle(range(1, 11)) + [(1, 4, 7)]
    temoin = verifier(original)
    assert temoin["clauses_brutes"] == 21 and temoin["modeles_exhaustifs"] == 101
    for exact, attendu in ((False, "INCONNU"), (True, "SAT")):
        ancien = resoudre_0024(original, exact=exact)
        assert ancien["statut"] == attendu
        if exact:
            assert satisfait(original, set(ancien["modele"]))
        temoin["cyc0024_exact" if exact else "cyc0024_borne"] = ancien["statut"]
    temoin_permute = verifier(melanger(original, 29), oracle_ordre=False)
    assert temoin_permute["modeles_exhaustifs"] == 101

    base6 = cercle(range(1, 7))
    motifs = signes((1, 3, 5))
    voisins = {}
    for nom, extras, statut in (("huit", motifs, "UNSAT"), ("sept", motifs[:3] + motifs[4:], "SAT")):
        voisins[nom] = verifier(melanger(base6 + extras, 2931), attendu=statut)
        voisins[nom]["signes_sur_support"] = extras

    croissance = {}
    # Trois supports impairs différents au moins, et la variable 1 est dans chacun.
    supports = [(1, 3, 5), (1, 5, 7), (1, 3, 7), (1, 7, 9)]
    extras = [signes(s)[i] for i in range(7) for s in supports]
    for t in (3, 6, 12, 20):
        entree = melanger(cercle(range(1, 11)) + extras[:t], 2920 + t)
        croissance[str(t)] = verifier(entree, oracle_ordre=False, attendu="SAT")
        assert croissance[str(t)]["t"] == t
    impossible = cercle(range(1, 11)) + motifs + [signes(s)[0] for s in supports[1:]]
    croissance["huit_et_trois"] = verifier(melanger(impossible, 2911),
                                             oracle_ordre=False, attendu="UNSAT")

    # Lignes, colonnes et trois diagonales de pente +1 de la grille modulo 3.
    def points(a, b):
        return 1 + 3 * (a % 3) + b % 3
    grille = [tuple(points(a, b) for b in range(3)) for a in range(3)]
    grille += [tuple(points(a, b) for a in range(3)) for b in range(3)]
    grille += [tuple(points(a, a + c) for a in range(3)) for c in range(3)]
    grille_signee = [c for p in grille for c in (p, tuple(-v for v in p))]
    controle_grille = verifier(melanger(grille_signee, 2929), attendu="HORS_CLASSE")
    grille_insatisfiable = verifier(melanger(grille_signee + signes(grille[0]), 2929),
                                    attendu="HORS_CLASSE")
    assert grille_insatisfiable["modeles_exhaustifs"] == 0
    # En supprimant un seul signe sur un support local, un autre cœur reste possible
    # seulement si les ordres exhaustifs le certifient.
    parasite = [(1, 3, 5), (-1, -3, -5)]
    avec_parasite = verifier(melanger(base6 + parasite + base6[:1], 2906), attendu="SAT")
    sans_base = verifier(melanger(base6[1:] + parasite, 2906), attendu="HORS_CLASSE")

    grands = {}
    for nom, extras_grand, statut in (("trois", [(1, 5, 31), (-1, -5, -31), (5, -31, 59)], "SAT"),
                                      ("huit", signes((1, 31, 59)), "UNSAT")):
        formule = cercle(range(1, 65)) + extras_grand
        # Le premier cas a un modèle public (mot alterné sauf une paire inversée) ;
        # dans le second les huit restrictions des trois ports sont incompatibles.
        if statut == "SAT":
            modele = {v if v % 2 else -v for v in range(1, 65)}
            modele.difference_update((1, -2))
            modele.update((-1, 2))
            assert satisfait(formule, modele)
        else:
            assert not any(satisfait(extras_grand, m) for m in valuations((1, 31, 59)))
        grands[nom] = verifier(melanger(formule, 2964), oracle_ordre=False, oracle_sat=False,
                                attendu=statut)

    return {"formule_porteuse": "CYC-0029",
            "sha256_solveur": sha256(Path(__file__).with_name("cercle.py").read_bytes()).hexdigest(),
            "sha256_ancien_solveur": sha256((RACINE / "experiences/solveur_quotas.py").read_bytes()).hexdigest(),
            "original": temoin, "original_permute": temoin_permute, "voisins": voisins,
            "croissance": croissance, "masques_independants": masques_independants(),
            "grille": controle_grille, "grille_insatisfiable": grille_insatisfiable,
            "parasite_et_doublon": avec_parasite, "parasite_sans_base": sans_base,
            "reduction": controle_reduction(), "geometries_aleatoires": campagne_geometrique(),
            "geometries_exhaustives_cinq": tous_supports_cinq(),
            "grands_sans_oracle_global": grands}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les assertions doivent rester actives.")
    print(json.dumps(campagne(), indent=2, ensure_ascii=False, sort_keys=True))
