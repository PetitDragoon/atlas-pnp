"""CYC-0055. Rejeu depuis la racine : python3 -B laboratoire/07_EXPERIMENTS/desequilibre_cibles.py."""

from collections import Counter, defaultdict
from decimal import ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, sqrt

from annulation_cibles import compter_greffes, volume_dag
from composantes_xor_pivots import arbres_monotones, composantes
from masse_sources_canalisantes import Tables
from rarete_compensation_classes import toutes_les_tables
from solde_complement_degres import population_bloc, relever
from solde_selecteur_biaise import arrondir


QUATRE = Tables(4)
TRIPLES = tuple(combinations(range(4), 3))
MASQUE = QUATRE.plein
DENOM_49 = 8 * comb(49, 3)
U = Fraction(1495800, 1495921)
TAU = Fraction(308041622, 10**11)


def flux(couts, rayon, k, connexes=None):
    """Depuis les sources : classer par différence extérieure et basculer les mintermes."""
    sphere = [f for f, s in enumerate(couts) if s == rayon]
    p = Counter()
    n = Counter()
    fortes = []
    for I in TRIPLES:
        w, = set(range(4)) - set(I)
        bas = MASQUE ^ QUATRE.x[w]
        pas = 1 << w
        mintermes = [relever(1 << a, I, 4) for a in range(8)]
        familles = defaultdict(list)
        for f in sphere:
            diff = (f ^ (f >> pas)) & bas
            if diff.bit_count() % 2 or (connexes is not None and diff in (0, bas)):
                continue
            cibles = [f ^ t for t in mintermes if couts[f ^ t] == rayon + 1]
            familles[diff].append((f, cibles))
        compteur = 0
        for classe in familles.values():
            nombre = len(classe)
            degres = sorted([0] * (256 - nombre) + [len(gs) for _, gs in classe])
            capacite = sum(degres[128:]) - sum(degres[:128])
            if 36 * k * capacite**2 <= nombre**2:
                continue
            compteur += 1
            for f, cibles in classe:
                positif = (f & bas).bit_count() % 2 == 0
                for g in cibles:
                    if connexes is None or g in connexes:
                        assert (g & bas).bit_count() % 2 == positif
                        (p if positif else n)[g] += 1
        fortes.append(compteur)
    print(f'r={rayon} k={k} classes fortes par triple={fortes}')
    return {g: (p[g], n[g]) for g in p.keys() | n.keys()}


def controle(couts):
    sources = {g for g, s in enumerate(couts) if s == 4}
    directs = {g for g in sources if len({i for i, _, _ in QUATRE.controles(g)}) >= 2}
    masques = population_bloc(sources - directs, QUATRE)
    assert not directs and not masques
    a = 32 * sum(s <= 4 for s in couts)
    print(f'Contrôle intégral n=M=4 p=2 : |R|={len(sources)} A={a}')
    mesures = flux(couts, 4, 1)
    groupes = defaultdict(Counter)
    signes = defaultdict(Counter)
    for g, (p, n) in mesures.items():
        categorie = 'mixte' if p and n else ('pure +' if p else 'pure −')
        d, r = p + n, p - n
        groupes[categorie].update(nombre=1, p=p, n=n, d=d, r=r, j=Fraction(r*r, d),
                                  r_plus=max(0, r), r_moins=max(0, -r))
        # Calcul indépendant avec dérivées successives sur la table cible.
        q = [-QUATRE.poids_signe(g, I) for I in TRIPLES]
        assert set(q) <= {-1, 1}
        signes[categorie, q.count(1)].update(nombre=1, d=d)
    total = Counter()
    for nom in ('pure +', 'pure −', 'mixte'):
        total.update(groupes[nom])
        print(nom, dict(groupes[nom]))
    for (nom, plus), ligne in sorted(signes.items()):
        print(f'{nom}, signes possibles positifs={plus}/4 : {dict(ligne)}')
    print('total', dict(total))
    v, x, j = (Fraction(total[cle], a) for cle in ('d', 'r', 'j'))
    print(f'v={v} X={x} J={j} √(vJ)≈{sqrt(v*j):.12g} |X|≈{float(abs(x)):.12g}')
    print(f'Gain entre cibles : 2 min(R+,R−)/A={2*min(total["r_plus"],total["r_moins"])}/{a}')
    print(f'u+={Fraction(groupes["pure +"]["d"], a)} ; u−={Fraction(groupes["pure −"]["d"], a)} ; '
          f'J_mix={groupes["mixte"]["j"]/a} ; X_mix={Fraction(groupes["mixte"]["r"], a)}')
    print(f'Proportion de cibles atteintes pures={Fraction(5296, len(mesures))} ; '
          f'proportion de la masse pure dans les arrivées={Fraction(35072, total["d"])}')
    assert sum(groupes[c]['nombre'] for c in ('pure +', 'pure −')) == 5296
    assert sum(groupes[c]['d'] for c in ('pure +', 'pure −')) == 35072
    assert j == Fraction(5357, 51090) and x == Fraction(164, 1703)
    return mesures


