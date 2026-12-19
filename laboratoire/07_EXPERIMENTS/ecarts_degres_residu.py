"""CYC-0048. Rejeu avec python3 -B laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from itertools import combinations
from math import comb

from classes_passage_adjacent import monomes
from composantes_xor_pivots import arbres_monotones, composantes, secteur
from masse_sources_canalisantes import Tables
from rarete_compensation_classes import toutes_les_tables
from solde_complement_degres import population_bloc, relever, signes
from solde_selecteur_biaise import arrondir, noyau, tetes_admises


PAIRS = tuple(b for b in range(256) if signes(b) == 1)
IMPAIRS = tuple(b for b in range(256) if signes(b) == -1)


@dataclass(frozen=True)
class Mesure:
    c: int
    k: int
    w: int
    t: int
    hist_pair: tuple[int, ...]
    hist_impair: tuple[int, ...]


def mesurer(v):
    """Calculer les coûts par tri, par niveaux et par les 128 translations impaires."""
    paires, impaires = ([v[b] for b in parite] for parite in (PAIRS, IMPAIRS))
    hp, hi = (tuple(moitie.count(j) for j in range(9)) for moitie in (paires, impaires))
    p, q = ([sum(hist[t:]) for t in range(1, 9)] for hist in (hp, hi))
    c = sum(paires) - sum(impaires)
    w = sum(abs(a - b) for a, b in zip(sorted(paires), sorted(impaires)))
    tri = sorted(v)
    k = sum(tri[128:]) - sum(tri[:128])
    translations = [sum(abs(v[b] - v[b ^ z]) for b in PAIRS) for z in IMPAIRS]
    t = min(translations)
    assert c == sum(p) - sum(q) and w == sum(abs(a - b) for a, b in zip(p, q))
    assert k == sum(min(a + b, 256 - a - b) for a, b in zip(p, q))
    assert k - w == 2 * sum(min(a, b, 128 - a, 128 - b) for a, b in zip(p, q))
    assert abs(c) <= w <= t <= max(translations) <= k
    return Mesure(c, k, w, t, hp, hi)


def support(indices):
    return sum(1 << i for i in indices)


def degres(tailles, rayon):
    return [sum(tailles[b ^ (1 << a)] == rayon + 1 for a in range(8))
            if taille == rayon else 0 for b, taille in enumerate(tailles)]


def verifier_panel(couts):
    groupes = defaultdict(list)
    histogrammes = defaultdict(set)
    masses = Counter()
    totaux = Counter()
    y = ((1 << 17) - 1) ^ 7
    triples = [support(i) for i in combinations(range(17), 3)]
    for h in range(256):
        termes = monomes(h * 257)
        quadratiques = sum(m.bit_count() == 2 for m in termes)
        if 7 in termes or quadratiques < 2:
            continue
        assert signes(h) == 1 and len(Tables(3).essentiels(h)) == 3
        grands = [y | m for m in termes]
        admissibles = [i for i in triples if all(i & m != i for m in grands)]
        assert 7 in admissibles and len(admissibles) == (15 if quadratiques == 2 else 1)
        tailles = [couts[noyau(b, h)] for b in range(256)]
        v = degres(tailles, 6)
        m = mesurer(v)
        n = tailles.count(6)
        forte = 36 * 23 * m.k**2 > n**2
        profil = (quadratiques, n, m.c, m.k, m.w, m.t)
        groupes[profil].append(h)
        histogrammes[profil].add((m.hist_pair, m.hist_impair))
        masses[forte] += n
        if forte:
            totaux.update(C=m.c, K=m.k, W=m.w, T=m.t)
    attendus = {(2, 148, 16, 64, 16, 32): 24, (2, 72, 0, 0, 0, 0): 12,
                (2, 124, -8, 72, 8, 40): 12, (3, 188, 208, 208, 208, 208): 8,
                (3, 112, 0, 0, 0, 0): 4, (3, 144, 120, 312, 120, 168): 4}
    assert {k: len(v) for k, v in groupes.items()} == attendus
    assert masses == {True: 7120, False: 1312}
    assert totaux == dict(C=8 * 304, K=8 * 664, W=8 * 328, T=8 * 448)
    print('Panel, 6→7, 64 types × 256 positions. Histogrammes j=0…8 après masque.')
    print('nombre quadratiques | N | C | K | W | T | h (décimal) | histogrammes pair/impair')
    for profil, octets in sorted(groupes.items()):
        print(*profil, octets, sorted(histogrammes[profil]), sep=' | ')
    print('Population par L : 48 classes fortes, 7120 sources ; 16 nulles, 1312 sources. '
          'Total 8432. Dans le bloc de 17, les 680 triples sont testés : '
          '15 triples internes de dérivée constante pour 2 quadratiques, 1 pour 3.')
    print('Coefficients sur λ : K=664, T=448, W=328, C=304. Prix libre économisé=336 ; '
          'centre +304, rayon −664, borne gauche +968, borne droite −360.')


def verifier_quatre(couts):
    tables = Tables(4)
    sphere = {f for f, cout in enumerate(couts) if cout == 4}
    directs = {f for f in sphere if len({i for i, _, _ in tables.controles(f)}) >= 2}
    exclus = directs | population_bloc(sphere - directs, tables)
    residu = sphere - exclus
    volume = sum(c <= 4 for c in couts)
    assert (len(residu), len(exclus), volume) == (10624, 0, 13624)
    comptes = defaultdict(Counter)
    for h in range(256):
        fonctions = [noyau(b, h) for b in range(256)]
        tailles = [couts[f] for f in fonctions]
        valeurs = degres(tailles, 4)
        presents = [f in residu for f in fonctions]
        v = [d * present for d, present in zip(valeurs, presents)]
        initiale = mesurer(v)
        rho = (1 + signes(h)) // 2
        forte = 36 * (rho * initiale.k)**2 > sum(presents)**2
        distribue, commun = [], []
        for f, present, d in zip(fonctions, presents, v):
            if not present:
                distribue.append(False)
                commun.append(False)
                continue
            cas = secteur(composantes(tables, f), 7)
            poids = tables.poids_signe(f, (0, 1, 2))
            assert poids == rho * signes(f & 255)
            if cas.startswith('bloc'):
                distribue.append(False)
                commun.append(True)
            elif cas in ('fictives=2', 'fictives=3'):
                assert d == 0
                distribue.append(False)
                commun.append(False)
            else:
                assert poids == 1
                distribue.append(True)
                commun.append(False)
        for bloc, masque in (('R', presents), ('D', distribue), ('commun', commun)):
            mesure = initiale if bloc == 'R' else mesurer([d * ok for d, ok in zip(v, masque)])
            for filtre in (('entier', 'fort') if forte else ('entier', 'faible')):
                comptes[filtre, bloc].update(N=sum(masque), C=rho * mesure.c,
                                            K=rho * mesure.k, W=rho * mesure.w, T=rho * mesure.t)
    print(f'Contrôle n=M=4, p=2, I=(0,1,2), V={volume}, 8V={8 * volume}, '
          f'|R|={len(residu)}, exclus={len(exclus)}. Filtre fort initial identique pour chaque masque.')
    for filtre in ('fort', 'faible', 'entier'):
        r, d, commun = (comptes[filtre, bloc] for bloc in ('R', 'D', 'commun'))
        assert r['C'] == d['C'] + commun['C']
        print(f'{filtre} :')
        for bloc, mesures in [('R', r), ('D', d), ('commun', commun)]:
            print('  ' + bloc, *(f'{k}={mesures[k]}' for k in ('N', 'C', 'K', 'W', 'T')))
        print(f"  P_D={Fraction(d['C'], 8 * volume)} ; solde commun={Fraction(commun['C'], 8 * volume)} ; "
              f"prix libre commun={Fraction(commun['W'], 8 * volume)}")
    assert comptes['fort', 'R']['C'] == 10496 and comptes['fort', 'D']['C'] == 1440


def verifier_population():
    """Comparer le double comptage aux dérivées d'orbites entières de tables."""
    for n, d in ((7, 1), (8, 2)):
        tables = Tables(n)
        manquants = [support(a) for a in combinations(range(n), d)]
        mots = {}
        for a in manquants:
            mot = tables.plein
            for i, variable in enumerate(tables.x):
                if not a & (1 << i):
                    mot &= variable
            mots[a] = mot
        vus, effectifs = set(), Counter()
        for a, b in combinations(manquants, 2):
            if a & b:
                continue
            f = mots[a] ^ mots[b]
            assert composantes(tables, f) == ((1 << n) - 1,) and f not in vus
            vus.add(f)
            nombre = 0
            for triple in combinations(range(n), 3):
                i = support(triple)
                constant = abs(tables.poids_signe(f, triple)) == 1
                assert constant == bool((a & i) and (b & i))
                effectifs[i] += constant
                nombre += constant
            assert nombre <= d**2 * (n - 2)
        assert len(set(effectifs.values())) == 1
        fraction = Fraction(effectifs[7], len(vus))
        borne = Fraction(6 * d**2, n * (n - 1))
        assert fraction <= borne and (fraction == borne) == (d == 1)
        print(f'Population stable de tables, n={n}, d={d}, |P|={len(vus)}, '
              f'H au triple fixé={effectifs[7]}, masse relative={fraction}, borne={borne}.')


