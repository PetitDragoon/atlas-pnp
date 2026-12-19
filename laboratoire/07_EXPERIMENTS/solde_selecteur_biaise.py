"""CYC-0043. Rejeu depuis la racine avec python3 -B et le chemin du fichier."""

from collections import Counter, defaultdict
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, isqrt

from composantes_xor_pivots import arbres_monotones, tables_arbres
from masse_sources_canalisantes import Tables
from rarete_compensation_classes import classes, descriptions, toutes_les_tables
from solde_complement_degres import relever, signes


def noyau(b, h):
    return b | ((b ^ h) << 8)


def verifier_panel(couts):
    sphere = {f for f, cout in enumerate(couts) if cout == 5}
    categories = defaultdict(Counter)
    faibles = []
    for ligne in classes(couts, 5, sphere, range(1, 255)):
        h = ligne.r
        tailles = [couts[noyau(b, h)] for b in range(256)]
        degres = [
            sum(tailles[b ^ (1 << i)] == 6 for i in range(8)) if taille == 5 else 0
            for b, taille in enumerate(tailles)
        ]
        for b in range(256):
            assert tailles[b] == tailles[b ^ h] and degres[b] == degres[b ^ h]
        c = sum(signes(b) * j for b, j in enumerate(degres))
        assert c == ligne.pairs - ligne.impairs
        assert ligne.n == tailles.count(5)
        hauteurs = [sum(j >= d for j in degres) for d in range(1, 9)]
        assert ligne.capacite == sum(min(hauteur, 256 - hauteur) for hauteur in hauteurs)
        # Quatre choix du coin de q, dont le coin 0 décale l'octet canonique de h.
        rho = Fraction(3 + signes(h), 4)
        a, y = rho * ligne.capacite / 8, rho * c / 8
        for coin in range(4):
            decalage = h if coin == 0 else 0
            faces = [decalage ^ (h if adresse == coin else 0) for adresse in range(4)]
            rho_canonique = Fraction(sum(map(signes, faces)), 4)
            assert abs(rho_canonique) == rho
            assert rho_canonique * signes(decalage) * c / 8 == y
        if signes(h) < 0:
            assert c == 0
        if 48**2 * 23 * a**2 > ligne.n**2:
            groupe = 'forte'
        elif a:
            groupe = 'faible positive'
            faibles.append(h)
        else:
            groupe = 'nulle'
        signe = (y > 0) - (y < 0)
        categories[groupe, signe].update({
            'types': 1, 'N': ligne.n, '+': rho * ligne.pairs / 8,
            '−': rho * ligne.impairs / 8, 'a': a, 'y': y,
        })
        if h == 1:
            non_nuls = [(b, j) for b, j in enumerate(degres) if j]
            assert non_nuls == [(104, 1), (105, 1), (150, 1), (151, 1)]
            assert all(tailles[b ^ 128] == 6 for b, _ in non_nuls)
            assert (ligne.n, ligne.capacite, c, a, y) == (80, 4, 0, Fraction(1, 4), 0)
            print(f'h=1 : N={ligne.n}, K={ligne.capacite}, C={c}, |ρ|={rho}, a={a}. '
                  f'(b,j) non nuls={non_nuls}, tous vers adresse 7.')
    assert faibles == [1 << i for i in range(8)]
    print('5→6, 254 types, 65 024 positions, quatre polarités. '
          'Mesures par copie, avec le signe − affiché en valeur absolue.')
    print('catégorie | signe de y | types | N | poids + | poids − | somme a | somme y')
    champs = ('types', 'N', '+', '−', 'a', 'y')
    attendus = {
        ('forte', 1): (108, 9648, 3176, 1060, 4236, 2116),
        ('forte', 0): (120, 12576, 1221, 1221, 2442, 0),
        ('forte', -1): (0,) * 6,
        ('faible positive', 0): (8, 640, 1, 1, 2, 0),
        ('nulle', 0): (18, 1296, 0, 0, 0, 0),
    }
    for cle, attendu in attendus.items():
        mesures = tuple(categories[cle][champ] for champ in champs)
        assert mesures == attendu
        print(' | '.join(map(str, (*cle, *mesures))))
    assert categories.keys() == attendus.keys()
    print('228 fortes, N=22 224, somme a=6678, somme y=2116. '
          'Toutes catégories : N=24 160, somme a=6680. '
          f'Les huit faibles à rayon positif ont h={faibles}.')


