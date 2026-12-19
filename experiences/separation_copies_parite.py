"""Contrôles finis pour le cadrage du 15 décembre 2026. Python seul, sans écriture."""

from itertools import combinations
from random import Random


def exemples():
    complet = list(combinations(range(4), 2))
    yield "K4", complet
    yield "K3,3", [(i, j) for i in range(3) for j in range(3, 6)]
    for n in (3, 4):
        yield f"prisme {n}", [
            (a+i, a+(i+1) % n) for a in (0, n) for i in range(n)
        ] + [(i, i+n) for i in range(n)]
    moitie = [e for e in complet if e != (0, 1)] + [(0, 4), (1, 4)]
    yield "pont", moitie + [(i+5, j+5) for i, j in moitie] + [(4, 9)]


def couches(colonnes):
    """Bases disjointes successives, puis décomposition de la dernière colonne."""
    reste = list(range(len(colonnes)))
    bases = []
    while reste:
        base = {}
        suite = []
        for i in reste:
            a, masque = colonnes[i], 1 << i
            while a:
                j = a.bit_length() - 1
                if j not in base:
                    base[j] = a, masque
                    break
                b, indices = base[j]
                a, masque = a ^ b, masque ^ indices
            if not a:
                suite.append(i)
        bases.append(base)
        cible = colonnes[reste[0]]
        reste = suite
    for base in bases:
        a, masque = cible, 0
        while a:
            b, indices = base[a.bit_length() - 1]
            a, masque = a ^ b, masque ^ indices
        yield masque