def verifier_volumes():
    e = tetes_admises(30, 20)
    l = comb(46, 14) * comb(32, 2) * 2**30 * e
    interieur = 2**50 * arbres_monotones(49)
    u = comb(98, 49) // 50 * 16**49 * 100**50
    assert 2**402 * l > u and 2**303 * interieur > u
    assert Fraction(l, interieur) <= Fraction(1471, 10**33)
    assert Fraction(336 * l, interieur) <= Fraction(4942, 10**31)
    print(f'49 : e30 admis={e}\nL={l}\nL0={interieur}\nU={u}')
    print('Quantités bornées par fractions exactes, décimales arrondies vers l’extérieur :')
    for nom, coef in [('λ', 1), ('population totale', 8432), ('fortes', 7120),
                      ('prix libre économisé', 336), ('gain gauche', 968), ('gain droit', 360)]:
        bas = arrondir(Fraction(coef * l, u), ROUND_FLOOR)
        haut = arrondir(Fraction(coef * l, interieur), ROUND_CEILING)
        print(f'  {nom} = {coef} λ ∈ [{bas}, {haut}]')
    print(f'  intérieur L0/U ≥ {arrondir(Fraction(interieur, u), ROUND_FLOOR)} > 2^−303')
    for n in (49, 52):
        borne = Fraction(6, n * (n - 1))
        assert borne == (Fraction(1, 392) if n == 49 else Fraction(1, 442))
        print(f'  n={n}, coefficient de population d=1 : {borne}.')


