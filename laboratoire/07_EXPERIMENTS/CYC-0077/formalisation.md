# Contrôle indépendant de la boule de Hamming de rayon strict 24

Le 29 novembre 2026, sur le réseau étiqueté de période six avec la liaison 0 fixée de A vers B, **chacun des 342 074 états à distance de Hamming strictement inférieure à 24 de P rejoint P en au plus cinq mouvements**. Chaque mouvement retourne un cycle simple caché dirigé dans l’état courant et de longueur au plus douze. La distance à P n’augmente jamais pendant ces trajets. La borne cinq porte sur les trajets construits. Leur optimalité n’a pas été testée. [Énoncé du cycle](../../01_PROBLEM/cycle-0077/spec.md) · [Vérificateur Python](verifier_rayon.py)

## Couverture des états

Soit D le support des différences entre une orientation admissible F et P. Orientons les arêtes de D dans le sens qu’elles ont dans P. Le degré sortant de chaque site est deux dans les deux orientations. Le nombre d’arêtes sortantes de P que F retourne y est donc égal au nombre d’arêtes entrantes de P que F retourne. Chaque sommet a ainsi autant d’entrées que de sorties dans D. La liaison 0 est absente de D.

Un graphe orienté fini équilibré se décompose en circuits simples disjoints par les arêtes. En suivant des arcs, on trouve un premier sommet répété qui délimite un circuit simple. Le retirer conserve l’équilibre et diminue le nombre d’arêtes. Réciproquement, retourner dans P les arcs d’un circuit dirigé caché conserve les quotas et la lecture. Différents supports donnent différents états.

Le vérificateur énumère tous les circuits simples dirigés de P de longueur au plus 23. Pour chaque site s, des distances orientées de retour à s sont calculées dans le sous-graphe des sites d’étiquette au moins s, après suppression de l’arête 0. Un parcours en profondeur depuis s exclut les sommets répétés et les préfixes qui ne pourraient revenir avant le plafond, même par le plus court retour. Chaque circuit est visité depuis son unique sommet minimal, quelle que soit la classe bipartie du sommet. Le contrôle détecte les supports en double. Une seconde énumération, par le catalogue non orienté de CYC-0075, teste la direction dans P de chacun des 55 857 supports cachés de longueur au plus douze. Elle retrouve exactement le même ensemble de 781 circuits. [Catalogue de CYC-0075](../CYC-0075/mobilite.py)

| Distance à P | Nombre d’états | Décomposition de D |
|---:|---:|---|
| 0 | 1 | Support vide |
| 12 | 781 | Un circuit |
| 16 | 22 260 | Un circuit |
| 20 | 319 032 | Un circuit |

Comme la longueur minimale est douze, une décomposition de D en au moins deux circuits exige au moins vingt-quatre arêtes. Le tableau couvre donc tous les états de la boule. L’exhaustivité porte sur les orientations complètes et étiquetées, sans quotient par symétrie.

## Vérification des trajets

Un circuit de douze peut être effacé en un mouvement. Pour un circuit plus long, le programme remplace un segment orienté de P par un court chemin orienté de P entre les mêmes sites. Le nouveau chemin est disjoint par les arêtes du circuit initial. Le programme rejette tout support d’arrivée absent des familles précédemment certifiées.

La légalité est contrôlée à partir des arcs étiquetés, indépendamment du générateur de remplacements. Le vérificateur prend la différence symétrique des deux supports, rejette toute présence de la liaison 0 et impose le plafond douze. Il reconstruit le sens de chaque arc dans l’orientation de départ en inversant exactement les arcs de D. Il exige une sortie unique à chaque site du support, puis suit les sorties jusqu’au premier retour au départ. Ce retour doit survenir après la traversée de toutes les arêtes. Une union de cycles, un parcours à sommet répété ou un retournement interdit sont ainsi rejetés.

| Poids initial | Descente immédiate certifiée | Avec un premier échange à poids égal | Longueur maximale du trajet obtenu |
|---:|---:|---:|---:|
| 12 | 781 | 0 | 1 |
| 16 | 14 840 | 7 420 | 3 |
| 20 | 292 428 | 26 604 | 5 |

Le calcul cherche d’abord un prédécesseur de poids strictement inférieur, puis donne aux cas restants un prédécesseur de même poids appartenant à la première passe. L’enregistrement d’un état nouveau se fait après la passe entière. L’induction sur les passes exclut ainsi les raisonnements circulaires. La recherche porte sur des remplacements de segments. Les nombres de la deuxième colonne comptent les descentes effectivement certifiées par ce procédé.

