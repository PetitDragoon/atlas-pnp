# Exploration A · CYC-0056 · 28 novembre 2026

## Objectif

Décider si les inversions cachées de longueur au plus huit connectent toute la fibre étiquetée. L’exploration A a reçu l’énoncé et la littérature. Son argument porte sur la simulation des cycles longs. Le verdict global reste ouvert.

## Résultats connus

La proposition 4.10 de Gioan relie par inversions deux orientations d’un même graphe ayant les mêmes degrés entrants. Retirer la liaison 0 soustrait à toutes les orientations la même entrée au même site. Le désaccord équilibré se décompose donc en cycles dirigés cachés. Une preuve constructive du OUI pourrait simuler ces retournements en autorisant des détours sur les liaisons extérieures au désaccord.

## Approche

J’ai cherché un petit cycle dont le retournement nécessite plusieurs détours, en commençant par la longueur dix. Le parcours exhaustif non orienté donne 250 hexagones, 653 octogones et 5 166 décagones simples cachés. Parmi les décagones, 375 n’admettent aucune écriture comme différence symétrique de deux cycles simples cachés de longueur au plus huit. Une obstruction à deux pas peut aussi dépendre de l’orientation de départ. Le témoin suivant impose exactement quatre pas.

## Dérivation

Écrire un état comme un entier hexadécimal dont le bit de poids \(2^e\) représente la liaison \(e\), le bit 1 signifiant A vers B. L’état U vaut

```text
ccccccccccccccc5acaa9aacaac699c9ccccccccccc5ccccccccccccccc9ccc5
```

Dans U, retourner le décagone caché d’étiquettes successives \((80,147,145,156,157,152,153,148,151,81)\) donne l’état V

```text
ccccccccccccccc5acaa9aac995c99c9ccccccccccc6ccccccccccccccc9ccc5
```

Les deux états satisfont les 128 quotas et la lecture. Les quatre pas ci-dessous relient U à V dans le graphe de la question. Chaque ligne suit des liaisons consécutives. Un cycle dirigé dans le sens opposé à l’ordre écrit est également retournable.

| Pas | Étiquettes |
|---|---|
| 1 | 146, 144, 211, 208, 194, 195 |
| 2 | 80, 147, 144, 149, 151, 81 |
| 3 | 144, 149, 148, 153, 152, 157, 156, 145 |
| 4 | 146, 144, 211, 208, 194, 195 |

Pour montrer la minimalité, soit \(B_j(X)\) la boule fermée des états accessibles en au plus \(j\) pas depuis X. On obtient \(|B_1(U)|=86\), \(|B_2(V)|=4\,074\), puis \(B_1(U)\cap B_2(V)=\varnothing\). Tout chemin de longueur au plus trois aurait un état dans cette intersection, puisque les mouvements sont réversibles. Le chemin du tableau atteint la borne de quatre. L’hexagone auxiliaire utilisé au début et à la fin emprunte notamment les liaisons 211, 208 et 194, extérieures au décagone et aux cycles des pas 2 et 3.

Ce vérificateur se lance depuis la racine avec Python et le générateur du projet. Le parcours part du plus petit site du cycle et conserve un seul des deux sens de lecture.

