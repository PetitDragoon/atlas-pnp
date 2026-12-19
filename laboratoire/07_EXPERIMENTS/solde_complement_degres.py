"""CYC-0034. Rejeu des soldes signés, du code de pivot et de la greffe."""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt

from masse_sources_canalisantes import Tables
from orientations_tailles_adjacentes import couts_quatre_entrees


def signes(octet):
    return 1 if octet.bit_count() % 2 == 0 else -1


def relever(table, indices, n):
    """Recopier la petite table sur les coordonnées choisies dans cet ordre."""
    positions = [sum(((point >> i) & 1) << j for j, i in enumerate(indices))
                 for point in range(1 << n)]
    return sum(((table >> position) & 1) << point for point, position in enumerate(positions))


def population_bloc(sphere, tables):
    """Toutes les partitions P, X, Y et toutes les tables de A,h pour n=4, p=2."""
    population = set()
    for pivots in combinations(range(4), 2):
        dehors = sorted(set(range(4)) - set(pivots))
        for taille_x in range(len(dehors)):
            for x in combinations(dehors, taille_x):
                y = sorted(set(dehors) - set(x))
                for a in range(1, (1 << (1 << len(y))) - 1):
                    fond = relever(a, y, 4)
                    for h in range(1, 1 << (1 << len(x))):
                        coeur = relever(h, x, 4)
                        for adresse in range(4):
                            m = relever(1 << adresse, pivots, 4)
                            f = fond ^ (coeur & m)
                            if f in sphere:
                                assert not tables.controles(f)
                                population.add(f)
    return population


def strates(couts, groupes, triple):
    """Deux signes d'origine mesurés séparément pour chacun des huit mintermes."""
    (dehors,) = set(range(4)) - set(triple)
    masques = [relever(1 << a, triple, 4) for a in range(8)]
    section1 = Tables(4).x[dehors]
    comptes, observes = Counter(), Counter()
    degres = {}
    for f, categories in groupes.items():
        faces = (signes(f & (65535 ^ section1)), signes(f & section1))
        w = sum(faces) // 2
        voisins = [a for a, m in enumerate(masques) if couts.get(f ^ m) == 5]
        d = len(voisins)
        degres[f] = d
        for groupe in categories:
            comptes[groupe, d, w] += 1
            for a in voisins:
                for y, signe in enumerate(faces):
                    observes[groupe, d, a, y] += signe
    for groupe, d, _ in comptes:
        numerateur = d * (comptes[groupe, d, 1] - comptes[groupe, d, -1])
        for a, y in product(range(8), range(2)):
            assert 8 * observes[groupe, d, a, y] == numerateur
    return comptes, observes, degres


def verifier_cube(ensemble, degres, nom, volume, solde):
    """Publier les extrêmes exacts disponibles avec les seules marges indiquées."""
    brute = brute_ponderee = ecart = exact = 0
    prefix = (0, 64, 128, 192, 256)
    bas, haut = Counter(), Counter()
    strates_critere = Counter()
    for r in range(256):
        rho = (1 + signes(r)) // 2
        valeurs = []
        effectif = 0
        for b in range(256):
            f = b | ((b ^ r) << 8)
            valeurs.append(degres[f] if f in ensemble else 0)
            effectif += f in ensemble
        masse = sum(valeurs)
        brute += masse
        brute_ponderee += rho * masse
        classe = sum(signes(b) * v for b, v in enumerate(valeurs))
        exact += rho * classe
        trie = sorted(valeurs)
        k = sum(trie[128:]) - sum(trie[:128])
        hauteurs = [sum(v >= t for v in valeurs) for t in range(1, 9)]
        assert k == sum(min(h, 256 - h) for h in hauteurs)
        assert abs(classe) <= k <= masse
        ecart += rho * k
        # k_calendrier=1 ici, donc 8η=1/6. Le degré nul compte dans N_O.
        retenue = 6 * rho * k <= effectif
        strates_critere[retenue, 'classes'] += 1
        strates_critere[retenue, 'non_vides'] += effectif > 0
        strates_critere[retenue, 'sources'] += effectif
        strates_critere[retenue, 'borne'] += rho * k
        strates_critere[retenue, 'solde'] += rho * classe
        for nb in prefix:
            connu = sum(signes(b) * v for b, v in enumerate(valeurs[:nb]))
            reste = sorted(valeurs[nb:])
            pairs = sum(signes(b) > 0 for b in range(nb, 256))
            lo = connu + 2 * sum(reste[:pairs]) - sum(reste)
            hi = connu + 2 * sum(reste[len(reste) - pairs:]) - sum(reste)
            assert lo <= classe <= hi
            bas[nb] += rho * lo
            haut[nb] += rho * hi
    assert (bas[0], haut[0]) == (-ecart, ecart)
    assert exact == bas[256] == haut[256] == 8 * solde
    print(f'cube {nom}: classes=256 octets/classe=256 denominateur={8 * volume} '
          f'somme_d={brute} somme_abs_rho_d={brute_ponderee} somme_abs_rho_K={ecart} '
          f'somme_rho_signee={exact}')
    for retenue in (True, False):
        mesures = ' '.join(f'{cle}={strates_critere[retenue, cle]}'
                           for cle in ('classes', 'non_vides', 'sources', 'borne', 'solde'))
        print(f'  critere_6_abs_rho_K_le_N={retenue} {mesures}')
    for nb in prefix:
        centre = Fraction(bas[nb] + haut[nb], 2)
        rayon = Fraction(haut[nb] - bas[nb], 2)
        print(f'  octets_signes_par_classe={nb} numerateurs=[{bas[nb]},{haut[nb]}] '
              f'centre={centre} rayon={rayon} rayon_sur_8V={rayon / (8 * volume)}')


