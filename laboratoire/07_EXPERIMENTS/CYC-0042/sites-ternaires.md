# CYC-0042 · Sites ternaires et projection monotone du permanent

**Lemme du 28 novembre 2026, proposé à l’audit.** Fixons m ≥ 1. Après substitution des poids de site par des constantes rationnelles non négatives ou par les indéterminées formelles Xᵢⱼ, supposons que chaque site possède au plus trois états de poids non nul. Soit t le nombre de sites qui en possèdent exactement trois. Si le polynôme de glace est identiquement le permanent de taille m, alors

```text
m! ≤ 2^(t + ⌊m/2⌋),
t ≥ ⌈log₂(m!)⌉ − ⌊m/2⌋.
```

La première inégalité ne demande que l’égalité des supports. Le support désigne l’ensemble des monômes à coefficient non nul, sans compter leurs multiplicités. La preuve vaut sur tout graphe fini dont les états physiques spécifient un sens sur chaque arête incidente et dont les seules contraintes entre sites sont les accords sur leurs arêtes communes.

## 1. Partition des orientations

En chaque site ternaire, choisir un état et placer les deux autres dans un second groupe. Les t choix de groupe donnent au plus 2ᵗ branches. Une orientation de poids non nul appartient à une branche unique, car son état physique à chaque site détermine son groupe. La somme des polynômes des branches est donc exactement le polynôme initial, même si deux orientations produisent le même monôme. Les coefficients de chaque branche sont non négatifs. Tout monôme d’une branche non nulle appartient donc au support du permanent. Une branche incompatible a un polynôme nul et peut être écartée.

## 2. Factorisation d’une branche

Un site à un seul état est fixé. À tout site qui a deux états, attribuer un bit local zᵥ pour choisir entre les deux. Pour une arête e incidente au site v, l’indicateur « e entre en v » est une constante dans {0,1}, le bit zᵥ ou son complément 1−zᵥ. Une orientation cohérente exige que les deux indicateurs aux extrémités de e soient complémentaires. Si les deux indicateurs sont constants, la condition est déjà satisfaite ou invalide la branche. S’il y a une seule extrémité variable, l’arête impose son bit. S’il y en a deux, elle impose une équation de parité zᵥ ⊕ z𝓌 = εₑ, où εₑ vaut 0 ou 1.

Relier les bits par ces équations de parité, en conservant les choix de bit imposés par une constante. Dans une composante connexe, fixer le bit d’un site fixe tous les autres par propagation. Une incompatibilité de parité ou de valeur imposée annule la branche. Dans une branche compatible, chaque composante est fixée ou admet exactement deux affectations opposées. Les composantes libres se choisissent indépendamment. Chaque liste de choix cohérents définit une seule orientation physique, car les sens de toutes les arêtes figurent dans les états choisis.

Le polynôme non nul d’une branche s’écrit donc

```text
M₀ · ∏C (M꜀,₀ + M꜀,₁).
```

M₀ est le produit des poids des sites fixés et des composantes fixées. Pour chaque composante libre C, M꜀,ᵦ est le produit des poids locaux dans l’affectation déterminée par le bit de référence b. Chacun de ces termes est un monôme en X, muni d’un coefficient rationnel strictement positif. La branche peut donner deux fois le même monôme, avec des coefficients égaux ou distincts. Dans le comptage de son support, un tel facteur n’offre alors qu’un seul choix.

## 3. Lignes et colonnes occupées par un facteur

Pour un monôme U, le degré de ligne i est la somme des exposants des Xᵢⱼ sur j. Définir symétriquement le degré de colonne j. Tout monôme du permanent a degré 1 en chaque ligne et chaque colonne.

Fixons un terme de chaque facteur sauf un facteur F. Le produit des termes fixés est un monôme R de coefficient positif. Pour tout terme U de F, le monôme RU apparaît avec coefficient strictement positif dans la branche et dans la somme finale. En conséquence, chaque degré de ligne de U vaut 1 moins le degré de cette ligne dans R. La même égalité vaut pour les colonnes. Les degrés de U sont donc constants sur les termes de F et valent 0 ou 1. Ils définissent un ensemble de lignes Iꜰ et un ensemble de colonnes Jꜰ. Chaque terme de F est un appariement des lignes de Iꜰ aux colonnes de Jꜰ et ces ensembles ont le même cardinal. Ce raisonnement s’applique aussi au facteur monomial M₀.

En prenant simultanément un terme de chaque facteur, on obtient un monôme du permanent. Les ensembles de lignes des facteurs sont donc disjoints et couvrent les m lignes. Les ensembles de colonnes satisfont la même propriété. Un facteur avec deux monômes distincts exige au moins deux lignes. En effet, l’appariement de deux ensembles vides est unique et deux singletons imposent l’unique variable Xᵢⱼ. Ainsi, au plus ⌊m/2⌋ facteurs possèdent réellement deux choix de monôme. Une branche contient au plus 2^⌊m/2⌋ monômes distincts. L’union des supports d’au plus 2ᵗ branches contient au plus 2^(t + ⌊m/2⌋) monômes. Le permanent formel en contient m!, d’où les deux bornes.

