"""CYC-0039. Rejeu depuis la racine : python3 -B laboratoire/07_EXPERIMENTS/rarete_compensation_classes.py."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import comb, factorial, isqrt
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from masse_sources_canalisantes import Tables
from solde_complement_degres import population_bloc

PLEIN = 65535
INCONNU = 255


def generateurs():
    """Permutations adjacentes et inversions des quatre entrées, par octets de table."""
    translations = [[v ^ (1 << i) for v in range(16)] for i in range(4)]
    for i in range(3):
        translations.append([
            v ^ (3 << i) if ((v >> i) ^ (v >> (i + 1))) & 1 else v
            for v in range(16)
        ])
    for permutation in translations:
        yield tuple(
            [sum(((b >> j) & 1) << permutation[offset + j] for j in range(8))
             for b in range(256)] for offset in (0, 8)
        )


def lever_symetries(bruts):
    """Transporter les minima par permutation et polarisation des entrées et de la sortie."""
    assert len(bruts) == 65536 and set(bruts) <= {*range(7), INCONNU}
    mouvements = list(generateurs())
    couts = bytearray([INCONNU]) * 65536
    vus = set()
    for f in range(65536):
        if f in vus:
            continue
        orbite = [f]
        vus.add(f)
        for g in orbite:
            voisins = [g ^ PLEIN, *(bas[g & 255] | haut[g >> 8] for bas, haut in mouvements)]
            for h in voisins:
                if h not in vus:
                    vus.add(h)
                    orbite.append(h)
        cout = min(bruts[g] for g in orbite)
        for g in orbite:
            couts[g] = cout

    # L'invariance de coût est exacte pour les fonctions multivariées. Une
    # sortie sur un fil primaire est gratuite, son complément demande une porte.
    for x in Tables(4).x:
        couts[x], couts[x ^ PLEIN] = 0, 1
    assert len(vus) == 65536 and couts[0] == couts[PLEIN] == 0
    return couts


def certifier_sept(couts):
    """Prouver une borne supérieure sur chaque table encore inconnue, avec deux sous-DAG et une porte."""
    manquantes = {f for f, cout in enumerate(couts) if cout == INCONNU}
    candidats = [[f for f in range(0, 65536, 2) if couts[f] == cout] for cout in range(7)]
    temoins = set()
    for a in range(4):
        for x in candidats[a]:
            for y in candidats[6 - a]:
                for f in (x & y, x & ~y, ~x & y, x | y, x ^ y):
                    if f in manquantes:
                        temoins.update((f, f ^ PLEIN))
    assert temoins == manquantes and len(temoins) == 2720
    for f in temoins:
        couts[f] = 7
    assert INCONNU not in couts
    return len(temoins)


def toutes_les_tables():
    source = Path(__file__).with_name('couts_quatre_variables.cpp')
    with TemporaryDirectory() as dossier:
        programme = Path(dossier) / 'couts'
        subprocess.run([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                        str(source), '-o', str(programme)], check=True)
        bruts = subprocess.check_output([str(programme)])
    couts = lever_symetries(bruts)
    certifiees = certifier_sept(couts)
    profil = sorted(Counter(couts).items())
    assert [n for _, n in profil] == [6, 64, 456, 2474, 10624, 24184, 25008, 2720]
    print('Tailles exactes sur quatre entrées (coût,effectif) :', profil)
    print(f'Inconnues après le coût 6 : {certifiees}. Constructions à 7 : {certifiees}. '
          f'Comptabilité : {len(couts)} tables distinctes ; coût maximal {max(couts)}.')
    return couts


@dataclass(frozen=True)
class Classe:
    r: int
    n: int
    rho: int
    pairs: int
    impairs: int
    capacite: int

    @property
    def score(self):
        return self.rho * (self.pairs - self.impairs)

    def forte(self, k):
        return 36 * k * (self.rho * self.capacite)**2 > self.n**2


def classes(couts, rayon, sources, differences):
    for r in differences:
        valeurs = [0] * 256
        effectif = 0
        for b in range(256):
            f = b | ((b ^ r) << 8)
            if f in sources:
                effectif += 1
                valeurs[b] = sum(couts[f ^ (257 << adresse)] == rayon + 1 for adresse in range(8))
        rho = int(r.bit_count() % 2 == 0)
        pairs = sum(v for b, v in enumerate(valeurs) if b.bit_count() % 2 == 0)
        impairs = sum(valeurs) - pairs
        tri = sorted(valeurs)
        capacite = sum(tri[128:]) - sum(tri[:128])
        assert abs(pairs - impairs) <= capacite <= 8 * effectif
        yield Classe(r, effectif, rho, pairs, impairs, capacite)


def bilan(lignes, k, volume=None):
    groupes = defaultdict(list)
    for ligne in lignes:
        if not ligne.forte(k):
            categorie = 'faibles'
        elif ligne.score > 0:
            categorie = 'fortes +'
        elif ligne.score < 0:
            categorie = 'fortes −'
        else:
            categorie = 'fortes 0'
        groupes[categorie].append(ligne)
    fortes = [ligne for ligne in lignes if ligne.forte(k)]
    print('groupe | classes | N | Σρ·pairs | Σρ·impairs | ΣρC | Σ|ρ|K | masse sur V')
    for nom, groupe in [(nom, groupes[nom]) for nom in ('fortes +', 'fortes 0', 'fortes −', 'faibles')] + [('toutes fortes', fortes)]:
        n = sum(h.n for h in groupe)
        plus = sum(h.rho * h.pairs for h in groupe)
        moins = sum(h.rho * h.impairs for h in groupe)
        capacite = sum(abs(h.rho) * h.capacite for h in groupe)
        masse = Fraction(n, volume) if volume else f'{n}·m/V49'
        print(f'{nom} | {len(groupe)} | {n} | {plus} | {moins} | {plus-moins} | {capacite} | {masse}')
    variation = sum(abs(h.score) for h in fortes)
    interne = sum(h.rho * (h.pairs + h.impairs) - abs(h.score) for h in fortes)
    solde = sum(h.score for h in fortes)
    entre = variation - abs(solde)
    capacite = sum(h.rho * h.capacite for h in fortes)
    print(f'Incidences pondérées avant signes={variation+interne}, perte interne={interne}, '
          f'variation entre classes={variation}, perte interclasses={entre}, solde={solde}.')
    if volume:
        def normaliser(x):
            return str(Fraction(x, 8 * volume))
    else:
        def normaliser(x):
            return f'({Fraction(x, 8)})·m/V49'
    print(f'Sur 8V : capacité={normaliser(capacite)}, perte interne={normaliser(interne)}, '
          f'variation={normaliser(variation)}, perte interclasses={normaliser(entre)}, '
          f'Z_panel={normaliser(solde)}, gain de largeur={normaliser(2 * capacite)}.')
    return fortes


def petit_controle(couts):
    t = Tables(4)
    volume = sum(c <= 4 for c in couts)
    sphere = {f for f, c in enumerate(couts) if c == 4}
    directs = {f for f in sphere if len({i for i, _, _ in t.controles(f)}) >= 2}
    bloc = population_bloc(sphere - directs, t)
    sources = sphere - directs - bloc
    print(f'\nn=M=4 p=2 k=1 V={volume} 8V={8*volume} |S|={len(sphere)} '
          f'contrôles={len(directs)} blocs soustraits={len(bloc)} |R|={len(sources)}.')
    fortes = bilan(list(classes(couts, 4, sources, range(256))), 1, volume)
    assert (len(fortes), sum(h.n for h in fortes), sum(h.score for h in fortes)) == (114, 5896, 10496)
    print('Reste fort hors énumération : 0. La somme est exacte.')


def partitions_en_couches(n):
    """Partitions ordonnées, dernière couche de taille au moins deux."""
    comptes = [0] * (n + 1)
    for taille in range(2, n + 1):
        comptes[taille] = 1 + sum(
            comb(taille, s) * comptes[taille - s] for s in range(1, taille - 1)
        )
    return comptes


def verifier_petites_couches(comptes):
    """Reconnaître directement les tables entièrement canalisantes sur 2 à 4 variables."""
    for n in (2, 3, 4):
        t = Tables(n)
        reconnus = Counter()
        for f in range(t.plein + 1):
            if len(t.essentiels(f)) != n:
                continue
            g = f
            restantes = n
            premiere = None
            while restantes >= 2:
                tetes = t.controles(g)
                if not tetes:
                    break
                if premiere is None:
                    premiere = len(tetes)
                for i, bit, _ in tetes:
                    g = t.fixer(g, i, 1 - bit)
                restantes -= len(tetes)
            if restantes == 0:
                reconnus[premiere] += 1
        attendus = {n: 2**(n + 1)}
        for s in range(1, n - 1):
            attendus[s] = 2**(n + 1) * comb(n, s) * comptes[n - s]
        assert reconnus == attendus
        print(f'  test exhaustif à {n} entrées, (taille première couche, tables) : '
              f'{sorted(reconnus.items())}')


def greffe_49(couts):
    n, t, k = 49, 43, 23
    sphere = {f for f, c in enumerate(couts) if c == 6}
    panel = list(classes(couts, 6, sphere, range(1, 255)))
    print('\nn=M=49 p=20 k=23 ; noyau q=6, r non constant (r=1,…,254).')
    print('Les colonnes brutes se multiplient par m, puis se divisent par V49 (sources) ou 8V49 (scores).')
    fortes = bilan(panel, k)
    faibles = [h for h in panel if not h.forte(k)]
    assert sum(h.n for h in faibles) == 14816 and sum(h.n for h in panel) == 25008
    assert all(h.rho * h.capacite == 0 for h in faibles)
    profils = Counter((h.score, h.n, h.capacite) for h in fortes)
    print('Profils forts (ρC,N,K) : multiplicité, r décimaux')
    for profil, nombre in sorted(profils.items()):
        rs = [h.r for h in fortes if (h.score, h.n, h.capacite) == profil]
        print(f'  {profil} : {nombre} ; {rs}')
    assert {(s, n): v for (s, n, _), v in profils.items()} == {
        (16, 148): 24, (40, 128): 24, (-8, 124): 12, (208, 188): 8, (120, 144): 4
    }
    desequilibre = min(Fraction(abs(h.score), 8 * h.n) for h in fortes)
    assert desequilibre == Fraction(1, 124) and 48**2*k*desequilibre**2 > 1
    print(f'Déséquilibre minimal vrai parmi les fortes : {desequilibre} > 1/(48√23).')
    m = (n - 3) * comb(n - 4, 2) * 2**(t - 1) * factorial(t)
    borne_v = 2**(n - 1) * factorial(n)
    ratio = Fraction(m, borne_v)
    assert ratio == Fraction(1, 14149632)
    print(f'm=46·C(45,2)·2^42·43!={m}. V49≥2^48·49! ; m/V49≤{ratio}.')
    for etiquette, facteur in [('fraction forte', 10192), ('P', 436), ('N négatif', 12),
                              ('variation', 448), ('solde', 424), ('perte interclasses', 24),
                              ('baisse de demi-largeur', 784)]:
        print(f'  {etiquette}={facteur}m/V49 ≤ {facteur * ratio} ≈ {float(facteur * ratio):.12g}')
    couches = partitions_en_couches(n)
    print('Couches alternées à dernière couche de taille ≥2 :')
    verifier_petites_couches(couches)
    bornes_chaines = 2**(n + 1) * couches[n]
    tetes = sum(comb(t, s) * couches[t - s] for s in range(1, 20))
    m_prime = (n - 3) * comb(n - 4, 2) * 2**t * tetes
    assert m_prime > m and bornes_chaines > borne_v
    print(f'  A49={couches[n]}, V49≥2^50 A49={bornes_chaines}.')
    print(f'  Σ_(1≤s≤19) C(43,s) A_(43−s)={tetes} ; m′=46 C(45,2) 2^43 fois cette somme={m_prime}.')
    print('  Les chaînes simples sont incluses dans la famille par couches.')
    for nom, multiplicite in [('simple', m), ('par couches', m_prime)]:
        ratio = Fraction(multiplicite, bornes_chaines)
        borne_description = descriptions(n, 49)
        print(f'  {nom} : multiplicité/V49 ≤ {ratio} ≈ {float(ratio):.12g} ; '
              f'minorant multiplicité/B(49,49) > 2^(−{(borne_description // multiplicite).bit_length()}).')
        for etiquette, facteur in [('sources fortes', 10192), ('sources faibles', 14816),
                                  ('sources contrôlées', 25008), ('P', 436), ('N négatif', 12),
                                  ('perte interne', 336), ('variation', 448), ('solde', 424),
                                  ('perte interclasses', 24), ('baisse de demi-largeur', 784)]:
            print(f'    {etiquette} ≤ {float(facteur * ratio):.12g} '
                  f'(plafond exact : {facteur}·multiplicité/(2^50 A49))')
    print('Pour chacune des deux familles de multiplicité µ : erreur forte hors panel '
          '≤ Σ_hors |ρ|K/(8V49) ≤ |T_hors ∩ R|/V49 ≤ 1−25008µ/V49.')
    print('L’ancienne capacité est 784µ/V49. Le remplacement par 424µ/V49 décale '
          'les extrémités de +1208µ/V49 et −360µ/V49 à majoration identique du reste.')


def verifier_octets(couts):
    t = Tables(3)
    types, longueurs, voisins = Counter(), {}, Counter()
    for b in sorted(range(256), key=lambda b: len(t.essentiels(b))):
        essentiels = t.essentiels(b)
        e = len(essentiels)
        types[e] += 1
        longueurs[b] = 0 if not essentiels else 1 + max(
            longueurs[h]
            for i in essentiels for bit in (0, 1)
            if len(t.essentiels(h := t.fixer(b, i, bit))) == e - 1
        )
        assert longueurs[b] == e
        if e == 2:
            assert b.bit_count() % 2 == 0
            voisins[b] = sum(
                len(t.essentiels(h := b ^ (1 << a))) == 3 and couts[h | (h << 8)] == 2
                for a in range(8)
            )
    histogramme = Counter(voisins.values())
    assert histogramme == {6: 24, 0: 6}
    print('\nFamille H⊕b aux deux repères et finalement.')
    print(f'Octets par nombre de variables essentielles : {sorted(types.items())}. '
          'Les 256 admettent une chaîne éliminant une variable essentielle à chaque restriction.')
    print(f'30 sources paires ; voisins distincts par source aux 3 entrées et coût 2 : '
          f'{sorted(histogramme.items())}. Incidences certifiées : {sum(voisins.values())}/240.')
    print('Par classe : N=30, ρ=1, 144≤C=K≤240. Masse contrôlée f=30L/V ; '
          '3f/5≤Z_famille≤f ; perte interclasse et interne nulles dans cette famille.')
    print('Erreur forte hors famille ≤ Σ_hors |ρ|K/(8V) ≤ |T_hors ∩ R|/V ≤ 1−f. '
          'Ancien intervalle par capacités avec κ=Σ_T |ρ|K/(8V) : [−κ+6f/5,κ] garanti.')


def descriptions(n, m):
    return (m + 1) * (n + m + 2) * (16 * (n + m + 2)**2)**m


def parametres():
    for n, attendu in ((49, 49), (52, 104)):
        m = isqrt(isqrt((1 << n) // n**4)) - n - 1
        assert m == attendu
        a = (n - 5) // 2
        cible = m - 4
        borne = descriptions(a, cible)
        assert borne.bit_length() <= 1 << a and n - 5 - a >= a - 1 and cible >= a + 2
        # Shannon : si tout d-aire coûte au plus u, le multiplexeur donne 2u+3.
        d, u = 4, 7
        while u < cible:
            d += 1
            u = 2 * u + 3
        fictives = n - d - 4
        plafond = Fraction(fictives, comb(n, 3))
        print(f'n={n} M={m} p=20 k={(n-2)//2} ; a={a}, M−4={cible}, '
              f'bits(B(a,M−4))={borne.bit_length()} ≤ 2^a={1 << a} ; '
              f'{n-5-a} variables de remplissage, {a-1} nécessaires au plus.')
        print(f'  30/B(n,M) > 2^(−{descriptions(n,m).bit_length()-4}) ; '
              f'f≤{Fraction(6,n*(n-1))}·|S_M|/V ; avec support essentiel de g≥{d}, '
              f'f≤{plafond}·|S_M|/V ({fictives} triples au plus).')
        a_fond = 10 if n == 49 else 11
        t = n - 4 - 2 * a_fond
        d_fond = cible - t
        assert descriptions(a_fond, d_fond).bit_length() <= 1 << a_fond
        assert d_fond >= a_fond + 2 and 2*a_fond - 1 + t == n - 5
        numerateur = 30 * (n - 3) * 2**(t - 1) * factorial(t)
        bits = (descriptions(n, m) // numerateur).bit_length()
        print(f'  Fonds amplifiés : a={a_fond}, D={d_fond}, t={t}, '
              f'bits(B(a,D))={descriptions(a_fond, d_fond).bit_length()} ≤ 2^a={1 << a_fond}; '
              f'f≥30(n−3)2^(t−1)t!/B(n,M) > 2^(−{bits}).')
    print('Longueurs ultérieures : p=⌊n/5⌋≥3, a=⌊(n−5)/2⌋≥2, M−4≥a+2, '
          'bits(B(a,M−4))≤2^a, n−5−a≥a−1. Pour c≥1 et 0<β≤1/4 fixés, '
          'log₂ B(a,M−4)=O(2^{βn})=o(2^a).')


if __name__ == '__main__':
    tables = toutes_les_tables()
    petit_controle(tables)
    greffe_49(tables)
    verifier_octets(tables)
    parametres()