def verifier_quatre_entrees():
    couts = couts_quatre_entrees()
    t = Tables(4)
    volume = sum(s <= 4 for s in couts.values())
    sphere = {f for f, s in couts.items() if s == 4}
    bloc = population_bloc(sphere, t)
    groupes = {}
    for f in sphere:
        controles = len({i for i, _, _ in t.controles(f)})
        assert controles < 2
        groupes[f] = (str(controles), 'D', 'U' if f in bloc else 'R')
    comptes, observes, degres = strates(couts, groupes, (0, 1, 2))
    for triple in combinations(range(4), 3):
        if triple != (0, 1, 2):
            autres, autres_observes, _ = strates(couts, groupes, triple)
            assert autres == comptes and autres_observes == observes
    assert (volume, len(sphere)) == (13624, 10624)
    print(f'n=M=4 p=2 V={volume} S_M={len(sphere)} K_2=0 8V={8 * volume}')
    print('groupe d effectif w+ w0 w- somme_w d*somme_w observe_111_origine_0')
    soldes = Counter()
    for groupe in ('0', '1', 'D', 'U', 'R'):
        for d in range(9):
            p, z, m = (comptes[groupe, d, w] for w in (1, 0, -1))
            delta = observes[groupe, d, 7, 0]
            soldes[groupe] += delta
            print(groupe, d, p + z + m, p, z, m, p - m, d * (p - m), delta)
        print(f'total {groupe}: delta={soldes[groupe]} delta/V={Fraction(soldes[groupe], volume)}')
    assert (soldes['0'], soldes['1'], soldes['D']) == (1296, 16, 1312)
    assert soldes['D'] == soldes['U'] + soldes['R']
    assert (observes['D', 1, 7, 0], observes['D', 5, 7, 0]) == (-72, 480)
    print('Identité vérifiée pour 4 triples × 8 adresses × 2 origines, par groupe et degré.')
    for nom, ensemble in (('D', sphere), ('U', bloc), ('R', sphere - bloc)):
        verifier_cube(ensemble, degres, nom, volume, soldes[nom])


def chaine(t, ordre, adresse):
    """Les littéraux de passage valent un sur l'adresse ; ET extérieur."""
    litteraux = [t.x[i] if adresse & (1 << i) else t.plein ^ t.x[i] for i in ordre]
    g = litteraux[-1]
    for niveau in reversed(range(len(ordre) - 1)):
        g = g | litteraux[niveau] if niveau % 2 else g & litteraux[niveau]
    return g


def decoder_sections(t, sections):
    """Décodage par les tables seules, P étant connu et numéroté de 0 à p−1."""
    premier = next(s for s in sections if s not in (0, t.plein))
    g = premier if t.controles(premier)[0][2] == 0 else t.plein ^ premier
    assert {verdict for _, _, verdict in t.controles(g)} == {0}
    continuation = g
    libres = set(range(t.n))
    ordre = []
    adresse = 0
    while len(libres) > 1:
        controles = sorted(t.controles(continuation))
        assert len(controles) == (2 if len(libres) == 2 else 1)
        verdict_attendu = len(ordre) % 2
        for i, valeur, verdict in controles:
            assert i in libres and verdict == verdict_attendu
            ordre.append(i)
            # ET : forçage quand z_i=0 ; OU : forçage quand z_i=1.
            if valeur == verdict:
                adresse |= 1 << i
            libres.remove(i)
        if libres:
            continuation = t.fixer(continuation, i, 1 - valeur)
    assert not libres
    m = 1 << adresse
    inverse = {0: 0, t.plein: t.plein, g: m, t.plein ^ g: t.plein ^ m}
    return tuple(inverse[s] for s in sections), tuple(ordre)