def verifier_presque_constante():
    for s in (4, 6, 8, 10, 46):
        # La dérivée du OU sur un bit vaut 1 + l'autre bit, sur deux elle vaut 1.
        if s <= 10:
            tables = Tables(s)
            table = tables.plein
            for j in range(0, s, 2):
                table &= tables.x[j] | tables.x[j + 1]
            assert not tables.controles(table)
        mesures = Counter()
        for i in combinations(range(s), 3):
            touches = len({x // 2 for x in i})
            simples = 2 * touches - 3
            minorite = Fraction(1, 2**simples) * Fraction(3, 4)**(s // 2 - touches)
            assert 0 < minorite <= Fraction(1, 2) and minorite <= Fraction(3, 4)**(s // 2 - 3)
            if s <= 10:
                assert tables.poids_signe(table, i) == 1 - 2 * minorite
            mesures[touches, minorite] += 1
        print(f'P_{s} : (paires touchées, minorité exacte, triples) = '
              f'{[(t, str(q), n) for (t, q), n in sorted(mesures.items())]}')
    print(f'49 : triples internes au bloc de 46, '
          f'{comb(46, 3)}/{comb(49, 3)}={Fraction(comb(46, 3), comb(49, 3))}. '
          'Calcul exhaustif des dérivées sur tables jusqu’à 10, factorisation exacte à 46.')


def verifier_damier():
    tables = Tables(9)
    x, y = tables.x[:3], tables.x[3:]
    fond = 0
    for a, b in [*zip(x, y), *zip(y, y[1:])]:
        fond ^= a & b
    for b in range(256):
        f = fond ^ relever(b, (0, 1, 2), 9)
        assert composantes(tables, f) == (511,) and not tables.controles(f)
        assert tables.poids_signe(f, (0, 1, 2)) == signes(b)
    for signe in (1, -1):
        # Les couleurs sont imposées, aucun coût minimal n'est inféré de ces tables.
        tailles = [49 if signes(b) == signe else 50 for b in range(256)]
        assert all(tailles[b ^ 255] == tailles[b] for b in range(256))
        mesure = mesurer(degres(tailles, 49))
        assert (mesure.c, mesure.k, mesure.w, mesure.t) == (1024 * signe, 1024, 1024, 1024)
    print('Damier formel : sur les 256 tables à 3+6 variables, bloc connexe, aucun contrôle, '
          'poids = parité signée. Avec couches imposées : C=±1024, W=T=K=1024.')


if __name__ == '__main__':
    couts_exacts = toutes_les_tables()
    verifier_panel(couts_exacts)
    verifier_quatre(couts_exacts)
    verifier_population()
    verifier_volumes()
    verifier_presque_constante()
    verifier_damier()