Des sites différents peuvent porter la même indéterminée. Le raisonnement par degrés couvre précisément ces identifications et écarte toute puissance répétée au sein d’un monôme présent. Les identifications ultérieures entre les variables cibles, par exemple l’évaluation de toutes les entrées à 1, changent le support à mesurer. Les coefficients des branches peuvent s’additionner jusqu’à 1 quand leurs supports se recouvrent. La preuve ne suppose ni des coefficients locaux entiers, ni une orientation unique par permutation.

### Contre-vérification par cycles alternants, proposée par B2

Dans une même branche, choisir partout le premier terme de chaque binôme pour former le monôme P, puis partout le second pour former Q. P et Q sont deux permutations, éventuellement égales. Toute recombinaison des termes est encore une permutation par positivité, et utilise seulement des arêtes du graphe biparti P ∪ Q. Les arêtes communes sont forcées. Les autres composantes sont des cycles alternants disjoints, comportant chacun au moins deux lignes et offrant exactement deux couplages parfaits. Le nombre de permutations que cette branche peut contenir est donc au plus 2^⌊m/2⌋.

## 4. Exemple atteignant le plafond d’une branche

Posons r = ⌊m/2⌋ et numérotons les lignes de 0 à m−1. Pour chaque a de 0 à r−1, poser u = 2a et v = u+1. Prendre le produit des r facteurs

```text
Xᵤᵤ Xᵥᵥ + Xᵤᵥ Xᵥᵤ
```

et le multiplier par Xₘ₋₁,ₘ₋₁ si m est impair. On obtient 2ʳ permutations, en choisissant indépendamment de transposer ou de fixer chaque paire (u,v). Chaque choix donne un monôme différent de coefficient 1.

Ce produit se réalise sur le tore de glace avec au plus deux états par site. Prendre n = 2m et orienter les ports 0 et 2 de A vers B, les ports 1 et 3 de B vers A (numérotation du générateur). Pour chaque paire a, prendre le cycle horizontal à y = 0, k = 2a. De A(x,0,2a), il suit le port 0 vers B(x,0,2a), puis le port 1 vers A(x+1,0,2a). Les cycles sont simples et disjoints. Sur leurs sites, autoriser soit l’état de référence, soit l’inversion simultanée des ports 0 et 1. La cohérence propage le même choix sur tout le cycle, indépendamment des autres cycles. En A(0,0,2a), donner aux deux choix, dans cet ordre, les poids Xᵤᵤ et Xᵤᵥ. En A(1,0,2a), leur donner Xᵥᵥ et Xᵥᵤ. Les deux choix ont poids 1 ailleurs sur le cycle. Tout site hors des cycles admet seulement l’état de référence, de poids 1, sauf B(0,1,0) qui porte le facteur fixe Xₘ₋₁,ₘ₋₁ si m est impair. Les arêtes hors des cycles restent dans leur sens de référence. Le polynôme annoncé s’ensuit, y compris pour m = 1 où la liste des cycles est vide.

Une vérification des arêtes du générateur pour m de 1 à 7 retrouve r composantes sur les ports actifs 0 et 1, chacune de taille 2n, sans voisin actif supplémentaire dans ces deux ports. Le contrôle suivant compare les choix indépendants au sous-ensemble des permutations préservant chacune des paires. Il vérifie aussi les seuils numériques sans logarithmes flottants.

```python
from itertools import permutations, product
from math import factorial

for m in range(1, 8):
    r = m // 2
    obtenues = set()
    for inversions in product((0, 1), repeat=r):
        p = list(range(m))
        for a, inversion in enumerate(inversions):
            u, v = 2*a, 2*a+1
            if inversion:
                p[u], p[v] = p[v], p[u]
        obtenues.add(tuple(p))
    attendues = {p for p in permutations(range(m))
                 if all(i // 2 == j // 2 for i, j in enumerate(p))}
    assert obtenues == attendues and len(obtenues) == 2**r
    t_min = (factorial(m)-1).bit_length() - r
    print(m, len(obtenues), factorial(m), t_min)
```

| m | Monômes de l’exemple | Monômes du permanent | Seuil nécessaire sur t |
|---|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | 2 | 6 | 2 |
| 4 | 4 | 24 | 3 |
| 5 | 4 | 120 | 5 |
| 6 | 8 | 720 | 7 |
| 7 | 8 | 5 040 | 10 |

La réalisation atteint le plafond de support pour une branche. Dès m = 3, le permanent possède aussi des permutations qui échangent des indices entre deux blocs. L’atteinte du seuil sur t pour une projection complète reste ouverte. La preuve exploite la positivité pour transférer le support d’une branche au polynôme final. Des constantes signées ou la réduction des coefficients en caractéristique positive peuvent faire disparaître un monôme par annulation. Les sites à plus de trois états sortent également de l’hypothèse du lemme.
