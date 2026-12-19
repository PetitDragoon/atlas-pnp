"""Contrôles finis de CYC-0031. Exécution : python3 -B masse_sources_canalisantes.py."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt


class Tables:
    """Le bit d'adresse a est la sortie sur les bits de a, x0 en poids faible."""

    def __init__(self, n):
        self.n = n
        self.taille = 1 << n
        self.plein = (1 << self.taille) - 1
        self.x = [
            sum(1 << a for a in range(self.taille) if a & (1 << i))
            for i in range(n)
        ]

    def fixer(self, f, i, valeur):
        """Répéter la section fixée sur les deux moitiés, sans renuméroter."""
        if valeur:
            section = f & self.x[i]
            return section | (section >> (1 << i))
        section = f & (self.plein ^ self.x[i])
        return section | (section << (1 << i))

    def essentiels(self, f):
        return [i for i in range(self.n) if f != self.fixer(f, i, 0)]

    def controles(self, f):
        controles = []
        for i, valeur in product(range(self.n), range(2)):
            section = self.fixer(f, i, valeur)
            if section in (0, self.plein):
                controles.append((i, valeur, int(section == self.plein)))
        return controles

    def envelopper(self, f, i, valeur, verdict):
        masque = self.x[i] if valeur else self.plein ^ self.x[i]
        return (f | masque) if verdict else (f & (self.plein ^ masque))

    def poids_signe(self, f, triple):
        parites = f
        for i in triple:
            parites = self.fixer(parites, i, 0) ^ self.fixer(parites, i, 1)
        return Fraction(self.taille - 2 * parites.bit_count(), self.taille)


def majorite(a, b, c):
    return (a & b) | ((a | b) & c)


def certifier_majorite():
    """Énumérer tous les DAG à trois entrées et au plus trois portes."""
    t = Tables(3)

    @lru_cache(None)
    def sorties_binaires(a, b):
        cases = (a & b, a & ~b, ~a & b, t.plein & ~(a | b))
        sorties = {0}
        for case in cases:
            sorties |= {s | case for s in sorties}
        return sorties

    # Les paires avec constante, répétition ou ordre inversé sont couvertes :
    # les seize tables binaires incluent projections, négations et constantes.
    def prolongements(fils):
        return set().union(*(sorties_binaires(a, b) for a, b in combinations(fils, 2)))

    initial = tuple(t.x)
    visibles = {0, t.plein, *initial}
    for g in prolongements(initial):
        etage = (*initial, g)
        for h in prolongements(etage):
            visibles.update(prolongements((*etage, h)))
    assert majorite(*initial) not in visibles
    print(f"Majorité de trois bits : {len(visibles)}/256 tables atteintes à coût ≤3 ; "
          "coût exact 4 par (a ET b) OU ((a OU b) ET c).")


