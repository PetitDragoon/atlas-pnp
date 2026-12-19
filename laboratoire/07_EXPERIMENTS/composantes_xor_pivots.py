"""CYC-0041. Rejeu : python3 -B laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial

from masse_sources_canalisantes import Tables
from rarete_compensation_classes import classes, partitions_en_couches, toutes_les_tables
from solde_complement_degres import chaine, population_bloc, relever


def composantes(t, f):
    """Supports canoniques non vides, par transformée de Möbius puis unions."""
    anf = f
    for i, masque in enumerate(t.x):
        anf ^= (anf << (1 << i)) & masque
    blocs = []
    for support in range(1, 1 << t.n):
        if (anf >> support) & 1:
            disjoints = []
            for bloc in blocs:
                if bloc & support:
                    support |= bloc
                else:
                    disjoints.append(bloc)
            blocs = [*disjoints, support]
    return tuple(sorted(blocs))


def tables_arbres(t, monotones=False):
    """Formules à occurrence unique, sur chaque support et toutes les étiquettes."""
    @lru_cache(None)
    def construire(support):
        if support.bit_count() == 1:
            return {t.x[support.bit_length() - 1]}
        valeurs = set()
        a = (support - 1) & support
        while a:
            b = support ^ a
            if a < b:
                for x, y in product(construire(a), construire(b)):
                    valeurs.update((x & y, x | y))
                    if not monotones:
                        valeurs.update((x & ~y, ~x & y, x ^ y))
            a = (a - 1) & support
        return valeurs

    return construire((1 << t.n) - 1)


def voisins_octets(couts):
    t = Tables(3)
    x, y, z = t.x
    etoile = (x & y) ^ 1
    assert etoile == ((t.plein ^ (x ^ y)) & (x | (t.plein ^ z)))
    orbite = set()
    for perm in permutations(range(3)):
        image = relever(etoile, perm, 3)
        for masque in range(8):
            polarisee = sum(((image >> (v ^ masque)) & 1) << v for v in range(8))
            orbite.update((polarisee, polarisee ^ t.plein))
    assert all(couts[h * 257] == 3 for h in orbite)
    t5 = Tables(5)
    arbres = tables_arbres(t5)
    fonds = [relever(h, (3, 4), 5) for h in range(16) if len(Tables(2).essentiels(h)) == 2]
    profils, incidences, tests = Counter(), Counter(), Counter()
    for b in range(256):
        if len(t.essentiels(b)) != 2:
            continue
        degre = 0
        affine = b.bit_count() == 4
        for adresse in range(8):
            h = b ^ (1 << adresse)
            cout = couts[h * 257]
            assert len(t.essentiels(h)) == 3 and (cout == 3) == (h in orbite)
            assert cout in (2, 3)
            incidences[affine, cout] += 1
            degre += cout == 2
            # 5 variables essentielles nécessitent ≥4 portes. À 4 portes le DAG
            # élagué est un arbre et chaque entrée apparaît une seule fois.
            noyau = relever(h, (0, 1, 2), 5)
            for fond in fonds:
                cible = fond ^ noyau
                normalisee = cible ^ (t5.plein if cible & 1 else 0)
                assert (normalisee in arbres) == (cout == 2)
                # Borne haute constructive : circuit de h, porte de H, XOR.
                tests[cout + 2] += 1
        profils[degre] += 1
    assert incidences == {(False, 2): 144, (False, 3): 48, (True, 3): 48}
    assert profils == {0: 6, 6: 24} and tests == {4: 1440, 5: 960}
    print(f'Octet b★={etoile:#04x}, orbite NPN de {len(orbite)} tables. '
          f'(source affine, coût ternaire), incidences : {sorted(incidences.items())}.')
    print(f'30 sources × 8 basculements. Degrés : {sorted(profils.items())}. '
          f'Contrôle sur {len(fonds)} fonds bivariés différents : {sorted(tests.items())} '
          'couples de coûts exacts 4 et 5, respectivement.')


def secteur(blocs, triple):
    tailles = sorted(((b & triple).bit_count() for b in blocs if b & triple), reverse=True)
    fictives = 3 - sum(tailles)
    if fictives:
        return f'fictives={fictives}'
    if tailles == [3]:
        commun = next(b for b in blocs if b & triple == triple)
        return f'bloc {commun.bit_count()}'
    return '+'.join(map(str, tailles))


def partition_triples(blocs, n):
    d = n - sum(b.bit_count() for b in blocs)
    m = n - d
    tailles = [b.bit_count() for b in blocs]
    compte = Counter()
    for taille in tailles:
        compte[f'bloc {taille}'] += comb(taille, 3)
        compte['2+1'] += comb(taille, 2) * (m - taille)
    compte['1+1+1'] = sum(x * y * z for x, y, z in combinations(tailles, 3))
    for i in range(1, 4):
        compte[f'fictives={i}'] = comb(d, i) * comb(m, 3 - i)
    return +compte


def panel_et_secteurs(couts, blocs):
    t = Tables(4)
    sphere6 = {f for f, cout in enumerate(couts) if cout == 6}
    fortes = {h.r for h in classes(couts, 6, sphere6, range(1, 255)) if h.forte(23)}
    ternaires = Tables(3)
    assert all(len(ternaires.essentiels(r)) == 3 for r in fortes)
    assert all(blocs[b | ((b ^ r) << 8)] == (15,) for r in fortes for b in range(256))
    print(f'Dans ces {len(fortes)} types, la différence extérieure dépend des trois pivots ; '
          f'les {len(fortes)*256} positions sont connexes (tous coûts).')
    degres = Counter()
    for f in sphere6:
        if ((f >> 8) ^ (f & 255)) in fortes:
            assert blocs[f] == (15,)
            degres[sum(couts[f ^ (257 << a)] == 7 for a in range(8))] += 1
    assert len(fortes) == 72 and sum(degres.values()) == 10192 and degres[0] > 0
    print(f'Greffe à 49 : {len(fortes)} types et {sum(degres.values())} sources sur quatre '
          f'variables, toutes connexes ; histogramme j : {sorted(degres.items())}.')
    volume = sum(c <= 4 for c in couts)
    sphere = {f for f, c in enumerate(couts) if c == 4}
    directs = {f for f in sphere if len({i for i, _, _ in t.controles(f)}) >= 2}
    sources = sphere - directs - population_bloc(sphere - directs, t)
    fortes = {h.r for h in classes(couts, 4, sources, range(256)) if h.forte(1)}
    effectifs, soldes, nuls = Counter(), Counter(), Counter()
    fictives_par_degre = Counter()
    for f, partition in enumerate(blocs):
        if sum(b.bit_count() for b in partition) < 2:
            continue
        nombre = 3 - sum((b & 7).bit_count() for b in partition)
        if nombre:
            j = sum(couts[f ^ (257 << a)] == couts[f] + 1 for a in range(8))
            assert (j == 0) if nombre >= 2 else (j % 2 == 0)
            fictives_par_degre[nombre, j] += 1
    print(f'Contrôle sur toutes les tables multivariées à 4 entrées et leur rayon propre : '
          f'((nombre de fictives du triple, j), sources)={sorted(fictives_par_degre.items())}.')
    for f in sphere:
        r = (f >> 8) ^ (f & 255)
        cas = secteur(blocs[f], 7)
        j = sum(couts[f ^ (257 << a)] == 5 for a in range(8))
        if cas in ('fictives=2', 'fictives=3'):
            assert j == 0
        if cas == 'fictives=1':
            assert j % 2 == 0
        poids = t.poids_signe(f, (0, 1, 2))
        if not cas.startswith('bloc'):
            assert poids == 1
        if f in sources and r in fortes:
            effectifs[cas] += 1
            nuls[cas] += j == 0
            soldes[cas] += int(poids * j)
    assert (len(fortes), sum(effectifs.values()), sum(soldes.values())) == (114, 5896, 10496)
    print(f'n=M=4, p=2 ; V={volume}, |S|={len(sphere)}, |R|={len(sources)}, '
          f'{len(fortes)} orbites fortes. Secteur | effectif fort | j=0 | Σ poids·j | solde / (8V)')
    for cas in ('bloc 4', 'bloc 3', '2+1', '1+1+1', 'fictives=1', 'fictives=2', 'fictives=3'):
        print(f'  {cas} | {effectifs[cas]} | {nuls[cas]} | {soldes[cas]} | '
              f'{Fraction(soldes[cas], 8 * volume)}')
    print(f'  Total | {sum(effectifs.values())} | {sum(nuls.values())} | '
          f'{sum(soldes.values())} | {Fraction(sum(soldes.values()), 8 * volume)}')
    triples = [15 ^ (1 << i) for i in range(4)]
    for partition in set(blocs):
        observe = Counter(secteur(partition, triple) for triple in triples)
        assert observe == partition_triples(partition, 4)
    print('Partition vérifiée pour les 4 triples et toutes les partitions des 65 536 tables.')


def constantes_connexes(h):
    a = [0]
    for v in range(1, h + 1):
        total = 1 << ((1 << v) - 1)
        fictive = 1 << ((1 << (v - 1)) - 1)
        connues = sum(comb(v - 1, j - 1) * a[j] * (1 << ((1 << (v - j)) - 1))
                      for j in range(1, v))
        a.append(total - fictive - connues)
    return a


def volume_petits_blocs(n, a):
    totaux = [1]
    for v in range(1, n + 1):
        totaux.append(totaux[v - 1] + sum(
            comb(v - 1, j - 1) * a[j] * totaux[v - j]
            for j in range(1, min(v, len(a) - 1) + 1)))
    return 2 * totaux[n]


def arbres_monotones(n):
    # c_v compte les arbres réduits à racine ET ; F_v est ici le nombre de
    # fonctions monotones à occurrence unique, singletons et vide inclus.
    c, f = [0, 1], [1, 1]
    for v in range(2, n + 1):
        c.append(sum(comb(v - 1, j - 1) * c[j] * f[v - j] for j in range(1, v)))
        f.append(2 * c[v])
    return c[n]


def verifier_injection(couts, n, couples):
    t = Tables(n)
    repetition = 257 if n == 3 else 1
    volume = {f for f in range(t.plein + 1) if couts[f * repetition] <= n}
    partitions = {f: composantes(t, f) for f in volume}
    chaines = {}
    for support in range(1, 1 << n):
        variables = [i for i in range(n) if (support >> i) & 1]
        s = len(variables)
        if s < 2:
            continue
        famille = set()
        for ordre, adr in product(permutations(variables), range(1 << n)):
            g = chaine(t, ordre, adr)
            famille.add(g ^ (t.plein if g & 1 else 0))
        assert len(famille) == 2**(s - 1) * factorial(s)
        chaines[support] = famille
    comptes = Counter()
    codes = set()
    marques_ambigues = 0
    for f, partition in partitions.items():
        for k, r in couples:
            for choix in combinations([b for b in partition if b.bit_count() == k], r):
                support = sum(choix)
                fond = f
                for i in range(n):
                    if support & (1 << i):
                        fond = t.fixer(fond, i, 0)
                ancien = fond ^ f
                for g in chaines[support]:
                    image = fond ^ g
                    assert image in volume and support in partitions[image]
                    candidats = [b for b in partitions[image] if b.bit_count() == k * r]
                    marques_ambigues += len(candidats) > 1
                    recupere = image
                    for i in range(n):
                        if support & (1 << i):
                            recupere = t.fixer(recupere, i, 0)
                    assert (recupere ^ ancien, image ^ recupere) == (f, g)
                    code = (k, r, image, support, ancien)
                    assert code not in codes
                    codes.add(code)
                    comptes[k, r] += 1
    print(f'Injection n=M={n}, V={len(volume)} : {len(codes)} messages distincts et décodés, '
          f'{marques_ambigues} avec plusieurs marques possibles de taille kr ; '
          f'((k,r), messages)={sorted(comptes.items())}.')
    if n == 4:
        assert marques_ambigues > 0


def borne_contact(n, k, ak):
    facteur = Fraction(ak, 2**k * factorial(k))
    total = Fraction(0)
    for j in range(1, n // k + 1):
        queue = Fraction(1)
        for r in range(1, j + 1):
            if k * r >= 2:
                moment = Fraction(2 * (n // (k * r)), factorial(r)) * facteur**r
                queue = min(queue, moment / comb(j, r))
        # math.comb(x,3) vaut 0 pour x=0,1,2.
        ecart = comb(n - k * (j - 1), 3) - comb(n - k * j, 3)
        total += Fraction(ecart, comb(n, 3)) * queue
    return total


def arrondi_superieur(q, chiffres=6):
    entier = -((-q.numerator * 10**chiffres) // q.denominator)
    unite, decimales = divmod(entier, 10**chiffres)
    return f'{unite},{decimales:0{chiffres}d}'


def reperes(couts, blocs):
    a = constantes_connexes(4)
    assert a == [0, 1, 4, 96, 31840]
    for h in range(5):
        effectif = sum(all(b.bit_count() <= h for b in partition) for partition in blocs)
        assert effectif == volume_petits_blocs(4, a[:h + 1])
    for n in (2, 3, 4):
        t = Tables(n)
        monotones = tables_arbres(t, monotones=True)
        toutes = {sum(((f >> (v ^ masque)) & 1) << v for v in range(1 << n))
                  for f in monotones for masque in range(1 << n)}
        assert len(monotones) == 2 * arbres_monotones(n)
        assert len(toutes) == (1 << (n + 1)) * arbres_monotones(n)
        assert all(couts[relever(f, range(n), 4)] == n - 1 for f in toutes)
        print(f'Arbres unates étiquetés à {n} variables : {len(monotones)} monotones, '
              f'{len(toutes)} avec polarités, tous de coût {n-1}.')
    print(f'Fonctions essentielles connexes normalisées a_1…a_4={a[1:]}. '
          'D_4(h) confronté aux 65 536 tables pour h=0,…,4.')
    for m in range(4, 8):
        partitions = [Counter(b.bit_count() for b in bs) for f, bs in enumerate(blocs) if couts[f] <= m]
        for k in range(1, 5):
            for r in range(1, 4 // k + 1):
                if k*r < 2:
                    continue
                gauche = sum(comb(p[k], r) for p in partitions)
                marques = sum(p[k*r] for p in partitions)
                facteur = Fraction(a[k], 2**k * factorial(k))
                assert gauche <= 2 * facteur**r * marques / factorial(r)
    print('Borne factorielle par le nombre réel de blocs marqués vérifiée sur toutes '
          'les boules n=4, M=4,…,7 et tous les couples (k,r) tels que 2≤kr≤4.')
    for n, m in ((49, 49), (52, 104)):
        print(f'n={n}, M={m}.')
        for k in range(1, 5):
            borne = borne_contact(n, k, a[k])
            print(f'  Contact k={k}, borne exacte {borne} ; arrondi supérieur {arrondi_superieur(borne)}.')
        un_deux = min(1, borne_contact(n, 1, a[1]) + borne_contact(n, 2, a[2]))
        print(f'  Contact k=1 ou 2, borne exacte {un_deux} ; '
              f'arrondi supérieur {arrondi_superieur(un_deux)}.')
        triples = comb(n, 3)
        print(f'  Bloc commun de 4 : coefficient {Fraction(4 * (n // 4), triples)} ; '
              f'trois singletons : {Fraction(n // 3, 24 * triples)} ; '
              f'bloc commun ≤⌊n/5⌋ : {Fraction((n//5-1)*(n//5-2), (n-1)*(n-2))}.')
        couches = (1 << (n + 1)) * partitions_en_couches(n)[n]
        arbres = (1 << (n + 1)) * arbres_monotones(n)
        d3 = volume_petits_blocs(n, a[:4])
        d4 = volume_petits_blocs(n, a)
        exp3, exp4 = (48, 8) if n == 49 else (53, 9)
        assert (d3 << exp3) < couches and (d4 << exp4) < arbres
        print(f'  D_n(3)={d3}, V≥2^(n+1)A_n={couches}, D_n(3)/V < 2^(−{exp3}).')
        print(f'  D_n(4)={d4}, V≥2^(n+1)c_n={arbres}, D_n(4)/V ≤ '
              f'{Fraction(d4, arbres)} < 2^(−{exp4}).')
        print(f'  Hors bloc commun ≥5 : au plus 1 − '
              f'{Fraction(10, triples) * (1 - Fraction(d4, arbres))} sur la boule.')


def verifier_interpolation():
    n, t = 4, Tables(4)
    sous_ensembles = range(1 << n)
    triples = [s for s in sous_ensembles if s.bit_count() == 3]

    def differences(f):
        derivees = [f]
        for i in range(n):
            derivees.extend([t.fixer(g, i, 0) ^ t.fixer(g, i, 1) for g in derivees])
        return derivees

    # L'identité de Taylor est linéaire en f : les seize indicatrices de point
    # forment une base. Chaque base a et chaque déplacement z sont testés.
    controles = 0
    for point in sous_ensembles:
        f = 1 << point
        derivees = differences(f)
        for a, z in product(sous_ensembles, repeat=2):
            termes = 0
            for support in sous_ensembles:
                if support & z != support or support.bit_count() > 3:
                    continue
                suite = z & ~((1 << support.bit_length()) - 1) if support.bit_count() == 3 else 0
                termes ^= (derivees[support] >> (a ^ suite)) & 1
            assert termes == (f >> (a ^ z)) & 1
            controles += 1
    # RM(3,4) est l'hyperplan de poids pair : le coefficient de degré quatre
    # est la parité des 16 bits. Pour une table impaire une correction suffit.
    hist = Counter()
    for f in range(1 << 16):
        somme = 0
        for s in triples:
            dehors = 15 ^ s
            face0 = t.plein ^ t.x[dehors.bit_length() - 1]
            v0 = (f & face0).bit_count() % 2
            v1 = (f & (t.plein ^ face0)).bit_count() % 2
            somme += int(v0 != v1)  # deux fois µ_I
        dist_absolue = f.bit_count() % 2
        assert dist_absolue <= somme  # dist/16 ≤ Σµ_I/8.
        hist[dist_absolue, somme] += 1
    print(f'Interpolation, n=4 : {controles} tests ponctuels sur une base linéaire. '
          f'((distance absolue à RM(3,4), 2Σµ_I), effectif)={sorted(hist.items())}.')


def main():
    couts = toutes_les_tables()
    t = Tables(4)
    blocs = [composantes(t, f) for f in range(65536)]
    voisins_octets(couts)
    panel_et_secteurs(couts, blocs)
    verifier_injection(couts, 3, ((1, 2), (1, 3), (2, 1), (3, 1)))
    verifier_injection(couts, 4, ((1, 2), (2, 1), (2, 2)))
    reperes(couts, blocs)
    verifier_interpolation()


if __name__ == '__main__':
    main()
