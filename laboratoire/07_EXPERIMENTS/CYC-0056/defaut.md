# Connexité des secteurs à une verticale minoritaire

Sur le graphe étiqueté de période 4 avec le bit 0 fixé à 1, chaque état ayant exactement une verticale A → B par interface rejoint P. Il en va de même pour chaque état ayant exactement quinze verticales A → B par interface. Ces deux secteurs contiennent respectivement **171 202 884 643 363** et **93 885 452 868 941** orientations.

## Réduction aux couches

Numérotons les couches et leurs interfaces par k modulo 4. Une arête verticale de l’interface k part du site A de la couche k et rejoint le site B situé dans la même colonne de la couche k−1. Pour une seule verticale positive, pₖ désigne sa colonne, parmi les seize positions numérotées x+4y.

Fixés pₖ et pₖ₊₁, les contraintes horizontales de la couche k sont les suivantes. Chaque A doit porter deux bits 1 horizontaux, sauf en pₖ où il en porte un. Chaque B doit recevoir deux bits 1 horizontaux, sauf en pₖ₊₁ où il en reçoit un. La couche 0 respecte également la lecture. Une fois les quatre positions fixées, la fibre est le produit cartésien des quatre ensembles horizontaux. Une orientation complète est uniquement déterminée par ses quatre mots horizontaux et ces quatre positions.

Le programme énumère les possibilités de chaque site A, en soustrayant les contributions des quotas restants aux B. Il écarte un préfixe lorsqu’un quota devient négatif ou dépasse le nombre de voisins A encore disponibles. Il partitionne ensuite les mots valides par retournements de cycles horizontaux simples cachés de longueur au plus huit. Pour un tel support, si le mot obtenu en le retournant reste valide, chaque sommet du support y avait une entrée et une sortie. Le cycle était donc dirigé dans le mot source. Réciproquement, retourner un cycle dirigé conserve chaque quota.

## Lemme de déplacement sur deux couches

Fixons une interface k et les positions extérieures pₖ₋₁, pₖ₊₁. Considérons les couches k−1 et k ainsi que leur interface commune. Les sommets du graphe réduit sont les triplets formés de pₖ et des deux indices de composantes horizontales. Pour pₖ fixé, chacun de ces triplets représente un ensemble connexe par mouvements horizontaux.

On y ajoute les transitions issues des hexagones simples cachés ayant deux arêtes verticales sur l’interface k. Un tel hexagone déplace pₖ de sa colonne source à sa colonne cible. Le parcours fixe deux bits horizontaux dans chaque couche. Dans chaque composante, le programme prend tous les mots qui présentent les bits requis et relève le numéro de la nouvelle composante après inversion des deux bits. Les choix des mots dans les deux couches sont indépendants. Le produit de leurs listes donne donc exactement les arcs possibles pour cet hexagone. On peut préparer la paire de mots témoins par mouvements horizontaux, effectuer le retournement et recommencer. Chaque trajet dans le graphe réduit se relève ainsi en un trajet légal, sans changer une autre interface ou une autre couche.

**Vérification finie.** Pour chacune des 256 paires de positions extérieures, ce graphe réduit est connexe et contient chacune des seize positions possibles de pₖ. La lecture complémentaire 0 est vérifiée séparément pour traiter le second secteur. Le tableau additionne les nombres de sommets des 256 graphes par interface. Le maximum est celui d’un seul graphe réduit.

| Lecture de calcul | Interfaces | Nombre de graphes par interface | Sommets cumulés par interface | Maximum |
|---|---|---:|---:|---:|
| 1 | 0, 1 | 256 | 8 734 | 55 |
| 1 | 2, 3 | 256 | 7 744 | 34 |
| 0 | 0, 1 | 256 | 9 614 | 51 |
| 0 | 2, 3 | 256 | 7 744 | 34 |

## Du lemme à P

Pour relier deux états du secteur à une verticale, régler successivement p₀, p₁, p₂, p₃ sur les positions de la cible par le lemme. Régler ensuite les mots horizontaux des couches 0 et 1 en appliquant le lemme à leur interface 1, avec la même position d’interface au départ et à l’arrivée. Le dernier triplet atteint contient les deux mots horizontaux demandés, que l’on rejoint au sein de leur produit de composantes. Faire de même pour les couches 2 et 3 sur l’interface 3. Ce dernier trajet préserve les deux premières couches. Cette construction prouve la connexité de tout le secteur.

Pour quinze verticales positives, inverser toutes les flèches donne une bijection vers le secteur à une verticale positive **avec lecture 0**. Cette bijection transporte les cycles dirigés cachés en cycles dirigés cachés, dans l’autre sens. Le calcul de la seconde lecture et la même construction prouvent donc la connexité du secteur d’origine avec son bit 0 fixé à 1.

Dans P, les types 0 et 1 valent 1, les types 2 et 3 valent 0. Un tour vertical droit alterne un type 0 de A vers B et un type 3 de B vers A sur chacune des quatre couches. Les seize tours droits ont des supports disjoints, et les quinze effectués hors de la colonne de la liaison 0 sont cachés. Un seul de ces retournements donne une entrée dans le secteur à une verticale. Retourner les quinze donne une entrée dans le secteur à quinze verticales, toujours avec lecture 1.

## Rejeu et dénombrement

Depuis la racine du projet, exécuter `python3 -B laboratoire/07_EXPERIMENTS/CYC-0056/defaut.py`. Le vérificateur lit les extrémités du générateur et reconstruit les cycles par parcours en profondeur. Il conserve les 108 cycles horizontaux et les 188 hexagones inter-couches non orientés. Il vérifie les 2 048 instances du lemme.

Pour compter les orientations, pour chaque couche k, la matrice Tₖ de format 16 × 16 contient en case (i,j) le nombre de mots horizontaux compatibles avec pₖ = i et pₖ₊₁ = j. Le nombre d’états est la trace du produit T₀T₁T₂T₃. En remplaçant les nombres de mots par les nombres de composantes horizontales, la même formule dénombre les sommets du quotient global avant les mouvements inter-couches.

| Verticales positives, lecture réelle 1 | Motifs verticaux possibles | Sommets du quotient horizontal | Orientations |
|---:|---:|---:|---:|
| 1 | 65 536 | 264 523 | 171 202 884 643 363 |
| 15 | 65 536 | 291 055 | 93 885 452 868 941 |

La réduction à deux couches s’étend comme **critère suffisant** aux autres poids r. Il faudrait vérifier, pour les masques extérieurs de poids r, la connexité des graphes à interface centrale mobile, puis rattacher un état du secteur à P. Les résultats ci-dessus portent exclusivement sur r = 1 et r = 15.