def controle(nom, aretes):
    alea = Random(15)
    n = 2 * len(aretes) // 3
    inc = [[e for e, ij in enumerate(aretes) if v in ij] for v in range(n)]
    assert all(len(liste) == 3 for liste in inc)
    # Charge 1 au sommet 0. Un chemin de 0 à i laisse i seul en défaut.
    chemins = {0: 0}
    file = [0]
    arbre = set()
    for i in file:
        for e in inc[i]:
            a, b = aretes[e]
            j = a ^ b ^ i
            if j not in chemins:
                chemins[j] = chemins[i] ^ (1 << e)
                arbre.add(e)
                file.append(j)
    assert len(chemins) == n
    libres = {i: min(set(es) - arbre) for i, es in enumerate(inc) if set(es) - arbre}
    assert 2 * len(libres) >= n + 2
    # Mot brut : un triplet disjoint par clause, motif interdit encodé en binaire.
    copies = [0] * len(aretes)
    perturbations = dict.fromkeys(libres, 0)
    interdits = []
    for i, es in enumerate(inc):
        for motif in range(8):
            if motif.bit_count() % 2 == (i == 0):
                continue
            for j, e in enumerate(es):
                bit = 1 << (3*len(interdits) + j)
                copies[e] |= bit
                if e == libres.get(i) and not motif & (1 << j):
                    perturbations[i] |= bit
            interdits.append(motif)
    assert all(m.bit_count() == 2 for m in perturbations.values())

    def repeter(x):
        return sum(m for j, m in enumerate(copies) if x & (1 << j))

    def defauts(mot):
        return [i for i, a in enumerate(interdits) if (mot >> (3*i)) & 7 == a]

    def projeter(x, lectures):
        return sum(((x & m).bit_count() % 2) << j for j, m in enumerate(lectures))

    prives = set()
    rang = {}
    for x in range(1 << len(copies)):
        erreurs = defauts(repeter(x))
        assert len(erreurs) % 2 == 1
        ligne = sum(1 << i for i in erreurs)
        while ligne:
            j = ligne.bit_length() - 1
            if j not in rang:
                rang[j] = ligne
                break
            ligne ^= rang[j]
        if len(erreurs) == 1:
            prives.add(erreurs[0])
    assert len(rang) == len(interdits)
    # Contrôle de la réunion de toutes les activations, pas seulement des singletons.
    cas = 0
    for t in range(len(copies) + 1):
        for essai in range(9 if t else 1):
            lectures = [1 << i for i in range(t)] if not essai else [
                alea.randrange(1 << len(copies)) for _ in range(t)
            ]
            colonnes = [1 | (projeter(chemins[i], lectures) << 1) for i in libres]
            groupes = list(couches(colonnes))
            assert len(groupes) * (t+1) >= len(libres)
            assert sum(a.bit_count() for a in groupes) == sum(groupes).bit_count()
            points, bascules = [], []
            for groupe in groupes:
                x = z = 0
                for j, i in enumerate(libres):
                    if groupe & (1 << j):
                        x ^= chemins[i]
                        z ^= perturbations[i]
                points.append(x)
                bascules.append(z)
            assert len({projeter(x, lectures) for x in points}) == 1
            for choix in range(1, 1 << len(groupes)):
                z = sum(m for j, m in enumerate(bascules) if choix & (1 << j))
                for j, x in enumerate(points):
                    if choix & (1 << j):
                        assert not defauts(repeter(x) ^ z)
                        cas += 1
    # Partition en morceaux. Tester aussi des mots arbitraires et des mots de Q.
    for nombre in range(1, n + 1):
        morceaux = [list(range(i, n, nombre)) for i in range(nombre)]
        bords = []
        for morceau in morceaux:
            bord = 0
            for i in morceau:
                for e in inc[i]:
                    bord ^= 1 << e
            bords.append(bord)

        def separer(mot):
            sortie = 0
            for morceau in morceaux:
                valeurs = {}
                coherent = True
                parite = int(0 in morceau)
                for i in morceau:
                    for j, e in enumerate(inc[i]):
                        for a in range(4):
                            valeur = (mot >> (12*i + 3*a + j)) & 1
                            if valeurs.setdefault(e, valeur) != valeur:
                                coherent = False
                        parite ^= valeurs[e]
                sortie ^= coherent and parite
            return sortie

        for _ in range(24):
            x = alea.getrandbits(len(copies))
            assert separer(repeter(x)) == 1
            q = sum((a ^ alea.randint(1, 7)) << (3*j)
                    for j, a in enumerate(interdits))
            assert not defauts(q) and separer(q) == 0
            brut = alea.getrandbits(3 * len(interdits))
            # Échantillon du noyau des parités de bord.
            for _ in range(256):
                decalage = alea.getrandbits(len(copies))
                if not projeter(decalage, bords):
                    assert separer(brut) == separer(brut ^ repeter(decalage))
                    break

    # Support des termes à vérifier : une clause entière et deux bits de
    # la clause voisine. Retrouver la paire ordonnée depuis la trace résiduelle.
    termes = {}
    for c in range(len(interdits)):
        for j, e in enumerate(inc[c // 4]):
            u, v = aretes[e]
            voisin = u ^ v ^ (c // 4)
            for d in range(4*voisin, 4*voisin+4):
                paire = (7 ^ (1 << inc[voisin].index(e))) << (3*d)
                terme = (7 << (3*c)) | paire
                trace = (1 << (3*c+j)) | paire
                termes[terme] = (trace, [f for f in inc[c // 4] if f != e])
    assert len(termes) == 48*n
    for terme, (trace, axes) in termes.items():
        assert [m for m in termes if (m & trace) == trace] == [terme]
        # Dérivée mixte du monôme en ses deux directions non partagées.
        assert all((copies[e] & terme).bit_count() == 1 for e in axes)
        assert terme & ~(copies[axes[0]] | copies[axes[1]]) == trace

    # Reconstituer la lecture unique à partir des écarts seuls.
    def adaptatif(ecarts):
        constante = lecture = 0
        for i, es in enumerate(inc):
            lignes = [(ecarts >> (12*i + 3*a)) & 7 for a in range(4)]
            if lignes[0] ^ lignes[1] ^ lignes[2] ^ lignes[3]:
                continue

            def local(val):
                return sum((val ^ lignes[a]) == interdits[4*i+a]
                           for a in range(4)) % 2

            c = local(0)
            constante ^= c
            for j, e in enumerate(es):
                lecture ^= (c ^ local(1 << j)) << e
        return constante, lecture

    for essai in range(200):
        if essai < 100:
            w = sum((a ^ alea.randint(1, 7)) << (3*j)
                    for j, a in enumerate(interdits))
        else:
            w = alea.getrandbits(3 * len(interdits))
        x = sum(bool(w & (m & -m)) << e for e, m in enumerate(copies))
        c, lecture = adaptatif(w ^ repeter(x))
        direct = 0
        for i in defauts(w):
            bloc = w >> (12*(i//4))
            if (bloc ^ (bloc >> 3) ^ (bloc >> 6) ^ (bloc >> 9)) & 7 == 0:
                direct ^= 1
        assert c ^ ((x & lecture).bit_count() % 2) == direct
        if essai < 100:
            assert direct == 0
    assert adaptatif(0) == (1, 0)

    print(nom, n, len(libres), 1 << len(copies), len(prives), len(rang), cas)


def controle_local_cinq():
    # Valeurs locales des quatre vecteurs, sans imposer la charge.
    # Pour chaque u,v, mélanger la même translation au quadruplet (0,u,v,u+v).
    # Vérifier le nombre de points dans le plan et l'existence d'une position libre.
    for u in range(8):
        for v in range(8):
            assert any(all(a ^ i for i in (0, u, v, u ^ v)) for a in range(8))
    # Les supports de taille <= 4 des fonctions affines non nulles sont des plans.
    for coeff in range(1, 8):
        for constante in (0, 1):
            points = [x for x in range(8)
                      if ((coeff & x).bit_count() ^ constante) & 1]
            assert len(points) == 4 and points[0] ^ points[1] ^ points[2] ^ points[3] == 0


def local_exhaustif():
    for charge in (0, 1):
        mauvais = [a for a in range(8) if a.bit_count() % 2 != charge]
        for bloc in range(4096):
            ecarts = [(bloc >> (3*i)) & 7 for i in range(4)]
            garde = not (ecarts[0] ^ ecarts[1] ^ ecarts[2] ^ ecarts[3])
            table = []
            for valeur in range(8):
                erreurs = sum((valeur ^ e) == a for a, e in zip(mauvais, ecarts))
                table.append(int(garde) * (erreurs % 2))
            for valeur in range(8):
                attendu = table[0]
                for bit in (1, 2, 4):
                    if valeur & bit:
                        attendu ^= table[bit] ^ table[0]
                assert attendu == table[valeur]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les contrôles exigent les assertions Python.")
    local_exhaustif()
    controle_local_cinq()
    print("Graphe | sommets | activables | mots cohérents | clauses isolées | rang | cas")
    for exemple in exemples():
        controle(*exemple)