def verifier_corrections():
    # K est un symbole à deux valeurs : les identités ainsi testées restent
    # vraies en lui substituant une fonction non constante des autres entrées.
    symboles = Tables(4)
    x, y, w, k = symboles.x
    for octet in range(256):
        correction = octet | (octet << 8)
        if symboles.fixer(correction, 2, 0) == correction:
            continue
        table = (x & y & k) ^ correction
        for i, valeur in ((2, 0), (0, 1), (1, 1)):
            assert i in symboles.essentiels(table)
            table = symboles.fixer(table, i, valeur)
            assert 3 in symboles.essentiels(table)
        assert table in (k, symboles.plein ^ k)
    for bit_w in range(2):
        litteral = w if bit_w else symboles.plein ^ w
        assert (x & y & k) ^ (x & y & litteral) == x & y & (k ^ litteral)
    print("K symbolique : après w=0, x=1, y=1, chaque correction dépendant de w "
          "laisse K ou son complément ; les deux mintermes valent xy(K XOR ℓ).")
    t = Tables(5)
    x, y, w, z0, z1 = t.x
    coeur = z0 ^ z1
    source = x & y & coeur
    assert t.essentiels(source) == [0, 1, 3, 4]
    assert t.fixer(t.fixer(source, 0, 1), 1, 1) == coeur
    corrections = [sum(octet << (8 * z) for z in range(4)) for octet in range(256)]
    dependantes = impaires = 0
    for octet, correction in enumerate(corrections):
        table = source ^ correction
        if t.fixer(correction, 2, 0) == correction:
            assert octet.bit_count() % 2 == 0
            continue
        dependantes += 1
        impaires += octet.bit_count() % 2
        # Les fixations w=0, x=1, y=1 éliminent trois entrées essentielles.
        for i, valeur in ((2, 0), (0, 1), (1, 1)):
            assert i in t.essentiels(table)
            table = t.fixer(table, i, valeur)
            assert len(t.essentiels(table)) >= 2
        assert table in (coeur, t.plein ^ coeur)
    assert (dependantes, impaires) == (240, 128)
    for bit_w in range(2):
        adresse = 3 + 4 * bit_w
        partenaire = source ^ corrections[1 << adresse]
        litteral = w if bit_w else t.plein ^ w
        assert partenaire == x & y & (coeur ^ litteral)
        assert len(t.essentiels(partenaire)) == 5
    assert t.poids_signe(source, (0, 1, 2)) == 1
    print("Classe de xy(z0 XOR z1) : 256 corrections, 240 dépendantes de w, "
          "128 impaires ; toutes les impaires exigent ≥4 portes par restriction.")
    print("Mintermes x=y=1, w=0 ou 1 : deux partenaires, poids signé +1 ; "
          "minimum source 3 et minima partenaires 4 "
          "(4 et 5 entrées essentielles, circuits explicites).")


def coder(t, source, ordre):
    controles = {i: (v, c) for i, v, c in t.controles(source)}
    coeur = source
    for i in ordre:
        v, verdict = controles[i]
        coeur = t.fixer(coeur, i, 1 - v)
    image = coeur
    for i in reversed(ordre):
        v, _ = controles[i]
        image = t.envelopper(image, i, v, verdict)
        verdict ^= 1
    return image


def decoder(t, image, p):
    residu = image
    prefixe = []
    for _ in range(p - 1):
        (controle,) = t.controles(residu)
        i, v, c = controle
        prefixe.append((i, v))
        residu = t.fixer(residu, i, 1 - v)
    verdict = 1 - c
    source = residu
    for i, v in reversed(prefixe):
        source = t.envelopper(source, i, v, verdict)
    canoniques = [i for i, _, _ in t.controles(source)[:p]]
    indices_lus = [i for i, _ in prefixe]
    (dernier,) = set(canoniques) - set(indices_lus)
    return source, (*indices_lus, dernier), len(t.controles(residu))


def verifier_restrictions(t, table, controles, coeur):
    for i, v, _ in controles:
        assert i in t.essentiels(table)
        table = t.fixer(table, i, 1 - v)
        assert len(t.essentiels(table)) >= 2
    assert table == coeur