def verifier_mintermes(couts):
    sphere = {f for f, cout in enumerate(couts) if cout == 4}
    for ligne in classes(couts, 4, sphere, [1 << i for i in range(8)]):
        assert (ligne.n, ligne.capacite, ligne.pairs, ligne.impairs) == (120, 336, 168, 168)
        hist = Counter()
        for b in range(256):
            if noyau(b, ligne.r) in sphere:
                j = sum(couts[noyau(b ^ (1 << i), ligne.r)] == 5 for i in range(8))
                hist[signes(b), j] += 1
        par_signe = {1: 6, 2: 12, 3: 30, 4: 12}
        assert hist == {(s, j): n for s in (1, -1) for j, n in par_signe.items()}
    print('4→5, huit mintermes : N=120, K=336, C=0, 168 incidences par parité. '
          'Nombres de sources de degré 1,2,3,4 par parité : 6,12,30,12. '
          'Pour |ρ|=1/128, a=21/64.')


def verifier_decodage():
    """Décoder des orbites à cinq coordonnées extérieures par leurs seules faces."""
    dehors = set(range(5))
    vus = set()
    for paire in combinations(sorted(dehors), 2):
        i, j = paire
        for fictive in dehors.difference(paire):
            u, v = sorted(dehors.difference(paire, [fictive]))
            for h, coin, coin_fond in product((1, 3, 15, 85, 128, 254), range(4), range(4)):
                faces = []
                for adresse in range(32):
                    selecteur = ((adresse >> i) & 1) + 2 * ((adresse >> j) & 1) == coin
                    fond = ((adresse >> u) & 1) + 2 * ((adresse >> v) & 1) == coin_fond
                    faces.append((h if selecteur else 0) ^ (255 if fond else 0))
                faces = tuple(x ^ faces[0] for x in faces)
                assert faces not in vus
                vus.add(faces)
                derivees = [{faces[a] ^ faces[a ^ (1 << k)] for a in range(32)} for k in range(5)]
                mixtes = tuple(k for k, d in enumerate(derivees) if d - {0, 255})
                assert mixtes == paire and derivees[i] == derivees[j] == {0, h}
                assert [k for k, d in enumerate(derivees) if d == {0}] == [fictive]
                bit_i = int(faces[1 << i] ^ faces[(1 << i) | (1 << j)] == h)
                bit_j = int(faces[1 << j] ^ faces[(1 << i) | (1 << j)] == h)
                assert bit_i + 2 * bit_j == coin
                # À y_i=y_j=0, la normalisation retire exactement la face d'origine.
                section = [faces[((a & 1) << u) | ((a >> 1) << v)] for a in range(4)]
                assert all(x == 255 * ((a == coin_fond) ^ (coin_fond == 0))
                           for a, x in enumerate(section))
    print(f'Décodage miniature : {len(vus)} orbites distinctes, six h (pairs et impairs), '
          'dix paires, trois choix de fictive, quatre polarités de q et quatre du fond. '
          'Les dérivées retrouvent la paire, h et le coin ; la section retrouve le fond.')


