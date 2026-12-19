"""Comparer découverte et réponses, lecture comprise, sur le même fichier aux deux attaches."""
from hashlib import sha256
from itertools import product
import argparse
import json
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import process_time_ns

from interface import ICI, MOTS, decider, lire_dimacs, preparer
from cycle_xor import construire, dimacs, presenter


def instance(n, k):
    clauses, ports, _ = construire(n, k)
    a1, a2 = 2*n + 1, 2*n + 3
    x2, x3 = ports[1:3]
    return clauses + ((-a1, x2), (a1, -x2), (-a2, x3), (a2, -x3)), ports


def oracle(mot):
    return sum(mot) % 2 == 0 and (mot[0] or mot[1] == mot[2])


def preparer_et_decider(fichier, ports, voie, mots):
    # Le temps total part avant la première lecture et finit après le dernier verdict.
    t0 = process_time_ns()
    formule, diag = preparer(fichier, ports, voie)
    t1 = process_time_ns()
    oui = visites = lectures = 0
    empreinte = sha256()
    for m in mots:
        d = decider(formule, ports, m)
        oui += d.oui
        lectures += d.occurrences_lues
        visites += d.visites_aller + d.visites_retour
        empreinte.update(bytes([d.oui]))
    t2 = process_time_ns()
    return dict(preparation_ns=t1-t0, decisions_ns=t2-t1, total_ns=t2-t0, oui=oui,
                non=len(mots)-oui, visites=visites, lectures=lectures,
                verdicts_sha256=empreinte.hexdigest()), diag


def controles(fichier, n, k, graine):
    brut, origine = instance(n, k)
    clauses, image, ordre = presenter(brut, graine)
    fichier.write_bytes(dimacs(clauses))
    # En plus du renommage, changer la position des ports et l'orientation de lecture des bits.
    indices = tuple(range(n)) if graine is None else tuple(reversed(range(n)))
    ports = tuple(image[origine[i]] if graine is None else abs(image[origine[i]]) for i in indices)
    blocs = []
    diags = []
    for voie in ("huit", "tomographie"):
        residu, d = preparer(fichier, ports, voie)
        assert set(map(abs,d["influents"])) == {abs(image[p]) for p in origine[:3]}
        assert set(ordre[i-1] for i in d["indices"]) == set(range(4*n, len(brut)))
        assert d["prives"] == 2*k and len(d["relation"]) == 2
        blocs.append(residu)
        diags.append(d)
    assert blocs[0] == blocs[1]
    formules = (clauses, *blocs)
    oui = non = 0
    mots = product((0,1), repeat=n) if n <= 8 else (
        m + (extra,) + (0,)*(n-4) for m in MOTS for extra in (0,1))
    for m in mots:
        lu = tuple(m[i] ^ int(ports[j] != image[origine[i]]) for j,i in enumerate(indices))
        reponses = [decider(f, ports, lu).oui for f in formules]
        assert reponses == [bool(oracle(m))]*3
        oui += reponses[0]
        non += not reponses[0]
    return dict(n=n, k=k, graine=graine, oui=oui, non=non, sha256=sha256(fichier.read_bytes()).hexdigest(),
                occurrences=len(brut), remplacees=len(diags[0]["indices"]), residuelles=len(blocs[0]),
                ports=ports, interface=diags[0]["interface"], support=diags[0]["support"],
                relation=diags[0]["relation"], huit=diags[0]["projection"],
                tomographie=diags[1]["projection"])


def chronometrer(fichier, ports, mots, repetitions, voies):
    attendu = sha256(bytes(bool(oracle(m)) for m in mots)).hexdigest()
    rotations = []
    for i in range(repetitions):
        passage = {}
        for voie in voies[i % len(voies):] + voies[:i % len(voies)]:
            mesures, _ = preparer_et_decider(fichier, ports, voie, mots)
            assert mesures["verdicts_sha256"] == attendu
            passage[voie] = mesures
        rotations.append(passage)
    resume = {}
    for voie in voies:
        resume[voie] = {k: median(lot[voie][k] for lot in rotations)
                        for k in ("preparation_ns", "decisions_ns", "total_ns")}
        resume[voie].update({k: rotations[0][voie][k] for k in ("oui","non","lectures","visites")})
    return dict(mots=len(mots), rotations=rotations, medianes=resume)


def chronometrer_phases(fichier, ports):
    """Isoler les phases dans des repasses, sans ajouter d'horloge aux mesures totales."""
    passages = []
    voies = ("huit", "tomographie")
    for i in range(12):
        passage = {}
        for voie in (voies if i % 2 == 0 else voies[::-1]):
            temps = {}
            precedent = process_time_ns()

            def jalon(etape):
                nonlocal precedent
                maintenant = process_time_ns()
                temps[etape] = maintenant - precedent
                precedent = maintenant

            preparer(fichier, ports, voie, jalon=jalon)
            passage[voie] = temps
        passages.append(passage)
    return dict(passages=passages, medianes_ns={
        v: {p: median(lot[v][p] for lot in passages) for p in passages[0][v]} for v in voies
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chronos", action="store_true", help="mesurer de nouveau les lots")
    parser.add_argument("--ecrire", action="store_true", help="inscrire les résultats déterministes")
    args = parser.parse_args()
    with TemporaryDirectory() as dossier:
        tmp = Path(dossier)/"courant.cnf"
        verifs = [controles(tmp, n, k, s) for n,k in ((3,3),(4,5),(6,73),(8,129),(12,289))
                  for s in (None,3601)]
    fichier = ICI/"cycle-12-deux-egalites.cnf"
    clauses, ports = instance(12, 289)
    if args.ecrire:
        fichier.write_bytes(dimacs(clauses))
    assert fichier.read_bytes() == dimacs(clauses)
    donnees = json.dumps(verifs, indent=2) + "\n"
    if args.ecrire:
        (ICI/"comparaison.json").write_text(donnees)
    assert (ICI/"comparaison.json").read_text() == donnees
    if args.chronos:
        tous = tuple(product((0,1),repeat=len(ports)))
        lots = {"un_oui": (tous[0],), "un_non_parite": (tous[1],),
                "un_non_interface_pair": (tous[513],), "lot_complet": tous}
        assert sum(tous[513])==2 and not oracle(tous[513])
        resultats = {nom: chronometrer(fichier, ports, mots, 6 if len(mots)==1 else 3,
                                        ("directe", "huit", "tomographie"))
                     for nom, mots in lots.items()}
        (ICI/"chronos.json").write_text(json.dumps(resultats, indent=2)+"\n")
        phases = chronometrer_phases(fichier, ports)
        (ICI/"phases.json").write_text(json.dumps(phases, indent=2)+"\n")
        for nom, lot in resultats.items():
            print(nom, lot["medianes"])
    print(len(verifs), "présentations,", sum(c["oui"]+c["non"] for c in verifs), "mots x trois voies.")


if __name__ == "__main__":
    main()
