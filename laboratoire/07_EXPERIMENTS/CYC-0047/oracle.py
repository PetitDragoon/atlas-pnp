"""Rejouer la sémantique DIMACS sur les petites tailles et avec CaDiCaL sur T(9,5)."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import direct
import projection
from commun import HorsDomaine, evaluer, lire_dimacs
from instances import arbres, dimacs, presenter


ICI = Path(__file__).resolve().parent
CADICAL = ICI.parents[2] / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical"
VOIES = {
    "P": (projection.decouvrir, projection.projeter),
    "D": (direct.decouvrir, direct.compiler),
}


def preparer(chemin, ports):
    relations = {}
    for nom, (decouvrir, compiler) in VOIES.items():
        try:
            relations[nom] = compiler(decouvrir(lire_dimacs(chemin), ports))
        except HorsDomaine:
            relations[nom] = None
    return relations


def enumerer(clauses, ports):
    """Évaluer chaque affectation totale, sans graphe ni projection."""
    publics = {abs(lit) for lit in ports}
    prives = sorted({abs(lit) for clause in clauses for lit in clause} - publics)
    table = []
    for mot in product((0, 1), repeat=len(ports)):
        valeurs = {abs(lit): bool(bit) == (lit > 0) for lit, bit in zip(ports, mot)}
        extensions = 0
        for interieur in product((False, True), repeat=len(prives)):
            valeurs.update(zip(prives, interieur))
            extensions += all(
                any(valeurs[abs(lit)] == (lit > 0) for lit in clause)
                for clause in clauses
            )
        table.append(extensions > 0)
    return table, 2 ** (len(ports) + len(prives))


def petit_cas(chemin, clauses, ports, domaine=("P", "D"), attendue=None):
    donnees = dimacs(clauses)
    chemin.write_bytes(donnees)
    relations = preparer(chemin, ports)
    table, affectations = enumerer(clauses, ports)
    signature = "".join("1" if verdict else "0" for verdict in table)
    if attendue is not None:
        assert signature == attendue, (clauses, ports, signature)
    for voie, relation in relations.items():
        assert (relation is not None) == (voie in domaine), (voie, clauses, ports)
        if relation is not None:
            decisions = [evaluer(relation, ports, mot)
                         for mot in product((0, 1), repeat=len(ports))]
            assert decisions == table, (voie, clauses, ports, decisions, table)
    return {
        "sha256_dimacs": sha256(donnees).hexdigest(),
        "ports": ports,
        "voies_dans_le_domaine": domaine,
        "affectations_totales_testees": affectations,
        "mots": len(table),
        "oui": sum(table),
        "table_brute_ordre_lexicographique": signature,
    }


def tailles(chemin):
    lignes = []
    for r, h in ((1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (3, 1)):
        clauses, base = arbres(r, h)
        for graine in (None, 47, 1047):
            presentees, image, _ = presenter(clauses, graine)
            ports = tuple(image[x] for x in base)
            if graine == 1047:
                # Modifier le sens de lecture du premier port et la position des bits.
                ports = ports[1:] + (-ports[0],)
            lignes.append({"r": r, "h": h, "graine": graine,
                           **petit_cas(chemin, presentees, ports)})
    return lignes


def limites(chemin):
    paralleles = ((1, 2, 4), (-1, -2, 3), (-3,))
    cas = [
        ("triangle", ((1, -3, 4), (-1, 2), (-2, 3)), (4,), ("D",), "11"),
        ("aretes_paralleles_et_branche", paralleles, (4,), ("D",), "11"),
        ("cycle_et_arbre_sans_public", paralleles + ((5,), (-5,)), (4,), ("D",), "00"),
        ("deux_cycles", ((1, 2, 3), (-1, -2, -3)), (), ("D",), "1"),
        ("signes_identiques", ((1,), (1,)), (), (), "1"),
        ("trois_occurrences", ((1,), (-1,), (1,)), (), (), "0"),
        ("meme_clause", ((1, -1),), (), (), "1"),
        ("une_occurrence", ((1,),), (), (), "1"),
        ("clause_vide", ((),), (), ("P", "D"), "0"),
        ("aucune_clause", (), (), ("P", "D"), "1"),
        ("arbre_sans_public", ((1,), (-1,)), (), ("P", "D"), "0"),
        ("clause_publique_isolee", ((-1,),), (-1,), ("P", "D"), "01"),
        ("tautologie_projetée", ((2, 1), (-2, -1)), (1,), ("P", "D"), "11"),
        ("doublons_publics_et_clauses", ((1, 1), (1, 1)), (1,), ("P", "D"), "01"),
        ("noms_disperses", ((234569, -999911, -999911), (-234569, 13), (-999911, 999911)),
         (-13, 999911), ("P", "D"), "1110"),
    ]
    return {nom: {"clauses": clauses, **petit_cas(chemin, clauses, ports, domaine, table)}
            for nom, clauses, ports, domaine, table in cas}


def principal():
    chemin = ICI / "arbres-r9-h5.cnf"
    donnees = chemin.read_bytes()
    clauses, ports = arbres(9, 5)
    assert dimacs(clauses) == donnees
    relations = preparer(chemin, ports)
    assert all(relation is not None for relation in relations.values())
    # Conserver les octets des clauses de l'artefact, passer le mot en cube INCCNF.
    _, corps = donnees.split(b"\n", 1)
    formule = b"p inccnf\n" + corps
    version = subprocess.check_output([CADICAL, "--version"], text=True).strip()
    table = bytearray()
    for mot in product((0, 1), repeat=len(ports)):
        cube = tuple(lit if bit else -lit for lit, bit in zip(ports, mot))
        hypotheses = ("a " + " ".join(map(str, cube)) + " 0\n").encode("ascii")
        resultat = subprocess.run([CADICAL, "-q"], input=formule + hypotheses,
                                  capture_output=True, check=False)
        assert resultat.returncode in (10, 20), (cube, resultat.stderr)
        oui = resultat.returncode == 10
        if oui:
            modele = {int(lit) for ligne in resultat.stdout.splitlines()
                      if ligne.startswith(b"v ") for lit in ligne.split()[1:]} - {0}
            assert not any(-lit in modele for lit in modele), cube
            assert modele.issuperset(cube) and all(modele.intersection(c) for c in clauses), cube
        for voie, relation in relations.items():
            assert evaluer(relation, ports, mot) == oui, (voie, mot, oui)
        table.append(int(oui))
    assert len(table) == 1024 and sum(table) == 144
    return {
        "fichier": chemin.name,
        "sha256_dimacs": sha256(donnees).hexdigest(),
        "ports": ports,
        "solveur": f"CaDiCaL {version}",
        "mode": "Un cube INCCNF par mot, processus indépendant",
        "mots": len(table), "oui": sum(table), "non": len(table) - sum(table),
        "modeles_sat_verifies_sur_les_clauses_et_le_cube": sum(table),
        "sha256_verdicts_un_octet_par_mot_ordre_lexicographique": sha256(table).hexdigest(),
        "accords": {voie: len(table) for voie in relations},
    }


def main():
    with TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "controle.cnf"
        petites = tailles(chemin)
        temoins = limites(chemin)
    sortie = {
        "petites_tailles": petites,
        "temoins": temoins,
        "petits_mots": sum(ligne["mots"] for ligne in petites),
        "petites_affectations_totales": sum(ligne["affectations_totales_testees"] for ligne in petites),
        "mots_des_temoins": sum(ligne["mots"] for ligne in temoins.values()),
        "principal": principal(),
    }
    (ICI / "oracle.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=2) + "\n")
    print(f"{sortie['petits_mots']} mots aux petites tailles, {len(temoins)} témoins, "
          f"{sortie['principal']['mots']} comparaisons CaDiCaL par voie.")


if __name__ == "__main__":
    main()