def verifier_grand_bloc(couts, s):
    t = Tables(4)
    x, y, z, w = t.x
    source = (t.plein ^ y) & (t.plein ^ z) & (x | w)
    cible = (t.plein ^ (y ^ z)) & (x | (w & (t.plein ^ y)))
    assert source == noyau(2, 1) and cible == noyau(2 ^ 128, 1)
    sources, cibles = set(), set()
    etoiles = set()
    for ordre in permutations(range(3)):
        etoile = relever(0x89, ordre, 3)
        for masque in range(8):
            image = sum(((etoile >> (b ^ masque)) & 1) << b for b in range(8))
            etoiles.update((image, image ^ 255))
    for adresse, inversion, complement in product((1, 2, 4), (0, 1), (0, 255)):
        b = (1 << adresse) ^ inversion ^ complement
        partenaire = b ^ 128
        sources.add(b)
        cibles.add(partenaire)
        assert (couts[noyau(b, 1)], couts[noyau(partenaire, 1)]) == (3, 4)
        assert partenaire ^ (1 - inversion) in etoiles
    assert len(sources) == len(cibles) == 12 and sources.isdisjoint(cibles)
    print(f'Grand bloc : douze sources={sorted(sources)}, '
          f'douze cibles={sorted(cibles)} ; coût local 3→4, adresse 7, '
          'section du partenaire dans les 48 orientations de b★.')
    assert len(etoiles) == 48
    taille = 1 << s
    q_plus = [(v & 7) == 7 and (v >> 3) != 0 for v in range(taille)]
    q_moins = [bool(v & 1) or (v >> 1) == (taille // 2 - 1) for v in range(taille)]
    for selecteur, controles in [(q_plus, {(0, 0), (1, 0), (2, 0)}), (q_moins, {(0, 1)})]:
        observes = {(i, bit) for i, bit in product(range(s), (0, 1))
                    if len({selecteur[v] for v in range(taille) if ((v >> i) & 1) == bit}) == 1}
        assert observes == controles
    plus, moins = sum(q_plus), sum(q_moins)
    rho_plus, rho_moins = (1 - Fraction(2 * poids, taille) for poids in (plus, moins))
    assert rho_plus == Fraction(3, 4) + Fraction(2, taille)
    assert rho_moins == -Fraction(2, taille)
    assert (s + 3)**3 > 49**2 and 48**2 * 23 * (rho_plus * 12 / (8 * 256))**2 > 1
    assert 48**2 * 23 * rho_moins**2 < 1
    print(f's={s}, sur {taille} adresses, poids q+={plus} et q−={moins}, '
          'respectivement 3 et 1 coordonnées canalisantes. '
          f'ρ+={rho_plus}, ρ−={rho_moins} ; bloc de {s + 3} coordonnées. '
          'Le témoin établit K≥12 et 12≤N≤244 (douze cibles hors couche).')
    return rho_plus, abs(rho_moins)


def tetes_admises(n, seuil):
    """Soustraire les singletons de niveau racine par inclusion-exclusion."""
    forets = [1, 1] + [2 * arbres_monotones(i) for i in range(2, n + 1)]
    sans = [
        sum((-1)**i * comb(j, i) * forets[j - i] for i in range(j + 1))
        for j in range(n + 1)
    ]
    # Autre décomposition : choisir l'enfant de la première étiquette dans
    # une forêt sans singleton. Un enfant non singleton a une racine OU.
    for j in range(1, n + 1):
        assert sans[j] == sum(comb(j - 1, i - 1) * arbres_monotones(i) * sans[j - i]
                              for i in range(2, j + 1))
    return arbres_monotones(n) - sum(comb(n, i) * sans[n - i] for i in range(seuil, n + 1))


def arrondir(q, mode):
    with localcontext() as contexte:
        contexte.prec = 6
        contexte.rounding = mode
        valeur = Decimal(q.numerator) / Decimal(q.denominator)
    assert Fraction(valeur) <= q if mode == ROUND_FLOOR else q <= Fraction(valeur)
    return f'{valeur:E}'


def verifier_multiplicites(rho_plus, abs_rho_moins):
    # Les arbres monotones à racine ET et à ≥2 contrôles ont tous verdict 0.
    for n in (2, 3, 4):
        t = Tables(n)
        arbres = tables_arbres(t, monotones=True)
        for seuil in range(2, n + 1):
            exclus = sum(sum(verdict == 0 for _, _, verdict in t.controles(f)) >= seuil
                         for f in arbres)
            assert tetes_admises(n, seuil) == arbres_monotones(n) - exclus
    e = tetes_admises(43, 20)
    l_panel = 4 * comb(46, 2) * 44 * 2**43 * e
    l_bloc = comb(46, 15) * 2**26 * arbres_monotones(26)
    v_min, v_max = 2**50 * arbres_monotones(49), descriptions(49, 49)
    assert 0 < e < arbres_monotones(43) and v_min < v_max < l_panel * 2**576
    print(f'e43={arbres_monotones(43)} ; e43 admis (moins de 20 feuilles à la racine)={e}.')
    print(f'L={l_panel} ; e26={arbres_monotones(26)} ; Λ={l_bloc}.')
    print(f'2^50 e49={v_min} ≤ V ≤ B(49,49)={v_max}.')
    delta_plus = Fraction(3, 2) * rho_plus * l_bloc
    delta_moins = Fraction(3, 2) * abs_rho_moins * l_bloc
    print('Tous les montants suivants sont divisés par V. Encadrement par arrondis dirigés '
          'à six chiffres significatifs. δ± sont les gains garantis par K≥12.')
    quantites = [
        ('L', l_panel), ('24160 L (sources)', 24160 * l_panel),
        ('2116 L (centre fort)', 2116 * l_panel), ('6678 L (rayon fort)', 6678 * l_panel),
        ('8794 L (borne basse, fortes)', 8794 * l_panel),
        ('4562 L (borne haute, fortes)', 4562 * l_panel),
        ('2 L (faibles positives, chaque borne)', 2 * l_panel),
        ('Λ', l_bloc), ('δ+ V', delta_plus), ('δ− V', delta_moins),
        ('8794 L + δ+ V (basse Z)', 8794 * l_panel + delta_plus),
        ('4562 L + δ+ V (haute Z)', 4562 * l_panel + delta_plus),
        ('8796 L + (δ+ + δ−) V (basse entière)', 8796 * l_panel + delta_plus + delta_moins),
        ('4564 L + (δ+ + δ−) V (haute entière)', 4564 * l_panel + delta_plus + delta_moins),
    ]
    for nom, quantite in quantites:
        bas = arrondir(Fraction(quantite, v_max), ROUND_FLOOR)
        haut = arrondir(Fraction(quantite, v_min), ROUND_CEILING)
        print(f'  ({nom})/V ∈ [{bas}, {haut}]')
    # Encadrement rationnel de η par racine entière, avant la différence et la division.
    unite = 10**30
    racine = isqrt(23 * unite**2)
    eta_bas, eta_haut = (Fraction(unite, 48 * k) for k in (racine + 1, racine))
    assert 0 < 640 * eta_bas - 2
    for economie in (0, 2):
        bas = (640 * eta_bas - economie) * l_panel / v_max
        haut = (640 * eta_haut - economie) * l_panel / v_min
        print(f'  (640η − {economie}) L/V ∈ '
              f'[{arrondir(bas, ROUND_FLOOR)}, {arrondir(haut, ROUND_CEILING)}]')
    print('Faibles positives : déplacer la capacité 2L/V ne change aucune borne entière. '
          'Depuis un budget individualisé 640η L/V, la capacité exacte économise '
          '(640η−2)L/V ; le calcul signé économise ensuite 2L/V par borne.')


if __name__ == '__main__':
    couts = toutes_les_tables()
    verifier_panel(couts)
    verifier_mintermes(couts)
    verifier_decodage()
    verifier_multiplicites(*verifier_grand_bloc(couts, 15))
