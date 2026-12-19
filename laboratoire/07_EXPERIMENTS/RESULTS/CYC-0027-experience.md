# CYC-0027 · Contrôle des classes et des trois familles

## Passage entier à quatre entrées

Le programme reprend les coûts minimaux de l’énumérateur d’ouverture jusqu’à cinq portes. À n=M=4, il y a 10 624 fonctions de coût quatre et V₄=13 624. Pour chacun des huit mintermes indépendamment, il compte 2 896 extrémités intérieures positives et 1 584 négatives. Ces effectifs se retrouvent sur chacune des deux sections x₄=0 et x₄=1. Le solde du passage vaut +1 312.

Dans la seconde méthode, u est l’octet bas et r le XOR des deux octets. La table de la classe r paramétrée par u a pour octets (u,u⊕r). Pour chaque u à quatre portes, le programme visite ses huit voisins dans le cube des octets et retient ceux de coût cinq. Leurs degrés donnent les valeurs suivantes.

| ρ | Classes | Somme des degrés | Somme des C_R | Classes à C_R négatif, nul, positif |
|---|---:|---:|---:|---|
| 0 | 128 | 18 240 | 0 | 0, 128, 0 |
| 1 | 128 | 17 600 | 10 496 | 0, 26, 102 |

La somme pondérée vaut 10 496=8×1 312. Les 35 840 arêtes orientées satisfont 35 840≤8×10 624≤8V₄. Avec τ=1/48, les classes faibles contribuent zéro. Le résidu signé normalisé vaut 164/1 703. Cette valeur excède 1/24 dans cette instance de contrôle, extérieure au calendrier admissible. La case ρ=0 y contient une masse d’arêtes non nulle. À quatre entrées, ρ ne prend que les deux valeurs du tableau. Ces observations ne renseignent pas la fréquence des classes aux grandes longueurs.

## Recouvrements au passage 49→50

Nous avons construit les quatre noyaux du multiplexeur B et les douze noyaux « exactement un » C par leurs valeurs logiques. Les 16 tables sont distinctes. L’énumérateur certifie les coûts quatre et cinq des deux extrémités dans chaque cas. À 49 entrées, le contrôle représente exactement les fonctions prolongées par leurs monômes, sans matérialiser leurs tables. Il compare ces représentations et teste l’appartenance à la famille d’ouverture. Un membre de cette dernière se restreint sur les quatre premières entrées à un noyau du passage 4→5 et ses autres monômes forment une partition des 45 indices restants.

| Famille | Positives | Négatives | Communes à l’ouverture par signe | Hors ouverture par signe |
|---|---:|---:|---:|---:|
| B | 92 | 92 | 2 | 90 |
| C | 276 | 276 | 6 | 270 |

Les coûts 49 et 50 suivent de l’élimination successive des 45 entrées de parité et du circuit qui les ajoute. À indice distingué j=4, les 16 noyaux prolongés emploient la partition en singletons de l’ouverture. Pour j>4, le monôme x₁x₂x₃xⱼ croise la séparation entre les quatre premières entrées et les autres, ce qui exclut l’appartenance. B et C demeurent disjointes après prolongement. Leur réunion avec l’ouverture ajoute 720 fonctions, dont 360 de chaque signe, et conserve le solde +1 312 B₄₅. À n=52 ces prolongements atteignent les coûts 52 et 53.

La famille A est également disjointe de l’ouverture à 49. Fixer x₅,…,x₄₉ à zéro laisse h(x₄)⊕p, p h(x₄) ou son complément. Les quatre fonctions unaires h et les trois choix de la paire p donnent 26 tables distinctes, de coût maximal deux. Les noyaux intérieurs de l’ouverture coûtent exactement quatre. A est disjointe de B et C puisque tout noyau prolongé de B ou C contient un monôme quartique impliquant les trois pivots et qu’une extrémité intérieure de A omet un pivot.

## Présence de A aux rayons prescrits

Pour c=1, β=1/4, le test entier (qn)⁴≤2ⁿ<((q+1)n)⁴ certifie les deux calendriers, avec M=q−n−1. Pour r=M−2 et m=⌊(n−3)/2⌋, posons U=(r+1)(m+r+2)[16(m+r+2)²]ʳ. Le programme calcule U par entiers et compare sa longueur binaire à 2ᵐ, logarithme binaire du nombre de tables sur m variables.

| n | M | r | m | Borne sur U | 2ᵐ | Coût minimal avant le dépassement de r | Entrées fraîches nécessaires au plus / disponibles |
|---|---:|---:|---:|---:|---:|---:|---:|
| 49 | 49 | 47 | 23 | <2⁷⁸⁰ | 8 388 608 | 25 | 22 / 23 |
| 52 | 104 | 102 | 24 | <2¹⁸⁵⁰ | 16 777 216 | 79 | 23 / 25 |

À chaque repère, il existe une table de coût supérieur à r. Sur le chemin depuis zéro vers une telle table, chaque retournement d’une valeur coûte au plus m portes. Au premier dépassement, le dernier coût u≤r vérifie u≥r−m+1. Ajouter r−u variables fraîches par XOR augmente exactement ce coût, une porte par variable, par restriction successive. Cela prouve L>0 aux deux repères sans en calculer la valeur. Le majorant de la part de A dans V_M vaut respectivement 3/784 et 3/884. La comparaison au seuil par élévation au carré donne 1 073 088≤5 531 904 et 1 166 400≤7 033 104. Le solde du complément reste ouvert.

## Reproduction

Depuis la racine du projet, exécuter la commande suivante. La sortie doit être identique au relevé archivé. Le contrôle à n=4 énumère les coûts jusqu’à cinq portes. Le contrôle à n=49 manipule les polynômes des familles prescrites et les deux repères de A ne demandent que de l’arithmétique entière.

```sh
python3 -B laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py
```

[Programme](../classes_passage_adjacent.py) · [Relevé](CYC-0027-classes.txt) · [Énumérateur des coûts](../orientations_tailles_adjacentes.py)
