# Rapport C scellé — 28 novembre 2026

Le poids huit admet un état complet de désaccord 4 pour lequel tout premier mouvement augmente le désaccord. Une sortie vers 0 existe, et le plus petit maximum de désaccord le long d’une sortie est exactement 6.

## État

Numéroter les liaisons de 0 à 255 selon `reseau(4)`. Pour chaque type (j=0,1,2,3), le bit (a) de l’entier suivant donne l’orientation de la liaison (4a+j), avec le bit de poids faible en position 0.

| Type | Entier hexadécimal |
|---|---|
| 0 | ffee1100aa00ff55 |
| 1 | a500ffa5ffa5a500 |
| 2 | 1a51ee5a555a5aaa |
| 3 | 40bf00ff00ff00ff |

Les interfaces par ordre de couche valent 00ff, 00ff, 00ff, 40bf. Chacune a huit bits à 1. La différence entre les deux masques distincts est 4040, soit deux positions. Les deux frontières entre ces masques donnent donc 4.

## Certificat du blocage

À partir du graphe privé de la liaison 0, énumérer depuis chaque sommet minimal (s) les chemins simples de longueur au plus 8 dont les sommets intérieurs sont strictement supérieurs à (s). Fermer en (s) en gardant le sens qui a pour première liaison un numéro inférieur à celui de la dernière. Cette procédure énumère une fois chaque support. Pour chacun des 903 supports, vérifier si les bits des liaisons alternent le long du cycle. Dans l’affirmative, complémenter ces bits et recalculer le désaccord. Sur les 65 cycles dirigés, 8 conduisent à 6, 51 à 8, et 6 à 12. Ainsi le maximum de toute sortie vers un désaccord moindre est au moins 6. Cette obstruction vaut pour toute longueur de trajet sans hausse.

## Certificat de sortie

Inverser les cycles dans l’ordre ci-dessous. Les liaisons sont données dans leur ordre cyclique et leurs bits alternent dans l’état atteint avant chaque inversion.

| Pas | Liaisons | Désaccord obtenu |
|---|---|---|
| 1 | 26, 27, 202, 203, 136, 139, 72, 75 | 6 |
| 2 | 136, 203, 200, 250, 251, 138 | 4 |
| 3 | 136, 154, 152, 170, 168, 186, 184, 138 | 4 |
| 4 | 72, 139, 136, 154, 155, 74 | 4 |
| 5 | 26, 27, 216, 219, 152, 155, 74, 75 | 0 |

Cette sortie atteint la borne inférieure 6, soit une hausse minimale de 2. Dans le sous-graphe de désaccord au plus 6, la recherche en largeur avec déduplication a trouvé aux distances 0 à 4 respectivement 1, 8, 47, 375 et 2 435 états et atteint son premier désaccord inférieur à 4 à la distance 5. Cette dernière assertion de longueur est limitée aux trajets de plafond 6. L’exemple ne décide pas la progression à partir de tout état.

## Génération indépendante du témoin

Les masques verticaux ont été fixés d’abord. Dans chaque couche, les bits des trois autres types ont été attribués en imposant les deux orientations sortantes sur chaque site A et les deux entrantes sur chaque site B, avec la liaison 0 fixée à 1. Les couches conservées n’avaient aucun cycle horizontal dirigé de longueur au plus huit caché. Des assemblages ont été testés sur les 903 supports. L’énumération des supports et la recherche des chemins utilisent seulement la définition du générateur et l’énoncé du cycle.
