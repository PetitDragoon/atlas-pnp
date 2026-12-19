"""CYC-0052. Rejeu : python3 -B laboratoire/07_EXPERIMENTS/annulation_cibles.py."""

from collections import Counter
from dataclasses import dataclass
from decimal import ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, log2

from composantes_xor_pivots import arbres_monotones, composantes
from masse_sources_canalisantes import Tables
from rarete_compensation_classes import partitions_en_couches, toutes_les_tables
from solde_complement_degres import population_bloc, relever
from solde_selecteur_biaise import arrondir, tetes_admises


TRIPLES = tuple(combinations(range(4), 3))
QUATRE = Tables(4)
VOISINS = tuple(tuple(a ^ (1 << i) for i in range(8)) for a in range(256))


def plongements(triple):
    """Une paire (L[a], H[b]) encode les deux tranches par L[a] | H[b]."""
    w, = set(range(4)) - set(triple)
    bases = [sum(((a >> j) & 1) << i for j, i in enumerate(triple)) for a in range(8)]
    bas = [sum(1 << point for i, point in enumerate(bases) if a & (1 << i))
           for a in range(256)]
    haut = [f << (1 << w) for f in bas]
    return bas, haut


@dataclass
class Totaux:
    positives: int = 0
    negatives: int = 0
    recouvrement: int = 0
    positives_connexes: int = 0
    mixtes: int = 0
    cibles: int = 0


def degres_classe(tables, couts, rayon, sources):
    depart = [f in sources for f in tables]
    arrivee = [couts[f] == rayon + 1 for f in tables]
    degres = [sum(arrivee[b] for b in VOISINS[a]) if present else 0
              for a, present in enumerate(depart)]
    tries = sorted(degres)
    capacite = sum(tries[128:]) - sum(tries[:128])
    return depart, arrivee, degres, capacite


def montrer_temoin(cible, couts, rayon, sources, k, repere):
    """Reconstituer directement deux arêtes et le test de leurs classes."""
    signes = set()
    for triple in TRIPLES:
        bas, haut = plongements(triple)
        a = bas.index(cible & bas[255])
        d = a ^ haut.index(cible & haut[255])
        if d.bit_count() % 2 or (repere and d in (0, 255)):
            continue
        tables = [bas[b] | haut[b ^ d] for b in range(256)]
        depart, _, _, capacite = degres_classe(tables, couts, rayon, sources)
        if 36 * k * capacite**2 <= sum(depart)**2:
            continue
        for i, b in enumerate(VOISINS[a]):
            if depart[b]:
                source = tables[b]
                signe = int(QUATRE.poids_signe(source, triple))
                if signe not in signes:
                    signes.add(signe)
                    print(f"  cible=0x{cible:04x} source=0x{source:04x} "
                          f"I={triple} adresse={i} signe={signe:+d} classe d=0x{d:02x} "
                          f"N_classe={sum(depart)} K={capacite}")
    assert signes == {-1, 1}


def flux(couts, rayon, sources, connexes, repere):
    """Chaque arête est lue depuis sa cible, dans le cube de correction de son triple."""
    k = 23 if repere else 1
    entrees = [[0, 0, 0] for _ in couts]
    classes_par_triple = []
    for triple in TRIPLES:
        bas, haut = plongements(triple)
        fortes = 0
        for d in range(256):
            if d.bit_count() % 2 or (repere and d in (0, 255)):
                continue
            tables = [bas[a] | haut[a ^ d] for a in range(256)]
            if repere:
                # Le théorème d'addition de l'arbre exige une section multivariée.
                assert all(len(QUATRE.essentiels(f)) >= 2 for f in tables)
            depart, arrivee, degres, capacite = degres_classe(tables, couts, rayon, sources)
            if 36 * k * capacite**2 <= sum(depart)**2:
                continue
            fortes += 1
            for a, cible in enumerate(tables):
                if not arrivee[a] or (repere and cible not in connexes):
                    continue
                # La parité des deux tranches de la cible est la même.
                # Une correction inverse les deux parités.
                signe = 1 if a.bit_count() % 2 else -1
                for b in VOISINS[a]:
                    if depart[b]:
                        assert degres[b] and signe == (-1)**b.bit_count()
                        entrees[cible][int(signe < 0)] += 1
                        if signe > 0 and tables[b] in connexes:
                            entrees[cible][2] += 1
        classes_par_triple.append(fortes)
    assert len(set(classes_par_triple)) == 1
    totaux = Totaux()
    for p, n, pc in entrees:
        totaux.positives += p
        totaux.negatives += n
        totaux.positives_connexes += pc
        totaux.recouvrement += min(p, n)
        totaux.mixtes += min(p, n) > 0
        totaux.cibles += p + n > 0
    print(f"r={rayon} k={k} classes fortes/triple={classes_par_triple} "
          f"cibles touchées={totaux.cibles} mixtes={totaux.mixtes} "
          f"P={totaux.positives} N={totaux.negatives} C={totaux.recouvrement} "
          f"P avec source connexe={totaux.positives_connexes}")
    exemple = next(f for f, (p, n, _) in enumerate(entrees) if p and n)
    montrer_temoin(exemple, couts, rayon, sources, k, repere)
    return totaux