def verifier_codage(p):
    t = Tables(p + 4)
    # Des contrôles de part et d'autre des trois variables du cœur.
    coeur = majorite(t.x[1], t.x[3], t.x[5])
    disponibles = sorted(set(range(t.n)) - {1, 3, 5})
    sources = set()
    presentations = 0
    for controles in combinations(disponibles, p):
        (extra,) = set(disponibles) - set(controles)
        for verdict in range(2):
            fonds = [coeur] + [t.envelopper(coeur, extra, v, verdict) for v in range(2)]
            for fond, valeurs in product(fonds, product(range(2), repeat=p)):
                source = fond
                for i, v in zip(controles, valeurs):
                    source = t.envelopper(source, i, v, verdict)
                sources.add(source)
                presentations += 1
    images = set()
    ambigus = triples_testes = 0
    for source in sorted(sources):
        controles = t.controles(source)
        verifier_restrictions(t, source, controles, coeur)
        indices = {i for i, _, _ in controles}
        for triple in combinations(range(t.n), 3):
            dehors = len(indices.difference(triple))
            assert t.poids_signe(source, triple) >= 1 - Fraction(2, 1 << dehors)
            triples_testes += 1
        for ordre in permutations(i for i, _, _ in controles[:p]):
            image = coder(t, source, ordre)
            retrouvee, ordre_lu, nb_derniers = decoder(t, image, p)
            assert (retrouvee, ordre_lu) == (source, ordre)
            controles_par_indice = {i: (i, v, c) for i, v, c in controles}
            sequence = [controles_par_indice[i] for i in ordre]
            sequence.extend(c for c in controles if c[0] not in ordre)
            verifier_restrictions(t, image, sequence, coeur)
            assert image not in images
            images.add(image)
            ambigus += nb_derniers > 1
    assert presentations > len(sources) and ambigus > 0
    assert len(images) == len(sources) * factorial(p)
    print(f"n={t.n}, p={p} : {presentations} présentations, {len(sources)} sources "
          f"distinctes, {len(images)} images distinctes et inversées, dont "
          f"{ambigus} à dernier contrôle ambigu ; {triples_testes} poids vérifiés.")
    print(f"  Coûts exacts des sources et images : {p + 4} ou {p + 5}, "
          "par restriction jusqu'à la majorité et réalisation d'une porte par test.")


def verifier_reperes():
    print("Repères du calendrier (c=1, β=1/4) ; bornes de descriptions et de coût.")
    for n, d, attendu in ((49, 9, 49), (52, 10, 104)):
        b = 20
        rayon = isqrt(isqrt((1 << n) // n**4)) - n - 1
        assert rayon == attendu
        assert ((rayon + n + 1) * n)**4 <= 1 << n < ((rayon + n + 2) * n)**4
        h = n - b - d
        t = h // 2
        r = rayon - b
        fils = t + r + 2
        descriptions = (r + 1) * fils * (16 * fils**2)**r
        assert descriptions.bit_length() <= 1 << t
        assert r - t + 1 >= 2 and h - t >= t - 1
        # H coûte exactement r : le premier franchissement de r laisse un coût
        # dans [r-t+1,r], puis chaque XOR sur une entrée neuve coûte une porte.
        cout_k = r + b - 2
        assert (cout_k + 2, cout_k + 3) == (rayon, rayon + 1)
        triples = comb(b, 2) * d
        incidences = 2 * triples
        q, k = comb(n, 3), (n - 2) // 2
        assert 36 * k * incidences**2 > q**2
        seuil = next(j for j in range(2, n) if 36 * k * (n * j * (j - 1))**2 > q**2)
        for nb_controles in range(2, n + 1):
            for nb_fictives in range(n - nb_controles + 1):
                borne = nb_controles * (nb_controles - 1) * nb_fictives
                if 36 * k * borne**2 > q**2:
                    assert nb_controles >= seuil
        assert factorial(5)**2 < 48**2 * k <= factorial(6)**2
        print(f"n={n}, M={rayon}, b={b}, d={d}, h={h}, t={t}, r={r} ; "
              f"N sur {descriptions.bit_length()} bits, 2^t={1 << t}, "
              f"coût avant remplissage dans [{r-t+1},{r}], "
              f"≤{t-1} XOR neufs pour {h-t} entrées disponibles.")
        print(f"  s(K)={cout_k}, s(F)={cout_k+2}, s(T_a F)={cout_k+3} "
              f"(restriction/réalisation) ; {triples} triples, "
              f"≥{incidences} incidences, q={q}, k={k}, seuil conservateur p*={seuil}.")
    for p in (5, 6, 20):
        print(f"p={p} : 8/p!={Fraction(8, factorial(p))} ; "
              f"1/p!={Fraction(1, factorial(p))}.")


if __name__ == "__main__":
    certifier_majorite()
    verifier_corrections()
    for p in (2, 3):
        verifier_codage(p)
    verifier_reperes()