def verifier_codage():
    for p in (2, 3, 4):
        t = Tables(p)
        images, sources = {}, set()
        encodages = fanout = 0
        # Les quatre sections correspondent à deux variables extérieures x,y.
        # A=y ou non-y, h=x, non-x ou 1. Toutes les polarités sont parcourues.
        for adresse, inversion, h in product(range(1 << p), range(2), (1, 2, 3)):
            m = 1 << adresse
            sections = [(inversion ^ (pt >> 1), (h >> (pt & 1)) & 1) for pt in range(4)]

            def assembler(candidat):
                return tuple((t.plein if a else 0) ^ (candidat if bit_h else 0)
                             for a, bit_h in sections)

            source = assembler(m)
            sources.add(source)
            for ordre in permutations(range(p)):
                canonique = (*ordre[:-2], *sorted(ordre[-2:]))
                g = chaine(t, ordre, adresse)
                image = assembler(g)
                # DAG : g alimente les deux branches du multiplexeur ; une seule chaîne
                # de p−1 portes est raccordée aux deux consommateurs de l'ancien pivot.
                sorties = tuple(((g if a ^ bit_h else 0) | ((t.plein ^ g) if a else 0))
                                for a, bit_h in sections)
                assert sorties == image
                fanout += 1
                assert decoder_sections(t, image) == (source, canonique)
                assert images.setdefault(image, (source, canonique)) == (source, canonique)
                encodages += 1
        assert len(images) == len(sources) * factorial(p) // 2 == encodages // 2
        print(f'code P connu p={p}: sources={len(sources)} messages_ordonnes={encodages} '
              f'images_distinctes={len(images)} multiplicite_ordre=2 '
              f'collisions_hors_echange_final=0 substitutions_deux_consommateurs={fanout}')


def verifier_greffe():
    t = Tables(7)
    x, y, w, u, v, z0, z1 = t.x
    k = z0 ^ z1
    source = (x & y & k) ^ (u & v)
    assert len(t.essentiels(source)) - 1 == 5
    assert t.poids_signe(source, (0, 1, 2)) == 1
    corrections, dependantes, impaires = set(), 0, 0
    for octet in range(256):
        correction = relever(octet, (0, 1, 2), 7)
        cible = source ^ correction
        corrections.add(cible)
        assert not t.controles(cible)
        assert t.poids_signe(cible, (0, 1, 2)) == signes(octet)
        depend = t.fixer(cible, 2, 0) != cible
        if depend:
            assert len(t.essentiels(cible)) == 7
            dependantes += 1
        if signes(octet) < 0:
            assert depend
            impaires += 1
    assert (len(corrections), dependantes, impaires) == (256, 240, 128)
    for bit in (0, 1):
        masque = relever(1 << (3 + 4 * bit), (0, 1, 2), 7)
        partenaire = (x & y & (k ^ (w if bit else t.plein ^ w))) ^ (u & v)
        assert source ^ masque == partenaire and len(t.essentiels(partenaire)) == 7
    print('Greffe n=7: source de coût 5, zéro contrôle, w=1 ; 256 corrections distinctes '
          'sans contrôle, de signe égal à la parité de leur octet ; '
          '240 dépendent de w et exigent ≥6 portes, dont 128 impaires ; '
          'les deux adresses x=y=1 ont des partenaires de coût exact 6.')


def verifier_reperes():
    with localcontext() as ctx:
        ctx.prec = 48
        for n, d, m_attendu, bits_attendus in ((49, 9, 49, 270), (52, 10, 104, 1001)):
            p = 20
            m = isqrt(isqrt((1 << n) // n**4)) - n - 1
            assert m == m_attendu
            assert ((m + n + 1) * n)**4 <= 1 << n < ((m + n + 2) * n)**4
            h = n - p - d - 2
            t, r = h // 2, m - p - 2
            descriptions, dernier = 2 + 2 * t, 1
            for i in range(r):
                dernier *= 5 * comb(t + i, 2)
                descriptions += 2 * dernier
            assert descriptions.bit_length() == bits_attendus <= 1 << t
            assert r - t + 1 >= 2 and r - (r - t + 1) <= h - t
            triples = comb(p, 2) * d
            incidences = 2 * triples
            k, q = (n - 2) // 2, comb(n, 3)
            assert 36 * k * incidences**2 > q**2
            borne_u = Fraction(2 * comb(n, p), factorial(p))
            borne_k = Fraction(1, factorial(p))
            seuil = 1 / (24 * Decimal(k).sqrt())
            rup = Decimal(borne_u.numerator) / Decimal(borne_u.denominator)
            kp = 1 / Decimal(factorial(p))
            print(f'n={n} M={m} p={p} d={d} h={h} t={t} r_fond={r} '
                  f'bits_descriptions={bits_attendus} limite={1 << t} j_min={r - t + 1} '
                  f'triples={triples} incidences_min={incidences} q={q} k={k} '
                  f'difference_quadratique={36 * k * incidences**2 - q**2}')
            print(f'  borne_U={borne_u} borne_Kp={borne_k} seuil≈{seuil:.24f} '
                  f'seuil/2-borne_U-borne_Kp≈{seuil / 2 - rup - kp:.24f}')
            print(f'  intervalle_suffisant_reste≈[{-seuil + rup:.24f},'
                  f'{seuil - rup - kp:.24f}]')


def main():
    verifier_quatre_entrees()
    verifier_codage()
    verifier_greffe()
    verifier_reperes()


if __name__ == '__main__':
    main()