def transformations(f, permutations_entrees, dimension):
    """Images sous les permutations indiquées et toutes les polarités d'entrée/sortie."""
    taille = 1 << dimension
    plein = (1 << taille) - 1
    for ordre in permutations_entrees:
        permutee = relever(f, ordre, dimension)
        for flip in range(taille):
            image = sum(((permutee >> (v ^ flip)) & 1) << v for v in range(taille))
            yield image
            yield image ^ plein


def section(f, I, valeur):
    w, = set(range(4)) - set(I)
    points = [(valeur << w) | sum(((a >> j) & 1) << i for j, i in enumerate(I))
              for a in range(8)]
    return sum(((f >> point) & 1) << a for a, point in enumerate(points))


def fibre(couts):
    I = (0, 1, 3)
    w = QUATRE.x[2]
    d = 0x11
    tables = [relever(b, I, 4) ^ (w & relever(d, I, 4)) for b in range(256)]
    etoiles = set(transformations(0x89, permutations(range(3)), 3))
    sources = {f for f in tables if couts[f] == 3 and len(QUATRE.essentiels(f)) == 4}
    cibles = {g for g in tables if couts[g] == 4 and len(QUATRE.essentiels(g)) == 4
              and any(section(g, K, v) in etoiles for K in TRIPLES for v in (0, 1))}
    atteintes = Counter()
    degres = Counter()
    for f in sources:
        for a in range(8):
            g = f ^ relever(1 << a, I, 4)
            if g in cibles:
                assert QUATRE.poids_signe(f, I) == -QUATRE.poids_signe(g, I) != 0
                atteintes[g] += 1
                degres[f] += 1
    pures = {g for g in atteintes if section(g, I, 0).bit_count() % 2 == 0}
    assert all(QUATRE.poids_signe(g, I) == 1 for g in pures)
    assert (0x0198 in pures and 0x0110 in sources and 0x0198 ^ 0x0110 == relever(1 << 3, I, 4))
    permutations_pivots = [(a, b, 2, c) for a, b, c in permutations(I)]
    orbite = {h for g in pures for h in transformations(g, permutations_pivots, 4)}
    print(f'Fibre d=0x11 : b★ {len(etoiles)} ; sources reconnues={len(sources)} '
          f'avec degré positif={len(degres)} ; cibles reconnues={len(cibles)} '
          f'atteintes={len(atteintes)} ; arêtes={sum(atteintes.values())}')
    print(f'Cibles b de poids pair portant des arêtes : {len(pures)} ; '
          f'degrés entrants={sorted(Counter(atteintes[g] for g in pures).items())} ; '
          f'tables distinctes après permutations des pivots et polarités={len(orbite)}')
    assert (len(degres), len(cibles), sum(atteintes.values()), len(pures), len(orbite)) == (40, 72, 88, 24, 288)
    assert len(atteintes) == 48 and set(atteintes[g] for g in pures) == {1}
    six = Tables(6)
    y = six.x[2] & six.x[4] & six.x[5]
    erreur = y & relever(d, I, 6)
    for b, f in enumerate(tables):
        noyau = relever(b, I, 6) ^ erreur
        assert len(six.essentiels(noyau)) >= 2
        if f in pures:
            assert len(six.essentiels(noyau)) == 6 and erreur.bit_count() == 2
            assert all(six.poids_signe(noyau, J) > 0 for J in combinations(range(6), 3))
    e = Fraction(erreur.bit_count(), 64)
    # H et l'erreur du noyau dépendent de coordonnées disjointes.
    distance_max = e + (1 - 2*e) * Fraction(1, 32)
    print(f'Noyaux pairs : six essentielles ; distance au centre b avant H={e}, '
          f'après XOR H ≤ {distance_max}, q de toute cible ≥ {1-16*distance_max}.')
    return len(pures), len(orbite)


