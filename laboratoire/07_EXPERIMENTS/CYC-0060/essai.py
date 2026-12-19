"""Reconstituer le DIMACS publié, exhaustions et contrôles des mutations."""

from itertools import combinations, permutations, product
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

from compter import depuis_dimacs

ICI = Path(__file__).resolve().parent


def coeur(ordre):
    tour = tuple(ordre) * 2
    return {tuple(sorted(s * x for x in tour[i:i + 3]))
            for i in range(len(ordre)) for s in (1, -1)}


def brouiller(n, regles, graine, chemin):
    rng = Random(graine)
    noms = list(range(1, n + 1))
    rng.shuffle(noms)
    lignes = []
    for c in sorted(regles):
        ligne = [noms[abs(x) - 1] * (1 if x > 0 else -1) for x in c]
        rng.shuffle(ligne)
        lignes.append(ligne)
    rng.shuffle(lignes)
    chemin.write_text(f'p cnf {n} {len(lignes)}\n' + ''.join(
        ' '.join(map(str, [*c, 0])) + '\n' for c in lignes))


def oracle(n, clauses):
    return sum(all(any(bits[abs(l) - 1] == (l > 0) for l in c) for c in clauses)
               for bits in product((False, True), repeat=n))


def valide_certificat(fichier, resultat):
    # Lecture indépendante des exemplaires générés (une clause complète par ligne).
    entete, *lignes = fichier.read_text().splitlines()
    n = int(entete.split()[2])
    brut = {tuple(sorted(set(map(int, ligne.split()[:-1])))) for ligne in lignes}
    cnf = {c for c in brut if not any(-x in c for x in c)}
    ordre = resultat['ordre']
    assert sorted(ordre) == list(range(1, n + 1))
    reste = {tuple(sorted(c)) for c in resultat['supplementaires']}
    assert coeur(ordre) <= cnf and cnf - coeur(ordre) == reste
    paire = set(resultat['centre'])
    exclue = resultat['exception']
    if exclue is not None:
        reste.remove(tuple(sorted(exclue)))
    if reste:
        assert len(paire) == 2 and all(paire <= set(c) and len(c) == 3 for c in reste)
    assert resultat['modeles'] == sum(t['signe'] * t['valeur'] for t in resultat['termes'])


def petits_exhaustifs(fichier):
    n = 5
    naturel = coeur(range(1, n + 1))
    cercles = [coeur((1, *p)) for p in permutations(range(2, n + 1)) if p[0] < p[-1]]
    universe = {tuple(sorted(x * s for x, s in zip(triple, signes)))
                for triple in combinations(range(1, n + 1), 3)
                for signes in product((-1, 1), repeat=3)}
    exterieures = sorted(universe - naturel)
    comptes = dict(acceptes=0, refuses=0, affectations_par_fichier=2 ** n,
                   ordres_non_orientes_par_fichier=len(cercles))
    for k in range(3):
        for extras in combinations(exterieures, k):
            cnf = naturel.union(extras)
            admis = False
            for cycle in cercles:
                if cycle <= cnf:
                    reste = cnf - cycle
                    if not reste or len(set.intersection(*(set(c) for c in reste))) >= 2:
                        admis = True
                        break
            verite = oracle(n, cnf)
            brouiller(n, cnf, sum(comptes[key] for key in ('acceptes', 'refuses')), fichier)
            recu = depuis_dimacs(fichier)
            assert (recu['statut'] == 'COMPTE_CERTIFIE') == admis
            if admis:
                valide_certificat(fichier, recu)
                assert recu['modeles'] == verite
            else:
                assert 'modeles' not in recu
            comptes['acceptes' if admis else 'refuses'] += 1
    return comptes


def variantes(fichier):
    # L’ordre initial n’est fourni qu’au générateur et à l’oracle brut.
    n = 7
    base = coeur(range(1, n + 1))
    exemples = {
        'origine': ([(1, 2, -3), (1, 2, -4)], True, True),
        'autre_paire': ([(1, 2, -3), (1, -3, -4)], True, True),
        'perte_par_remplacement': ([(1, 2, -3), (1, 5, -4)], False, True),
        'perte_par_suppression': ([(1, 2, -3), (1, -4)], False, True),
        'absorbee_fenetre': ([(1, 2, -3), (1, 2, -4), (1, 7, 6)], True, True),
        'deux_polarites_petale': ([(1, -3, 5), (1, -3, -5)], True, True),
        'deux_uniformes_hors_cercle': ([(1, 3, 5), (-1, -3, -5)], False, False),
        'deux_dissidentes': ([(1, 2, -3), (1, -4, 5), (1, -6, 7)], False, False),
        'doublons_et_tautologie': ([(1, 2, -3), (1, 2, -3), (-3, 1, 2, 2), (-1, 1)], True, True),
    }
    mesures = {}
    for nom, (extras, strict, souple) in exemples.items():
        regles = [*base, *extras]
        brut = oracle(n, regles)
        for graine in (7, 35, 60):
            brouiller(n, regles, graine, fichier)
            if graine == 60 and nom in ('perte_par_suppression', 'perte_par_remplacement'):
                (ICI / f'{nom}-7.cnf').write_bytes(fichier.read_bytes())
            details = {}
            for option, attendu in ((False, strict), (True, souple)):
                recu = depuis_dimacs(fichier, option)
                assert (recu['statut'] == 'COMPTE_CERTIFIE') == attendu, (nom, recu)
                if attendu:
                    valide_certificat(fichier, recu)
                    assert recu['modeles'] == brut
                details['exception' if option else 'strict'] = recu.get('modeles', recu.get('raison'))
        mesures[nom] = dict(oracle=brut, **details)
    return mesures


def famille(t):
    n = 2 * (t + 2)
    return n, [*coeur(range(1, n + 1)), *((1, 3, z) for z in range(5, n, 2))]


def main():
    mesures = {}
    with TemporaryDirectory() as dossier:
        petit = Path(dossier) / 'melange.cnf'
        mesures['petits'] = petits_exhaustifs(petit)
        mesures['variantes'] = variantes(petit)
        mesures['croissance'] = []
        for t in (4, 20, 80, 320):
            n, clauses = famille(t)
            chemin = ICI / 'temoin-44.cnf' if t == 20 else petit
            brouiller(n, clauses, 2935, chemin)
            r = depuis_dimacs(chemin)
            valide_certificat(chemin, r)
            assert r['supports_opposes'] == n and len(r['supplementaires']) == t
            assert r['transferts'] == 3 and r['exception'] is None
            if t == 20:
                assert [x['valeur'] for x in r['termes']] == [1568397606, 350704367, 4]
                assert r['modeles'] == 1217693243
                mesures['temoin'] = r
            mesures['croissance'].append(dict(n=n, t=t, supports=r['supports_opposes'],
                                              transferts=r['transferts'], bits=r['modeles'].bit_length()))
    (ICI / 'mesures.json').write_text(json.dumps(mesures, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in mesures.items() if k != 'temoin'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
