# CYC-0042 · Audit mathématique du 28 novembre 2026

Source — OK. J’ai contrôlé l’énoncé figé (SHA-256 `bb8f7b2e11ec241f093b6aeadc5b9adee14b42c998d8e93ee2e51301b89b6e5b`), le brouillon commun (`2a30db94d4b33407c7ee173b03e51b5de68978e4d00b0e4261faf2f3c55f0d7c`) et le complément sur les sites ternaires (`8511ebd9a3a9eb1a948631e71f0b19be5be64888a93179ee2d6c84dd80ad6e5a`). Les incidences des deux constructions sont celles du générateur imposé. Le théorème 2 de l’article original de Valiant donne la complétude du permanent par p-projections pour tout corps de caractéristique différente de deux. Le passage du permanent à ce tore et la borne sur les supports locaux ont ici des preuves directes. [Énoncé](../../01_PROBLEM/cycle-0042/spec.md) · [Démonstration](../DRAFTS/CYC-0042.md) · [Complément quantitatif](../../07_EXPERIMENTS/CYC-0042/sites-ternaires.md) · [L. G. Valiant, *Completeness classes in algebra*, théorème 2](https://sites.math.washington.edu/~billey/colombia/references/valiant.completeness.1979.pdf)

Logique — OK. En période $n=2m+4$, une ligne commence avec un bit de flux 1 sur le port $x$ et sa dernière case interdit de poursuivre horizontalement. Une fois le bit transféré vers $v$, aucun site restant de la ligne ne peut recréer un flux. La colonne additionne ses deux arrivées dans les entiers, interdit leur simultanéité et impose la sortie 1. Ces deux invariants sélectionnent une permutation. La permutation fixe le préfixe de chaque ligne, le segment terminal de chaque colonne et toutes les liaisons de transfert. Chaque retour imposé est simple. La première portion se distingue par l’abscisse, les deux suivantes par l’ordonnée. Les couches intérieures séparent les retours des deux couches actives. Le générateur alterne le signe du déplacement à chaque étage, et le nombre pair $n-4$ de dernières descentes fournit l’abscisse 0 requise. Les trajectoires et les sites du fond déterminent ainsi chaque bit jusque sur la couture. La réciproque donne le coefficient 1 pour chaque monôme.

Pour un support maximal de deux, un site binaire porte un bit de choix. Sur chaque arête, les deux indicateurs physiques d’entrée sont complémentaires. Les contraintes restantes sont des égalités de parité et des bits imposés. Le produit sur les composantes indépendantes est exact, y compris lorsque la cohérence échoue et que le résultat s’annule. Après projection, chaque facteur est une somme d’au plus deux monômes. Dans une factorisation non nulle du permanent, les degrés minimaux et maximaux par ligne s’ajoutent dans l’anneau intègre des polynômes. Chaque ligne revient tout entière à un facteur, et de même pour chaque colonne. La présence de chaque $X_{ij}$ force sa ligne et sa colonne dans le même facteur. Ainsi le permanent est irréductible. Un produit de facteurs d’au plus deux monômes ne peut le donner dès $m=3$. Les annulations éventuelles et les identifications de poids ont déjà eu lieu dans ces facteurs. Pour $m=2$, les quatre sites distincts du cycle $s,x$ de période 2 fournissent les deux termes. Pour $m=1$, un site forcé porte la seule variable et tout le tore reste dans sa référence. Le minimum du maximum local est bien 1, 2, puis 3.

Pour le complément quantitatif, chaque site ternaire est scindé en deux groupes disjoints, l’un singleton et l’autre double. Chaque orientation autorisée appartient donc à une seule des $2^t$ branches. Les monômes, eux, peuvent être partagés entre branches. Sur les rationnels non négatifs, le support de chaque branche est contenu dans celui du résultat. Dans une branche non nulle, fixons un monôme de chacun des facteurs de parité, sauf un. Chacune des deux possibilités du dernier facteur complète le produit en une permutation. Le degré sur toute ligne ou colonne est donc constant entre ces deux possibilités, et vaut 0 ou 1. Chaque facteur de support à deux monômes occupe au moins deux lignes, car une ligne et une colonne données ne peuvent être appariées que d’une seule façon. Les ensembles de lignes de ces facteurs sont disjoints. Cela borne le support d’une branche par $2^{\lfloor m/2\rfloor}$, puis celui de l’ensemble par $2^{t+\lfloor m/2\rfloor}$.

J’ai contre-vérifié la dernière étape en prenant les produits de deux choix opposés dans tous les facteurs de la branche. Ils donnent deux permutations $P,Q$. Chaque autre monôme de la branche est un couplage parfait dans $P\cup Q$. Les arêtes communes y sont forcées et chaque cycle alternant, sur au moins deux lignes, donne exactement deux possibilités. Ce deuxième argument donne le même plafond. Les coefficients rationnels strictement positifs et les occurrences répétées du même $X_{ij}$ préservent ces deux preuves. Un exposant 2 dans un terme survivant serait incompatible avec l’appartenance au support du permanent.

Hypothèses — OK. Pour chaque $m\ge1$, le routage principal calcule une période paire, puis chaque poids parmi $0,1,X_{ij}$. Les supports sont comptés sur ces expressions formelles avant toute évaluation de la matrice. Les $m^2$ variables de la cible sont indépendantes. Les $12n^3$ entrées locales, les $2n^3$ sites et les $4n^3$ arêtes donnent une construction en $O(m^3)$ opérations sur mots et une sortie explicite d’au plus $O(m^3\log(m+1))$ bits. La projection alternative du binôme B utilise $n=2m$ et au plus cinq états. Le support binaire exclut toute période paire, quelle que soit sa taille, pour $m\ge3$, avec des constantes signées sur tout corps. En revanche, la borne quantitative sur $t$ suppose que la somme n’annule aucun monôme par compensation, comme avec les constantes rationnelles non négatives du complément. En caractéristique positive ou avec constantes signées, cette preuve par inclusion des supports cesse de s’appliquer. Des évaluations où les $X_{ij}$ sont identifiés entre eux changent la cible. Des poids locaux qui seraient déjà des polynômes arbitraires changeraient la notion de projection.

Contre-exemple — OK. J’ai rejoué les deux programmes du seuil. Le calcul physique pour $m=1,\ldots,5$ donne respectivement 1, 2, 6, 24 et 120 monômes, tous de coefficient 1. Les nombres de sites ternaires sont 0, 4, 12, 24 et 40, en accord avec $2m(m-1)$. À l’ordre 5, le tore comprend 5 488 sites et 10 976 liaisons, dont 5 398 sites forcés et 50 binaires. La sortie JSON coïncide avec la mesure déposée. L’évaluateur binaire retrouve l’énumération exhaustive sur 48 supports pondérés et trois matrices d’ordre deux, avec des signes et une évaluation à zéro. J’ai aussi rejoué la critique géométrique de A2, l’énumération de C1, le filtre de parité de C2 et la contraction du binôme B. Sur les 3 125 applications de cinq lignes vers cinq colonnes essayées par A2, 120 respectent les degrés de glace. Chez C2, 24 des 512 configurations de parité survivent à l’ordre 4. La contraction en période $2m$ redonne les 720 monômes de l’ordre 6. Dans l’expérience où une ligne du fond est libérée à l’ordre 2, les deux coefficients doublent. Ce témoin justifie que la prescription du volume extérieur fait partie de la preuve. [Expériences et mesures](../../07_EXPERIMENTS/CYC-0042/experience.md) · [Critique](../../07_EXPERIMENTS/CYC-0042/critique.md) · [Filtre de C2](../../07_EXPERIMENTS/CYC-0042/c2.md) · [Contraction de B2](../../07_EXPERIMENTS/CYC-0042/b2.md)

Pour éprouver le découpage quantitatif sur le graphe lui-même, j’ai considéré les quatre sites ternaires du routage d’ordre 2. J’ai choisi successivement chacun des trois états comme singleton, dans les $3^4=81$ partitions des quatre sites. Pour chacune des $2^4=16$ branches, j’ai donné poids 1 aux états restants et appelé l’évaluateur binaire. Sur 1 296 branches, 1 135 donnent zéro orientation, 160 en donnent une et une en donne deux. Chaque partition restitue exactement les deux orientations. Pour le contrôle du plafond par cycles, j’ai fixé la première permutation à l’identité par renommage des colonnes, puis énuméré toutes les secondes permutations jusqu’à $m=7$. Le comptage des couplages de leur union, ligne par ligne en gardant le masque des colonnes occupées, donne les maxima 1, 2, 2, 4, 4, 8 et 8. Sur le tore lui-même, j’ai transcrit les paires disjointes du §4 du complément en tables physiques et énuméré leur polynôme avec `glace_projection_permanent.polynome`. Ces sept maxima sont atteints avec tous les coefficients égaux à 1. À l’ordre 7, seuls huit des 5 040 monômes du permanent appartiennent à cette branche.

Les vérifications des deux programmes principaux se reproduisent depuis la racine du dépôt.

```sh
python3 -B experiences/glace_trois_etats.py
python3 -B experiences/glace_deux_etats.py
```

Le contrôle des 1 296 branches peut se rejouer ainsi depuis la même racine.

```sh
PYTHONPATH=experiences python3 -B - <<'PY'
from collections import Counter
from itertools import product

from glace_deux_etats import evaluer
from glace_projection_permanent import ETATS
from glace_trois_etats import projection

poids, aretes = projection(2)
tables = [{p: 1 for p, w in zip(ETATS, t) if w != 0} for t in poids]
sites = [i for i, t in enumerate(tables) if len(t) == 3]
histogramme = Counter()
for isoles in product(*(tables[i] for i in sites)):
    total = 0
    for bits in product((0, 1), repeat=len(sites)):
        branche = tables.copy()
        for i, seul, bit in zip(sites, isoles, bits):
            branche[i] = {p: 1 for p in tables[i] if (p == seul) == bool(bit)}
        valeur = evaluer(branche, aretes)
        histogramme[valeur] += 1
        total += valeur
    assert total == 2
assert histogramme == {0: 1135, 1: 160, 2: 1}
print(sorted(histogramme.items()))
PY
```

Formalisation — OK. La pièce du formaliseur ordonne les quantificateurs sur la taille, le support formel, le corps et la projection. Elle distingue la famille générique de la famille au support ternaire explicite avec un poids indépendant par état autorisé. Pour ces deux familles, la somme sur $4n^3$ bits d’arêtes a un témoin arithmétique de taille $O(n^3)$ et de degré au plus $10n^3$, ce qui donne l’appartenance à VNP. La projection transmet la complétude sur les rationnels. En caractéristique deux, l’identité locale et le seuil restent valides, tandis que le permanent lui-même y égale le déterminant. La formalisation soumise est une vérification mathématique sur papier. Le cycle vise le niveau 3 et ne comporte pas d’attestation de noyau Lean. [Contrôle du formaliseur](../../07_EXPERIMENTS/CYC-0042/formalisation.md)

Correspondance — OK. L’énoncé demandait une projection uniforme sur ce tore, sur tout son volume, avec une prescription de bord et une multiplicité contrôlées. Les constructions, les tests et la preuve répondent à ces obligations. Le complément donne en outre $t\ge\lceil\log_2(m!)\rceil-\lfloor m/2\rfloor$ pour des poids monotones, soit $\Omega(m\log m)$ sites ternaires. Les $2m(m-1)$ sites ternaires de la construction donnent une borne supérieure. Le minimum précis de $t$ reste ouvert. Cette lacune concerne l’optimisation supplémentaire et laisse la réponse à l’énoncé figé complète.

**Avis favorable au niveau 3** pour la projection, le seuil local et le corollaire monotone avec les portées ci-dessus. J’ai réutilisé la preuve principale de C1, les objections de A2, la formalisation et le contrôle par parité de C2, le complément par facteurs de B1 et ma première contribution B2 sur la période $2m$. Ma seconde preuve par cycles alternants a été communiquée à B1 pendant l’audit et reprise dans son complément. Cette filiation identifie le recoupement des preuves. La priorité mondiale du résultat n’a pas été étudiée. L’audit porte sur le polynôme à poids de site et laisse ouvertes les questions séparées des seuls poids de liaison, des classes VP et VNP, de la décision 3SAT et de P contre NP.