def controle_quatre(couts, connexes):
    sphere = {f for f, s in enumerate(couts) if s == 4}
    directs = {f for f in sphere if len({i for i, _, _ in QUATRE.controles(f)}) >= 2}
    masques = population_bloc(sphere - directs, QUATRE)
    sources = sphere - directs - masques
    v = sum(s <= 4 for s in couts)
    assert (v, len(sources), len(directs), len(masques)) == (13624, 10624, 0, 0)
    print(f"Contrôle n=M=4, p=2, V={v} |R|={len(sources)} "
          f"directs={len(directs)} masqués={len(masques)}. Toutes les classes fortes de R.")
    total = flux(couts, 4, sources, connexes, repere=False)
    p, n, c = total.positives, total.negatives, total.recouvrement
    assert (p, n) == (4 * 14048, 4 * 3552)
    variation = p + n - 2 * c
    a = 8 * v * len(TRIPLES)
    print(f"A={a} C/A={Fraction(c, a)} D={p+n} D−2C={variation} "
          f"|P−N|={abs(p-n)} X={Fraction(p-n, a)} "
          f"perte entre cibles={variation-abs(p-n)}")


def orbite_etoile():
    etoile = 0x89  # (x0 ET x1) XOR l'indicatrice de 000, CYC-0041.
    orbite = set()
    for perm in permutations(range(3)):
        f = relever(etoile, perm, 3)
        for translation in range(8):
            g = sum(((f >> (a ^ translation)) & 1) << a for a in range(8))
            orbite.update((g, g ^ 255))
    return orbite


def controle_calendrier(couts, connexes):
    etoiles = orbite_etoile()
    assert 0x98 in etoiles
    essentiel = {f for f, s in enumerate(couts) if s == 3 and len(QUATRE.essentiels(f)) == 4}
    candidates = {f for f in connexes if couts[f] == 4}
    tranches = set()
    aretes = {f: [] for f in candidates}
    for triple in TRIPLES:
        bas, haut = plongements(triple)
        for a in range(256):
            for b in range(256):
                f = bas[a] | haut[b]
                if f not in candidates:
                    continue
                if a in etoiles or b in etoiles:
                    tranches.add(f)
                d = a ^ b
                if d in (0, 255) or d.bit_count() % 2:
                    continue
                for i in range(8):
                    source = f ^ bas[1 << i] ^ haut[1 << i]
                    if source in essentiel:
                        signe = int(QUATRE.poids_signe(source, triple))
                        assert signe == -int(QUATRE.poids_signe(f, triple)) != 0
                        aretes[f].append((triple, i, source, signe))
    comptes = Counter()
    for f in tranches:
        p = sum(signe > 0 for _, _, _, signe in aretes[f])
        n = sum(signe < 0 for _, _, _, signe in aretes[f])
        if p and n:
            comptes[p, n] += 1
    assert sum(comptes.values()) == 1920
    print(f"Calendrier : coût 4 et composante XOR unique de taille 4 : {len(candidates)}, "
          f"dont {len(tranches)} avec une tranche b★ (orbite {len(etoiles)}). "
          f"Mixtes : {sum(comptes.values())}, profil (P,N) : {sorted(comptes.items())}.")
    f = 0x0198
    assert f in tranches and couts[f] == 4 and (f & 255) == 0x98
    assert {source for _, _, source, _ in aretes[f]} >= {0x0110, 0x0990}
    print("Témoin 0x0198, x0 bit faible, tranche x3=0 : 0x98. "
          "I croissant ; bit faible de l'adresse = premier indice de I.")
    for triple, i, source, signe in aretes[f]:
        print(f"  I={triple} adresse={i} source=0x{source:04x} "
              f"taille={couts[source]} q_I(source)={signe:+d}")
    print("Pour k=⌊(n−2)/2⌋, 8η·256<1 dès n=3644 "
          "(36·1820 ≤ 256² < 36·1821).")
    assert 36 * 1820 <= 256**2 < 36 * 1821


def compter_greffes(r):
    t = 49 - r
    # Forêt d'enfants de racine OU non singletons ; le bloc contenant
    # la première étiquette détermine une récurrence sans surcomptage.
    sans_feuille = [1]
    for j in range(1, t + 1):
        sans_feuille.append(sum(comb(j - 1, i - 1) * arbres_monotones(i)
                                * sans_feuille[j - i] for i in range(2, j + 1)))
    # Quand il n'y a aucune feuille, retirer l'enfant unique de taille t.
    admis = sum(comb(t, i) * sans_feuille[t - i] for i in range(20)) - arbres_monotones(t)
    assert admis == tetes_admises(t, 20)
    couches = partitions_en_couches(t)
    exclus = sum(comb(t, i) * couches[t - i] for i in range(1, 20)) if r == 6 else 0
    assert 0 <= exclus < admis
    multiplicite = comb(49, 4) * comb(45, t) * (1 << t) * (admis - exclus)
    print(f"r={r} t={t} e_admis={admis} couches retirées={exclus} B_r={multiplicite}")
    return multiplicite