def partitions_ponderees(n, poids):
    """Partitions en au moins deux blocs : conditionner sur le bloc de l'étiquette 1."""
    comptes = [1]
    for j in range(1, n + 1):
        comptes.append(sum(comb(j - 1, i - 1) * poids[i] * comptes[j - i]
                           for i in range(1, min(j, n - 1) + 1)))
    return comptes[n]


def dictionnaire(couts):
    xor, produit = [0, 0], [0, 0]
    for n in range(2, 13):
        poids_xor = [0, 1, *produit[2:]]
        poids_produit = [0, 2] + [2 * xor[j] + produit[j] for j in range(2, n)]
        xor.append(partitions_ponderees(n, poids_xor))
        produit.append(partitions_ponderees(n, poids_produit))
        if n <= 4:
            t = Tables(n)
            # Une classe à complément près est représentée par f(0)=0.
            compte = Counter()
            for f in range(0, 1 << (1 << n), 2):
                if len(t.essentiels(f)) != n:
                    continue
                if couts[relever(f, tuple(range(n)), 4)] == n - 1:
                    compte[len(composantes(t, f)) == 1] += 1
            assert (xor[n], produit[n]) == (compte[False], compte[True])
        print(f's={n} X_s={xor[n]} B_s={produit[n]}')
    assert produit[12] == 31184364992787612
    return produit[12]