```python
from collections import Counter
from experiences.reseau_glace import reseau

sites, aretes = reseau(4)
voisins = [[] for _ in sites]
for e, (a, b) in enumerate(aretes):
    if e:
        voisins[a].append((b, e))
        voisins[b].append((a, e))

def parcours(depart, chemin, etiquettes):
    site = chemin[-1]
    for voisin, e in voisins[site]:
        if voisin == depart and len(chemin) >= 4 and chemin[1] < site:
            yield tuple(etiquettes + [e])
        if len(chemin) < 10 and voisin > depart and voisin not in chemin:
            yield from parcours(depart, chemin + [voisin], etiquettes + [e])

cycles = [cycle for site in range(len(sites))
          for cycle in parcours(site, [site], [])]
assert Counter(map(len, cycles)) == {6: 250, 8: 653, 10: 5166}

def masque(edges):
    return sum(1 << e for e in edges)

def donnees(cycle):
    total = masque(cycle)
    return total, masque(cycle[::2]), masque(cycle[1::2])

courts = [donnees(c) for c in cycles if len(c) <= 8]
supports = {m for m, _, _ in courts}
assert sum(all((masque(c) ^ m) not in supports for m in supports)
           for c in cycles if len(c) == 10) == 375

u = int('ccccccccccccccc5acaa9aacaac699c9ccccccccccc5ccccccccccccccc9ccc5', 16)
v = int('ccccccccccccccc5acaa9aac995c99c9ccccccccccc6ccccccccccccccc9ccc5', 16)
for etat in (u, v):
    assert etat & 1
    assert all(sum((etat >> e) & 1 for e, ab in enumerate(aretes) if s in ab) == 2
               for s in range(len(sites)))

def inverser(etat, cycle):
    m, pair, impair = donnees(cycle)
    assert any(m == mc and {pair, impair} == {pc, ic}
               for mc, pc, ic in map(donnees, cycles))
    assert (etat & m) in (pair, impair)
    return etat ^ m

decagone = (80, 147, 145, 156, 157, 152, 153, 148, 151, 81)
assert inverser(u, decagone) == v
aux = (146, 144, 211, 208, 194, 195)
chemin = (aux, (80, 147, 144, 149, 151, 81),
          (144, 149, 148, 153, 152, 157, 156, 145), aux)
courant = u
for cycle in chemin:
    courant = inverser(courant, cycle)
assert courant == v

def boule(etat, rayon):
    atteints = {etat}
    front = {etat}
    for _ in range(rayon):
        suivants = {s ^ m for s in front for m, pair, impair in courts
                    if (s & m) in (pair, impair)} - atteints
        atteints.update(suivants)
        front = suivants
    return atteints

gauche, droite = boule(u, 1), boule(v, 2)
assert (len(gauche), len(droite)) == (86, 4074)
assert gauche.isdisjoint(droite)
```

## Hypothèses

La certification emploie le graphe biparti simple produit par le générateur en période quatre. Sur un cycle parcouru dans l’ordre, les liaisons A vers B occupent exactement une des deux parités de position lorsqu’il est dirigé. Ce test tient compte des deux orientations possibles.

## Points de rupture

La réduction qui simulerait chaque cycle de longueur dix en au plus trois pas échoue sur U. Le témoin laisse possible une simulation dépendant du cycle, de l’orientation ou de la longueur. Il ne sépare pas deux composantes. Une recherche de liaisons bloquées par un motif d’orientation partiel a également été tentée par SAT. La recherche générale a été interrompue sans certificat.

## Références

[Gioan, proposition 4.10, p. 1360](https://www.lirmm.fr/~gioan/telecharger/2007%20Gioan%20-%20Enumerating%20degree%20sequences%20in%20digraphs%20and%20a%20cycle-cocycle%20reversing%20system%20%5BEurop.J.Comb.%5D.pdf#page=10) · [Générateur étiqueté](../../../experiences/reseau_glace.py) · [Énoncé figé](../../01_PROBLEM/cycle-0056/spec.md).

## Prochaine expérience

Tester un catalogue de détours de profondeur quatre sur tout décagone et toute orientation qui le dirige. Pour chaque décagone donné, un catalogue de chemins fixe des conditions sur les bits nécessaires aux pas successifs. Couvrir par ces conditions toutes les orientations compatibles se ramène à une insatisfaisabilité finie. Une réponse positive à cette étape laisserait à traiter les cycles plus longs et la couverture globale.

## Confiance argumentée

La distance quatre repose sur un chemin explicite et sur deux boules exhaustives disjointes. L’absence d’un chemin de longueur trois pour cette paire est vérifiable indépendamment de la méthode utilisée pour la trouver. Le passage du résultat local au verdict demandé sur toute la fibre reste à démontrer.
