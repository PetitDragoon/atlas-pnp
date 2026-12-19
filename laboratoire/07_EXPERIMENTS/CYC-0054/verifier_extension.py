"""Construire les témoins CYC-0054 et vérifier leurs DAG et modèles de retrait."""

import argparse
import json
import sys
from itertools import count, product
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / 'CYC-0049'))
from partage import appliquer_unites
from solveur import Bloc, Cellule, Preuve, chercher_modele, obligations
from verifier import verifier_modele, verifier_preuve

BASES = {
    'quatre_binaires': ([(1, 2), (1, -2), (-1, 2), (-1, -2)], [0, 0, 1, 1]),
    'chaine_unitaire': ([(1,), (-1, 2), (-2,)], [0, 1, 0]),
    'vide_encode': ([()], [0]),
}


def construire(base, partition, neutre):
    """Le constructeur reçoit explicitement le plan de partage."""
    dernier = max((abs(x) for clause in base for x in clause), default=0)
    frais = count(dernier + 1)
    commun = next(frais) if neutre else None
    clauses, coeurs, blocs = [], {}, []

    def axiome(*litteraux):
        clauses.append(litteraux)
        return len(clauses)

    for i, obligation in enumerate(base):
        groupe = i if neutre else partition[i]
        if groupe not in coeurs:
            axes = tuple(next(frais) for _ in range(4))
            cellules = {}
            for signes in product((1, -1), repeat=4):
                if signes == (1, 1, 1, 1):
                    continue
                a, b, c, d = (s * x for s, x in zip(signes, axes))
                u = commun if neutre and signes == (-1, 1, -1, 1) else next(frais)
                cellules[signes] = Cellule(axiome(a, b, u), axiome(c, d, -u), u)
            coeurs[groupe] = axes, cellules
        axes, cellules = coeurs[groupe]
        a, b, c, d = axes
        z, y, t = (next(frais) for _ in range(3))
        entree = Cellule(axiome(a, b, z), axiome(c, y, -z), z)
        sortie = Cellule(axiome(-y, d, t), axiome(-t, *obligation), t)
        blocs.append((groupe, Bloc(axes, cellules, (entree, y, sortie), obligation)))
    return next(frais) - 1, clauses, blocs


def fermer_base(preuve, ids):
    actives = {preuve.lignes[i]: i for i in ids}
    variables = sorted({abs(x) for c in actives for x in c})
    for x in variables:
        if () in actives:
            break
        positives = [c for c in actives if x in c]
        negatives = [c for c in actives if -x in c]
        suite = {c: i for c, i in actives.items() if x not in c and -x not in c}
        for p in positives:
            for q in negatives:
                union = (set(p) - {x}) | (set(q) - {-x})
                if any(-l in union for l in union):
                    continue
                i = preuve.res(actives[p], actives[q], x)
                suite[preuve.lignes[i]] = i
        actives = suite
    return actives[()]


def fabriquer():
    cas = []
    for nom, (base, partition) in BASES.items():
        for neutre in (False, True):
            n, cnf, blocs = construire(base, partition, neutre)
            preuve, connus, ids = Preuve(cnf), set(), []
            for groupe, bloc in blocs:
                if groupe in connus:
                    ids.append(appliquer_unites(preuve, bloc))
                else:
                    ids.append(obligations(preuve, bloc, 'selective'))
                    connus.add(groupe)
            racine = fermer_base(preuve, ids)
            modeles = []
            for i in range(len(cnf)):
                modele, _ = chercher_modele(n, cnf[:i] + cnf[i + 1:])
                modeles.append([l for l in modele['model'] if l > 0])
            cas.append(dict(base=nom, neutre=neutre, n=n, cnf=cnf,
                            preuve=dict(steps=preuve.etapes, root=racine),
                            modeles_positifs=modeles))
    return cas


def verifier(cas):
    attendus = {(nom, neutre) for nom in BASES for neutre in (False, True)}
    if len(cas) != len(attendus) or {(c['base'], c['neutre']) for c in cas} != attendus:
        raise ValueError('Jeu de certificats incomplet.')
    for temoin in cas:
        nom, neutre = temoin['base'], temoin['neutre']
        base, partition = BASES[nom]
        n, cnf, _ = construire(base, partition, neutre)
        if n != temoin['n'] or list(map(tuple, temoin['cnf'])) != cnf:
            raise ValueError('Le témoin ne correspond pas à la construction annoncée.')
        stats = verifier_preuve(cnf, temoin['preuve'])
        attendu = len(base) if neutre else len(set(partition))
        if (stats['quartiques_cone'], stats['axiomes_cone']) != (attendu, len(cnf)):
            raise ValueError('Quaternaires ou axiomes du cône incorrects.')
        modeles = temoin['modeles_positifs']
        if len(cnf) != len(modeles):
            raise ValueError('Un modèle par retrait est requis.')
        for i, positifs in enumerate(modeles):
            vrais = set(positifs)
            if len(vrais) != len(positifs) or not vrais <= set(range(1, n + 1)):
                raise ValueError('Modèle compact invalide.')
            modele = [v if v in vrais else -v for v in range(1, n + 1)]
            verifier_modele(n, cnf[:i] + cnf[i + 1:], {'model': modele})
            if set(modele).intersection(cnf[i]):
                raise ValueError('Le modèle satisfait aussi la clause retirée.')
        print(nom, 'pivot' if neutre else 'groupes', 'retraits', len(cnf),
              'quaternaires', attendu, 'inferences_cone', stats['etapes_cone'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reconstruire', action='store_true')
    args = parser.parse_args()
    fichier = ICI / 'certificats.json'
    if args.reconstruire:
        cas = fabriquer()
        verifier(cas)
        fichier.write_text(json.dumps(cas, separators=(',', ':')) + '\n')
    else:
        verifier(json.loads(fichier.read_text()))
