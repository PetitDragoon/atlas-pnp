"""Comparer deux compilations symboliques avec le même test final et les mêmes fichiers."""
import argparse
import json
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns

from assemblage import decision_compilee, preparer
from direct_affine import preparer_brut
from mesures44 import GRAINE, ICI, TAILLES, cercle, chemin, empreinte, preparer_lots, presentation
from pathlib import Path


def campagne(chrono):
    historique, p, _, _ = chemin(3, (1, 2))
    instances = [("chemin-40", None, historique, p)]
    instances.extend((f"cercle-r{r}-d{d}", d, *cercle(r, d)) for r, d in TAILLES)
    controles, temps = [], []
    with TemporaryDirectory() as dossier:
        for nom, d, clauses, ports in instances:
            lots = preparer_lots(nom, len(ports), d)
            for graine in (None, GRAINE):
                fichier, publics, digest = presentation(Path(dossier), nom, clauses, ports, graine)
                plan = preparer_brut(fichier, publics)
                mots, attendus = lots['lot']
                obtenus = bytes(decision_compilee(plan, m) for m in mots)
                assert obtenus == attendus
                controles.append(dict(cas=nom, graine=graine, fichier=digest, mots=len(mots),
                                      oui=sum(obtenus), verdicts=empreinte(obtenus), aretes=plan.aretes,
                                      circuits=plan.circuits, visites=plan.aretes_parcourues_aux_circuits))
                if graine is not None or not chrono:
                    continue
                for nature, (mots, attendus) in lots.items():
                    passages = {'brut': [], 'interfaces': []}
                    for i in range(6):
                        for voie in (tuple(passages) if i % 2 == 0 else tuple(reversed(passages))):
                            debut = perf_counter_ns()
                            plan = (preparer_brut(fichier, publics) if voie == 'brut' else
                                    preparer(fichier, publics, 'compile'))
                            pret = perf_counter_ns()
                            resultat = bytes(decision_compilee(plan, m) for m in mots)
                            fin = perf_counter_ns()
                            assert resultat == attendus
                            passages[voie].append(dict(preparation_ns=pret-debut,
                                                       decisions_ns=fin-pret, total_ns=fin-debut))
                    med = {v: {k: median(x[k] for x in lignes) for k in lignes[0]}
                           for v, lignes in passages.items()}
                    temps.append(dict(cas=nom, scenario=nature, passages=passages, medianes=med))
    return controles, temps


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chronos', action='store_true', help='mesurer et archiver les passages appariés')
    args = parser.parse_args()
    controles, temps = campagne(args.chronos)
    archive = ICI / 'affine-brut.json'
    if args.chronos:
        archive.write_text(json.dumps(dict(controles=controles, chronometres=temps), indent=2) + '\n')
    assert json.loads(archive.read_text())['controles'] == controles
    print(f'{len(controles)} présentations, {sum(c["mots"] for c in controles)} verdicts vérifiés.')
