# Exploration C de CYC-0070 — propagation sur les masques

## Lemme du pivot

Pour une paire échangée {a,b} ne contenant pas 0, choisir le masque U qui contient a, puis V = U XOR ((1<<a) | (1<<b)). Les quatre interfaces valent U ou V. Une forme s code par un bit 1 les positions portant V. Douze formes ont exactement deux jonctions. Elles décrivent les deux affectations des masques pour chacune des six paires de jonctions. La valeur commune de la colonne 0 fournit deux branches indépendantes. Dans chaque branche, treize autres colonnes communes sont libres. Il y a 8 192 masques U tous poids confondus et 1 716 au poids huit pour une forme fixée.

Soit c une colonne commune différente de 0. L’octogone droit de c peut être retourné exactement lorsque, dans chacune des quatre couches, le bit de l’arête interne horizontale de c diffère du bit vertical de c. À chaque site du support, les deux liaisons se suivent alors dans le sens courant. Les huit liaisons sont cachées, les huit sommets distincts. Les quatre verticales et les quatre arêtes internes sont inversées. Le programme contrôle le support dans le catalogue.

Pour une classe horizontale H à bords fixés, former E(H), ensemble des c pour lesquels au moins un mot de H satisfait ce test. Pour un produit (H₀,H₁,H₂,H₃), l’intersection des quatre E(Hₖ) est exactement l’ensemble de ses pivots disponibles après préparation. Pour un c donné, on atteint un témoin dans chaque couche séparément par les mouvements horizontaux de sa classe. Les changements de couche commutent. Le témoin peut dépendre de c.

Un masque U est certifié pour une forme dès que, pour chaque produit de classes réalisable, au moins un de ses pivots mène à un masque déjà certifié pour cette même forme et cette branche. On commence par le poids 1 si la colonne 0 vaut 0, le poids 15 si elle vaut 1. Ils rejoignent P selon le théorème d’ancrage réemployé par CYC-0064. L’induction sur l’ordre d’entrée dans la file garantit un raccord de chaque orientation. Les classes de destination peuvent être quelconques puisque le masque voisin a été certifié intégralement. Les ensembles de pivots minimaux pour l’inclusion suffisent au test. Une famille vide représente une fibre sans orientation. Un membre vide représente un produit habité sans pivot.

La première passe prend un pivot commun à toutes les classes des huit types de couches observées ou ordinaires, et aux quatre combinaisons de bords U et V. La seconde autorise un pivot dépendant du produit et de la forme aux masques résiduels. Pour ce calcul local seulement, la couche 2 ordinaire de parité paire se ramène à la couche 1 ordinaire de parité impaire en échangeant A et B à coordonnées fixes et en renversant simultanément les flèches horizontales. Cela échange les deux bords, conserve les bits des arêtes internes et transporte les cycles horizontaux. La couche 0 est toujours traitée avec son observation.

## Classes résiduelles

Pour les seuls masques encore en attente, construire les produits de classes pour les seize formes. Les deux formes constantes sont des ancres. Une classe qui autorise un pivot vers un masque intégralement certifié pour sa forme est aussi ancrée. Inscrire les mouvements du catalogue qui modifient certaines interfaces de la paire {a,b} et laissent les autres intactes. Chaque transition sélectionne le même support dans ses quatre couches et demande que les mots avant et après le XOR soient valides. Sur un cycle simple, la conservation des quotas impose une entrante et une sortante à chaque sommet du support.

Si cela ne suffit pas, autoriser deux inversions sur une même interface k. Les deux supports cachés échangent la même paire de verticales, éventuellement différente de {a,b}. Le premier quitte les masques initiaux, puis des mouvements horizontaux préparent le retour. Le second retrouve les quatre masques initiaux et peut arriver dans un autre produit. Les transitions vers et depuis la classe intermédiaire sont calculées dans les deux couches incidentes. Le choix d’un même support dans les deux couches vaut séparément pour l’aller et pour le retour. Les deux autres couches restent au représentant courant. Les arêtes ainsi ajoutées au graphe des produits représentent des chemins relevables depuis tout représentant.

## Transports de la lecture

Deux involutions du réseau étiqueté sont disponibles. La première échange x et y à tout site. La seconde envoie (x,y,k) sur (−x,−y,−k), échange A et B et inverse simultanément toutes les flèches. Dans le second cas, les types horizontaux 1 et 2 ont la bonne incidence car la parité de k est conservée. Une verticale de l’interface k se retrouve à l’interface 1−k. La jonction j se retrouve donc à −j. Le bit d’orientation A vers B est transporté à l’identique. Les deux transformations fixent la liaison 0, son bit lu, les poids, le caractère caché, la simplicité et la longueur des cycles. Les ensembles d’ancrage sont stables, ce qui suffit à transporter la conclusion de raccord. Toutes les coordonnées sont modulo quatre.

La vérification sur les 256 liaisons et sur les 720 profils donne 210 orbites sous le groupe ainsi engendré, dont 180 pour les 630 profils où 0 est commune et 30 pour les 90 autres. Leurs tailles 1, 2 et 4 apparaissent respectivement 8, 48 et 154 fois. Aucune maximalité du groupe n’est requise.

## Résultats contrôlés

- Pour {1,2}, la passe commune laisse 3 masques au poids huit pour chaque valeur de la colonne 0. Après la passe dépendant de la forme, les seules exceptions au poids huit sont U = 0x639a dans les formes 7, 11, 13 et 14 pour le bit 0, et U = 0x9c63 dans les formes 1, 2, 4 et 8 pour le bit 1. Les mouvements restant dans les seize formes et les classes déjà ancrées couvrent toutes leurs orientations. Le masque intermédiaire 0xc63b de poids neuf est également couvert. Les six paires de jonctions pour chacune des paires de colonnes {1,2}, {2,3}, {4,8}, {8,12} sont donc établies.
- Pour {1,11}, la première passe laisse 4 et 7 masques au poids huit selon le bit commun en colonne 0. Les calculs par forme et les changements d’une interface suivis du retour laissent zéro classe non raccordée aux treize couples (masque, forme) qui exigeaient la réparation, y compris un masque intermédiaire de poids quatre. Les six paires de jonctions sont couvertes pour chacune des paires de colonnes {1,11}, {3,9}, {6,12}, {4,14}.

Cette exploration indépendante établit 48 profils sur 720 par les deux calculs et leurs transports. Son domaine restant contient exactement les six paires de jonctions associées aux 112 paires de colonnes autres que les huit énumérées ci-dessus. Les règles locales constituent une méthode de certification suffisante. Son échec en un point ne produirait aucun séparateur sous tous les mouvements. Aucune conclusion relative à P contre NP ne suit de ce calcul sur le réseau fini.

Depuis la racine du dépôt, exécuter les trois commandes suivantes.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/c_symetries.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/c_reproduire.py 1 2
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/c_reproduire.py 1 11
```

Les sorties de calcul sont conservées dans [c_pivots.txt](c_pivots.txt) et [c_pivots_1_11.txt](c_pivots_1_11.txt). Le pilote contrôle l’empreinte du noyau CYC-0056 avant compilation et fournit les liaisons issues de reseau(4). La sortie de la première paire a été produite avant l’ajout du dernier recours à deux inversions, qui s’arrête aussitôt lorsque toutes les classes d’une forme sont déjà ancrées.
