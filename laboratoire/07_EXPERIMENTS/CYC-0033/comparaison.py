"""Comparer trois prétraitements avant le même appel de décision sur un mot public."""

import argparse
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter_ns

from comptage import certificats_structurels, compter, lire_dimacs, retirer
from decision import decider
from cycle_xor import construire, dimacs, presenter

ICI = Path(__file__).resolve().parent
VOIES = ("directe", "comptage", "structure")


def preparer(clauses, ports, voie):
    if voie == "directe":
        return clauses, ()
    if voie == "comptage":
        certs = compter(clauses).certificats
    elif voie == "structure":
        _, certs = certificats_structurels(clauses)
    else:
        raise ValueError(f"Voie inconnue : {voie}")
    return retirer(clauses, certs, ports)


def relever_modele(clauses, ports, mot, resultat, certs):
    """Relever une décision OUI et vérifier son témoin sur chaque occurrence initiale."""
    vrais = {abs(p) for p, bit in zip(ports, mot) if (p > 0) == bool(bit)}
    vrais.update(resultat.vrais_prives)
    for cert in certs:
        vrais.difference_update(cert.domaine)
        vrais.update(cert.vrais)
    assert all(any((v > 0) == (abs(v) in vrais) for v in c) for c in clauses)
    return sorted(vrais)


def mesures(n, graine, chronos):
    k = 2 * n * n + 1
    original, ports, h = construire(n, k)
    presentation, image, ordre = presenter(original, graine)
    with TemporaryDirectory() as temporaire:
        fichier = Path(temporaire) / "commun.cnf"
        contenu = dimacs(presentation)
        fichier.write_bytes(contenu)
        clauses = tuple(lire_dimacs(fichier))
    ports = tuple(image[p] for p in ports)
    # Exhaustivité du banc jusqu'à huit ports ; quatre combinaisons des deux parités au-delà.
    valeurs = range(1 << n) if n <= 8 else (0, 1, 1 << (n - 1), (1 << (n - 1)) + 1)
    mots = [tuple(map(int, format(v, f"0{n}b"))) for v in valeurs]
    benchmark = dict(n=n, k=k, graine=graine, bord=ports, sha256=sha256(contenu).hexdigest(),
                     clauses=len(clauses), mots=len(mots), voies={})
    ident = f"{n}/{graine}"
    chronos[ident] = {}
    decisions_ref = []
    for voie in VOIES:
        debut = perf_counter_ns()
        residu, certs = preparer(clauses, ports, voie)
        prep = perf_counter_ns() - debut
        attendu = {abs(image[v]) for v in h}
        if voie == "structure":
            assert len(certs) == 1 and set(certs[0].domaine) == attendu
            c = certs[0]
            indices = tuple(i for i, clause in enumerate(clauses, 1) if not attendu.isdisjoint(map(abs, clause)))
            assert indices == c.indices and len(indices) == 3 * k
            assert sorted(ordre[i-1]+1 for i in indices) == list(range(4*n+1, len(clauses)+1))
            signes = {v if v in c.vrais else -v for v in c.domaine}
            assert all(not signes.isdisjoint(clauses[i-1]) for i in indices)
        else:
            assert not certs and residu == clauses
        groupes, verdicts = {}, []
        cout_final = 0
        for mot in mots:
            debut = perf_counter_ns()
            resultat = decider(residu, ports, mot)
            cout_final += perf_counter_ns() - debut
            assert resultat.oui == (sum(mot) % 2 == 0)
            if resultat.oui:
                relever_modele(clauses, ports, mot, resultat, certs)
            delta = 0 if voie == "structure" else 2 * k + (1 - mot[0]) * k
            assert resultat.clauses_residuelles == 2 * n + delta
            assert resultat.sommets == 2 * n + (0 if voie == "structure" else 4 * k)
            assert resultat.arcs_construits == resultat.visites_aller == resultat.visites_retour == 2 * (2*n+delta)
            assert resultat.occurrences_lues == len(residu)
            cle = f"x1={mot[0]}, {'OUI' if resultat.oui else 'NON'}"
            travail = asdict(resultat)
            del travail["vrais_prives"]
            if cle not in groupes:
                groupes[cle] = dict(effectif=0, travail_par_mot=travail)
            assert travail == groupes[cle]["travail_par_mot"]
            groupes[cle]["effectif"] += 1
            verdicts.append(resultat.oui)
        if voie == "directe":
            decisions_ref = verdicts
        else:
            assert verdicts == decisions_ref
        benchmark["voies"][voie] = dict(clauses_restantes=len(residu), retraits=len(clauses)-len(residu),
                                        groupes=groupes)
        chronos[ident][voie] = dict(preparation_ns=prep, cumul_decisions_ns=cout_final,
                                   nombre_decisions=len(mots))
    return benchmark


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path)
    parser.add_argument("--bord", type=int, nargs="+")
    parser.add_argument("--mot")
    parser.add_argument("--ecrire", action="store_true")
    parser.add_argument("--chronos", type=Path, help="enregistrer séparément les durées de ce passage")
    args = parser.parse_args()
    if args.cnf:
        if args.bord is None or args.mot is None or any(b not in "01" for b in args.mot):
            parser.error("Le DIMACS requiert --bord et --mot (bits dans l'ordre des ports).")
        clauses = tuple(lire_dimacs(args.cnf))
        mot = tuple(map(int, args.mot))
        sorties = {}
        for voie in VOIES:
            residu, certs = preparer(clauses, args.bord, voie)
            resultat = decider(residu, args.bord, mot)
            sorties[voie] = dict(oui=resultat.oui, retraits=len(clauses)-len(residu),
                                 travail=asdict(resultat))
            if resultat.oui:
                sorties[voie]["noms_vrais_modele_entier"] = relever_modele(clauses, args.bord, mot, resultat, certs)
        print(json.dumps(sorties, ensure_ascii=False, indent=2))
        return
    chronos = {}
    donnees = [mesures(n, graine, chronos) for n in (3, 5, 8, 12) for graine in (None, 3307)]
    contenu = json.dumps(donnees, ensure_ascii=False, indent=2) + "\n"
    archive = ICI / "comparaison.json"
    if args.ecrire:
        archive.write_text(contenu, encoding="utf-8")
    else:
        assert archive.read_text(encoding="utf-8") == contenu
    if args.chronos:
        args.chronos.write_text(json.dumps(chronos, indent=2) + "\n", encoding="utf-8")
    print(sum(c["mots"] for c in donnees), "mots vérifiés par chacune des trois voies",
          sha256(contenu.encode()).hexdigest())


if __name__ == "__main__":
    main()