def volume_dag(n, m):
    """Majorer la boule par le dépliage en profondeur de DAG minimaux orientés."""
    @lru_cache(None)
    def descriptions(portes, precedentes):
        disponibles = n + precedentes
        if portes == 0:
            return disponibles
        total = 0
        for gauche in range(portes):
            droite = portes - gauche - 1
            if droite:
                choix_droite = descriptions(droite, precedentes + gauche)
            else:
                # Référence déjà disponible, distincte du résultat de gauche.
                choix_droite = disponibles + gauche - 1
            total += descriptions(gauche, precedentes) * choix_droite
        return total

    # 2 orientations finales, 5 tables normalisées par porte, 2 ordres
    # de fils par porte. Les constantes et littéraux sont comptés séparément.
    return 2 + 2 * n + sum(Fraction(2 * 5**s * descriptions(s, 0), 2**s)
                           for s in range(1, m + 1))


def reperes(couts, connexes):
    print("Repère n=M=49, p=20. Cibles locales connexes, d pair non constant.")
    totaux = {}
    for r in (4, 5, 6):
        sources = {f for f, s in enumerate(couts) if s == r}
        totaux[r] = flux(couts, r, sources, connexes, repere=True)
    attendus = ((56192, 14208, 9216, 50432), (101632, 33920, 29952, 100480),
                (19328, 5760, 5376, 19328))
    for mesures, attendu in zip(totaux.values(), attendus):
        assert (mesures.positives, mesures.negatives, mesures.recouvrement,
                mesures.positives_connexes) == attendu

    b = {r: compter_greffes(r) for r in totaux}
    v_min = (1 << 50) * arbres_monotones(49)
    for m in range(1, 8):
        exact = sum(s <= m for s in couts)
        assert exact <= volume_dag(4, m)
        if m == 1:
            assert exact == volume_dag(4, m)
    print("Majorant du volume par DAG orientés : vérifié sur les sept boules "
          "exactes à quatre variables ; égalité au rayon 1.")
    ancien = comb(98, 49) // 50 * 16**49 * 100**50
    v_max = volume_dag(49, 49)
    denom = 8 * comb(49, 3)
    assert denom == 147392 and v_min < v_max < ancien
    print(f"T=18424 A={denom}V ; {v_min} ≤ V ≤ {v_max}.")
    print(f"log₂ du majorant du volume ≈ {log2(v_max):.9f}.")
    numerateurs = {}
    for attribut in ("recouvrement", "positives", "negatives", "positives_connexes"):
        brut = sum(b[r] * getattr(total, attribut) for r, total in totaux.items())
        z = Fraction(brut, denom)
        numerateurs[attribut] = z
        print(f"{attribut} : masse brute={brut} ; numérateur sur V={z} ; "
              f"rapport ∈ [{arrondir(z / v_max, ROUND_FLOOR)}, "
              f"{arrondir(z / v_min, ROUND_CEILING)}]")
    u, l = Fraction(1495800, 1495921), Fraction(836797500, 1015635527)
    seuil = Fraction(308041622, 10**11)
    print(f"L={l} U={u} τ={seuil}. Avec c,p,n,pc les quatre rapports ci-dessus, "
          "X ∈ [max(P_D+pc−L, 2·max(p,P_D+pc)−U), U−2n], "
          "à intersecter avec les bornes déjà disponibles.")
    c = numerateurs["recouvrement"]
    n = numerateurs["negatives"]
    pc = numerateurs["positives_connexes"]
    for nom, bas, haut in (
        ("C/A suffisant via U", (u - seuil) / 2, (u - seuil) / 2),
        ("Manque du certificat c pour ce seuil", (u - seuil) / 2 - c / v_min,
         (u - seuil) / 2 - c / v_max),
        ("Excédent de U−2n sur τ", u - 2 * n / v_min - seuil, u - 2 * n / v_max - seuil),
        ("Écart de L−pc à τ à P_D=0", l - pc / v_min - seuil, l - pc / v_max - seuil),
    ):
        print(f"{nom} ∈ [{arrondir(bas, ROUND_FLOOR)}, {arrondir(haut, ROUND_CEILING)}]")


def main():
    couts = toutes_les_tables()
    connexes = {f for f in range(65536) if composantes(QUATRE, f) == (15,)}
    controle_quatre(couts, connexes)
    controle_calendrier(couts, connexes)
    reperes(couts, connexes)


if __name__ == "__main__":
    main()