def bornes(couts, mesures, nb_pures, orbite, b12):
    connexes = {f for f in range(MASQUE + 1) if composantes(QUATRE, f) == (15,)}
    numerateur = Fraction()
    for r in (4, 5, 6):
        locale = flux(couts, r, 23, connexes)
        if r == 4:
            assert locale == mesures
        h = sum(Fraction(p*n, p + n) for p, n in locale.values())
        brut = 4 * h
        print(f'r={r} Σpn/(p+n)={h} ; Σ4pn/(p+n)={brut}')
        numerateur += compter_greffes(r) * brut
    numerateur /= DENOM_49
    v_dfs = volume_dag(49, 49)
    v_bas = (1 << 50) * arbres_monotones(49)
    delta_bas, delta_haut = numerateur / v_dfs, numerateur / v_bas
    print(f'Déficit harmonique certifié δ = ({numerateur})/V ; '
          f'{arrondir(delta_bas, ROUND_FLOOR)} ≤ δ ≤ {arrondir(delta_haut, ROUND_CEILING)}')
    print(f'J ≤ v−δ ≤ U−δ ; U={U}, A/V={DENOM_49}, V_DFS={v_dfs}')
    e = arbres_monotones(33)
    s_min = comb(37, 4) * 2**33 * e
    pur_min = Fraction(nb_pures * comb(49, 6) * s_min, DENOM_49) / v_dfs
    print(f'e33={e} ; S≥{s_min} ; masse pure négative et J≥{arrondir(pur_min, ROUND_FLOOR)}')
    canonique = Fraction(nb_pures * comb(49, 6) * (49 // 12), comb(49, 12) * b12)
    elargie = Fraction((49 // 12) * comb(12, 6) * comb(6, 3) * 2**3 * orbite * 6 * 2**6, b12)
    seuil = TAU**2 / U
    print(f'Population canonique : contribution ≤ {canonique} ≤ {arrondir(canonique, ROUND_CEILING)}')
    print(f'Population élargie : contribution ≤ {elargie} ≤ {arrondir(elargie, ROUND_CEILING)}')
    print(f'Seuil uniforme τ²/U={seuil} ≈ {float(seuil):.13g} ; '
          f'plafond élargi / seuil ≈ {float(elargie / seuil):.9f}')
    assert 0 < pur_min <= canonique <= elargie < seuil < U - delta_haut


def segment_admis(segment):
    """Parcours vers la racine ; chaque lettre porte la taille de son côté privé."""
    portes = ''.join(porte for porte, _ in segment)
    if 'XX' in portes or portes[1:].count('N') >= 2:
        return False
    return all(taille == 1 or 'N' not in portes[i + 1:]
               for i, (_, taille) in enumerate(segment))


def ossature():
    alphabet = tuple(product('XN', (1, 2)))
    precedents = {()}
    par_longueur = []
    for longueur in range(7):
        admis = {mot for mot in product(alphabet, repeat=longueur) if segment_admis(mot)}
        if longueur:
            assert admis == {mot + (lettre,) for mot in precedents for lettre in alphabet
                             if segment_admis(mot + (lettre,))}
        maximum = max((sum(taille for _, taille in mot) for mot in admis), default=0)
        par_longueur.append((len(admis), maximum))
        precedents = admis
    assert par_longueur == [(1, 0), (4, 2), (8, 4), (10, 5), (4, 6), (0, 0), (0, 0)]
    print('Segments, couples (admis, maximum de feuilles ; 0 si vide) '
          f'pour les longueurs 0 à 6 : {par_longueur}')
    e = 2
    maximum = max(6 * (2*t - 1 + q) + 2*q + 2*t
                  for t in range(1, 2*e + 1) for q in range(2*e - t + 1))
    feuilles = 49 + e
    assert (maximum, feuilles) == (50, 51)
    print(f'Ossature e={e} : maximum={maximum} sur t≥1, q≥0, t+q≤{2*e} ; '
          f'le DAG à 49 essentielles et 50 portes demande {feuilles} feuilles.')


def modules_prives(couts):
    """Vérifier directement les deux alternatives sur les petites tables d'arbres."""
    for n in (3, 4):
        t = Tables(n)
        compte = Counter()
        for f in range(0, t.plein + 1, 2):
            if len(t.essentiels(f)) != n or couts[relever(f, tuple(range(n)), 4)] != n - 1:
                continue
            differences = [t.fixer(f, i, 0) ^ t.fixer(f, i, 1) for i in range(n)]
            separee = any(t.fixer(differences[i], j, 0) == t.fixer(differences[i], j, 1)
                          for i, j in combinations(range(n), 2))
            influence_faible = any(8 * di.bit_count() <= 3 * t.taille for di in differences)
            compte[separee, influence_faible] += 1
        assert not compte[False, False] and sum(compte.values()) == {3: 57, 4: 1077}[n]
        print(f'Modules privés à {n} feuilles, classes normalisées '
              f'(∃Dij=0, ∃influence≤3/8) : {sorted(compte.items())}')


def main():
    couts = toutes_les_tables()
    mesures = controle(couts)
    nb_pures, orbite = fibre(couts)
    b12 = dictionnaire(couts)
    bornes(couts, mesures, nb_pures, orbite, b12)
    ossature()
    modules_prives(couts)


if __name__ == '__main__':
    main()
