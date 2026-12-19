"""Rejouer l'assemblage contre l'énumération des clauses ou CaDiCaL sur le DIMACS entier."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from assemblage import (
    HorsPromesse, compiler, decider, decision_compilee, decision_interfaces,
    preparer_interfaces,
)
from instances44 import cercle, chemin, dimacs, egalite, presenter, transition
from affine40 import projeter_coeurs
from oracle40 import support
from partage import decouvrir, lire_dimacs

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0025"))
from oracle_cadical import modele_sat

GRAINE = 44073


def tous(ports):
    return tuple(product((0, 1), repeat=len(ports)))


def atomes(clauses):
    return {abs(lit) for c in clauses for lit in c}


def couverture(clauses, ports):
    """Comparer la partition calculée aux occurrences et aux intersections de noms brutes."""
    d = decouvrir(clauses, ports)
    ids_publics = set(map(abs, ports))
    publiques = tuple(i for i, c in enumerate(clauses) if atomes((c,)) <= ids_publics)
    coeurs = projeter_coeurs(d)
    groupes = [(c.indices, set(c.etats)) for c in coeurs]
    groupes.extend((b.indices, set(b.etats)) for b in d.blocs)
    pieces = [tuple(clauses[i] for i in indices) for indices, _ in groupes]
    occurrences = [i for indices, _ in groupes for i in indices] + list(publiques)
    assert sorted(occurrences) == list(range(len(clauses)))
    assert {i for c in coeurs for i in c.indices} == set(d.ancres)
    domaines = [atomes(piece) - ids_publics for piece in pieces]
    incidences = Counter(v for domaine in domaines for v in domaine)
    partages = {v for v, n in incidences.items() if n >= 2}
    for domaine, (_, annonces) in zip(domaines, groupes):
        assert annonces == domaine & partages
    return pieces, dict(occurrences=len(occurrences), publiques=len(publiques),
                        coeurs=len(coeurs), residuels=len(d.blocs), etats_partages=len(partages))


def verifie_refus(action, exception):
    try:
        action()
    except exception:
        return
    raise AssertionError("Le calcul aurait dû signaler une entrée hors promesse.")


def presentation(clauses, ports, graine):
    brut, image, _ = presenter(clauses, graine)
    ordre = list(range(len(ports)))
    if graine is not None:
        ordre.reverse()
    inversions = tuple(graine is not None and j % 2 == 0 for j in range(len(ports)))
    lecture = tuple((-1 if inversions[j] else 1) * image[ports[i]] for j, i in enumerate(ordre))

    def transporter(mot):
        return tuple(int(mot[i]) ^ inverse for i, inverse in zip(ordre, inversions))

    return brut, lecture, transporter


def campagne(dossier, nom, clauses, ports, *, cadical=False, mots=None,
             compilable=True, temoin_local=None, prediction=None):
    if mots is None:
        mots = tous(ports)
    lignes = []
    origine = None
    for graine in (None, GRAINE):
        brutes, lecture, transporter = presentation(clauses, ports, graine)
        fichier = dossier / f"{nom}-{graine}.cnf"
        fichier.write_bytes(dimacs(brutes))
        lues = tuple(tuple(c) for c in lire_dimacs(fichier))
        assert lues == tuple(brutes)
        pieces, compte = couverture(lues, lecture)
        plan = preparer_interfaces(lues, lecture)
        if compilable:
            compilee = compiler(plan)
            compte.update(circuits=compilee.circuits, conditions=len(compilee.tests))
        else:
            verifie_refus(lambda: compiler(plan), HorsPromesse)
        table = None if cadical else support(lues, lecture)
        nombre_variables = max(atomes(lues) | set(map(abs, lecture)), default=0)
        acceptes = set()
        for mot in mots:
            lu = transporter(mot)
            hypotheses = tuple(p if b else -p for p, b in zip(lecture, lu))
            if cadical:
                attendu = modele_sat(lues, hypotheses, nombre_variables) is not None
            else:
                attendu = lu in table
            direct = decider(lues, lecture, lu)
            assert direct.oui == attendu == decision_interfaces(plan, lu), (nom, graine, mot)
            if direct.oui:
                positifs = set(direct.vrais_prives) | {l for l in hypotheses if l > 0}
                assert all(any((abs(l) in positifs) == (l > 0) for l in c) for c in lues)
            if compilable:
                assert decision_compilee(compilee, lu) == attendu, (nom, graine, mot)
            if prediction is not None:
                assert prediction(mot) == attendu, (nom, graine, mot)
            if attendu:
                acceptes.add(mot)
            if mot == temoin_local:
                assert not attendu
                for piece in pieces:
                    presents = atomes(piece)
                    locaux = [(p, b) for p, b in zip(lecture, lu) if abs(p) in presents]
                    assert tuple(b for _, b in locaux) in support(piece, [p for p, _ in locaux])
                compte["blocs_localement_sat_pour_le_mot_non"] = len(pieces)
        if origine is None:
            origine = acceptes
        else:
            assert acceptes == origine
        lignes.append(dict(graine=graine, sha256=sha256(fichier.read_bytes()).hexdigest(),
                           ports_lus=lecture, oui=len(acceptes), non=len(mots)-len(acceptes),
                           **compte))
    resultat = dict(cas=nom, oracle="CaDiCaL" if cadical else "énumération brute",
                    compilable=compilable, mots_par_presentation=len(mots), presentations=lignes)
    if temoin_local is not None:
        resultat["temoin_local_repere_origine"] = temoin_local
    return resultat


def temoin_ternaire():
    # Sous le mot nul chaque ancre reporte la valeur zéro sur l'état 4, 5 ou 6.
    ports, etats = (1, 2, 3), (4, 5, 6)
    ternaire = (etats,)
    contexte = []
    for p, a, b in zip(ports, etats, (7, 8, 9)):
        contexte.extend(transition(a, p, b))
        contexte.append((-b,))
    zero = (0, 0, 0)
    formule = ternaire + tuple(contexte)
    assert support(formule, ports) == set(tous(ports)) - {zero}
    for paire in combinations(etats, 2):
        assert support(ternaire, paire) == set(tous(paire))
    assert zero in support(contexte, ports)
    verifie_refus(lambda: preparer_interfaces(formule, ports), HorsPromesse)
    verifie_refus(lambda: decider(formule, ports, zero), ValueError)
    return dict(clause=etats, mot=zero, tuples_ternaires=7,
                tailles_des_trois_projections_binaires=[4, 4, 4],
                original="NON", remplacement_par_les_trois_projections="OUI",
                assemblage="hors promesse", direct="hors 2-CNF")


def executer():
    petit, ports = cercle(2, 1)
    grand, ports_grand = cercle(3, 3)
    chemin3, ports_chemin, _, _ = chemin(3, (1, 2))
    historique = ICI.parent / "CYC-0040/chemin-deux-liaisons.cnf"
    assert dimacs(chemin3) == historique.read_bytes()
    pair = lambda mot: sum(mot) % 2 == 0
    offset = max(atomes(petit))
    copie = tuple(tuple(l + offset if l > 0 else l - offset for l in c) for c in petit)
    deux_ports = ports + tuple(p + offset for p in ports)
    gauche, droite = 5, 8   # États de gauche des deux premiers chemins du cercle témoin.
    deux = petit + copie + egalite(gauche, gauche + offset)
    deux_impairs = (1, 0, 0, 0, 1, 0, 0, 0)
    assert pair(deux_impairs)
    avec_publiques = petit + (petit[0], petit[0], petit[-1], (1, -2, 3))
    large, ports_larges = cercle(64, 1)
    largeur = len(ports_larges)
    sondes = ((0,) * largeur, (1,) + (0,) * (largeur-1), (1,) * largeur)
    with TemporaryDirectory() as tmp:
        dossier = Path(tmp)
        resultats = [
            campagne(dossier, "cercle-r2-d1", petit, ports, temoin_local=(0, 0, 0, 1),
                     prediction=pair),
            campagne(dossier, "chemin-historique", chemin3, ports_chemin,
                     prediction=lambda m: not m[1] and (m[2] or m[3])),
            campagne(dossier, "cercle-r3-d3", grand, ports_grand, cadical=True, prediction=pair),
            campagne(dossier, "deux-circuits-relies", deux, deux_ports, cadical=True,
                     prediction=lambda m: pair(m[:4]) and pair(m[4:])),
            campagne(dossier, "disjonction-entre-blocs", petit + ((gauche, droite),), ports,
                     compilable=False, prediction=pair),
            campagne(dossier, "occurrences-dupliquees-et-clause-publique",
                     avec_publiques, ports, prediction=lambda m: pair(m) and (m[0] or not m[1] or m[2])),
            campagne(dossier, "clause-vide-publique", petit + ((),), ports, prediction=lambda m: False),
            campagne(dossier, "128-ports-trois-sondes", large, ports_larges, cadical=True,
                     mots=sondes, prediction=pair),
        ]
    return dict(cas=resultats, double_imparite=dict(mot=deux_impairs, somme_globale_modulo_deux=0,
                parites_par_cercle=[1, 1], verdict="NON"), limite_ternaire=temoin_ternaire())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ecrire", action="store_true")
    args = p.parse_args()
    resultats = executer()
    contenu = json.dumps(resultats, indent=2, ensure_ascii=False) + "\n"
    fichier = ICI / "oracle.json"
    if args.ecrire:
        fichier.write_text(contenu)
    assert fichier.read_text() == contenu
    total = sum(len(c["presentations"]) * c["mots_par_presentation"] for c in resultats["cas"])
    print(f"{total} mots-présentations vérifiés et témoin ternaire contrôlé.")