## Extension à des différences plus grandes

Supposons que D admette une décomposition en r circuits de longueur douze et au plus un autre circuit, de longueur seize ou vingt. Les supports des circuits de la décomposition sont disjoints par les arêtes et peuvent se rencontrer aux sites. Dans F, chacun est dirigé en sens inverse de son sens dans P. On peut effacer successivement les r circuits courts, puisque les arêtes des circuits restants conservent leur orientation. Il reste P ou un état du tableau. On obtient ainsi un trajet non croissant d’au plus r + 5 mouvements. En particulier, à distance 24, toute différence décomposable en deux circuits de douze rejoint P en deux mouvements.

## Un détour forcé dès la distance 24

Partons de A(0,0,0) dans P. Dans chaque couche paire, suivons l’arête de type 1 vers B puis celle de type 3 vers le A de la couche suivante. Dans chaque couche impaire, utilisons les types 0 puis 3. Sur le réseau déroulé, douze paires de pas donnent le déplacement (−6,0,12). Après les six premières paires le décalage horizontal est de trois cellules. Sur le tore de période six, les vingt-quatre arêtes forment donc un seul circuit simple. Le vérificateur relit directement son support étiqueté `HELICE`, sa direction dans P et l’absence de l’arête 0.

Soit H l’état obtenu en retournant ce circuit dans P. Le même test de direction, appliqué aux 55 857 supports courts dans H, donne exactement 893 premiers mouvements légaux. Parmi eux, 70 aboutissent au poids 28, 164 au poids 32 et 659 au poids 36. Ainsi, 23 est le plus grand rayon entier centré en P dont **tous** les états admettent un trajet à distance non croissante jusqu’à P. Pour la question de connexité entière, H impose de prendre en compte les détours à distance croissante.

H et P appartiennent à la même composante. Un trajet explicite de **dix mouvements** donne les poids successifs **24, 28, 32, 36, 24, 36, 32, 28, 16, 12, 0**. Les dix supports étiquetés sont figés dans `TRAJET`. Le contrôle reconstruit chaque cycle dans son état de départ et vérifie l’égalité à P au terme du trajet. [Rejeu du trajet](verifier_detour.py)

Le même programme explore toute la composante de H dans le sous-graphe induit par les poids au plus 28. Pour chaque support simple du catalogue, il reconstitue les deux motifs d’écart qui le rendent dirigé et contrôle leur direction. Un motif est actif si l’intersection de l’écart courant avec le support lui est égale. L’exploration conserve tous les voisins de poids au plus 28. Elle atteint exactement 18 états de poids 24 et 9 030 états de poids 28.

Tous les poids sont multiples de quatre. Dans un circuit orienté de P, les pas A vers B des types 0 et 1 conservent y et k. Un pas B vers A de type 3 ajoute un à k, tandis qu’un pas B vers A de type 2 modifie y de plus ou moins un. La fermeture modulo six force donc un nombre pair de pas de chacun des deux types 2 et 3. Leur somme est la demi-longueur du circuit. La décomposition de D transporte cette divisibilité à tout état. En conséquence, le plus petit poids maximal sur un trajet de H vers P appartient à **{32, 36}**. Le témoin certifie un détour et laisse ouverte la connexité de la fibre entière.

## Reproduction et portée

Exécuter depuis la racine du projet, avec Python sans optimisation.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/verifier_rayon.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/verifier_detour.py
```

Le contrôle s’est terminé avec le code de sortie 0, 342 074 états certifiés, cinq mouvements au maximum dans la boule ouverte et 893 premiers mouvements pour H. Empreinte SHA-256 du vérificateur au moment du contrôle `5d28b8c324ef7f12909cadcb19fe1a926c8d28e6448b47281d81003e11935e80`. Empreinte de l’énoncé `62bb61e08d2bd4ba07ee657a060605278cb035311d840b47aed8126af782591a`. La preuve de couverture utilise la décomposition en circuits et l’énumération finie exécutée par Python. Aucune vérification Lean de l’énoncé global n’a été réalisée.

Empreinte SHA-256 du second vérificateur, qui contrôle la composante au plafond 28 et les dix mouvements du trajet, `f8bb5387734cc8a344f64b51050ce9de926ce9e99d2c54ad235cf16e546476c1`.
