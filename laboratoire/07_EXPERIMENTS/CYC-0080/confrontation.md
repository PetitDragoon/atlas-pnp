# CYC-0080 · Confrontation des trois explorations

Rédigée par la direction après ouverture des trois rapports scellés. A a reçu l’énoncé et la littérature, B l’énoncé et la carte, C l’énoncé seul. Les trois sont des contextes Claude Opus 5.5 distincts : même famille de modèles, donc indépendance limitée.

## Ce que les trois trouvent

- **Le codage B est la construction de Cai, Fürer et Immerman.** A et B l’établissent, C le reconnaît.
- **Isomorphisme.** Pour G connexe, les structures de c et de c′ sont isomorphes exactement quand les sommes de charges ont la même parité. Les trois le prouvent par le même geste : échanger les deux valeurs le long d’un ensemble d’arêtes déplace la charge sur son bord.
- **Seuil.** Dans le codage B, le premier niveau qui sépare les jumeaux est tw(G), la largeur arborescente, et non tw(G) + 1.
- **Codages A et C.** 1-WL sépare : une couleur (A) ou la parité du nombre de littéraux négatifs d’une clause (C) nomme la charge localement.
- **Cercle sur les inconnues.** Il ne change rien : il est invariant par les échanges de valeurs.
- **Portée.** Le résultat exclut la logique du point fixe avec comptage ; l’élimination de Gauss décide ces systèmes ; rien sur NP.

## Mécanismes distincts pour le seuil

| Explorateur | Confusion quand tw(G) ≥ k + 1 | Séparation dès k = tw(G) |
|---|---|---|
| A | Le graphe d’incidence de B est la construction publiée appliquée à la subdivision de G, de même largeur ; lemme 4.4 de Neuen, dont les bijections préservent les blocs | Roberson (3.13, 3.14) et Neuen (5.1) sur la subdivision ; ajouter paires et sortes ne fait que raffiner |
| B | Stratégie directe dans le jeu à pions, par la fuite du voleur (prémisses : Seymour–Thomas, équivalence jeu–logique) | Comptage d’homomorphismes depuis la structure d’incidence de G (prémisse : Dvořák, Dell–Grohe–Rattan) ; preuve directe pour l’anneau |
| C | Calcul sur 18 graphes ; preuve que 1-WL confond dès que tous les degrés valent au moins 2 | Calcul ; preuve directe pour l’anneau (deux cycles de longueur 2m contre un cycle de longueur 4m) et esquisse pour l’arbre |

A et B s’accordent sur la valeur d’un pion posé sur un élément-valeur : un gendarme sur l’arête (au milieu), pas à une extrémité. Cela corrige la suggestion du bibliothécaire sans changer le décompte.

## Calculs croisés

Trois implantations écrites séparément. Premier niveau séparant dans le codage B :

| Graphe | tw | A | B | C |
|---|---:|---|---|---|
| arbres | 1 | 1 | 1 | 1 |
| anneaux (3 à 6 sommets), grille 2 × 2 | 2 | 2 | 2 | 2 |
| K4, K3,3 | 3 | 3 | 3 | 3 |
| grille 3 × 3 | 3 | 3 | 3 | 3 |
| Petersen | 4 | — | 3-WL confond | 3-WL confond |
| grille 4 × 4 | 4 | 2-WL confond | — | 2-WL confond |
| tore 3 × 3 | 5 | 2-WL confond | 2-WL confond | 2-WL confond |

Largeurs calculées : tore 3 × 3 = 5 et tore 4 × 4 = 6 (A, B et C), grilles 2 × 2 à 4 × 4 = 2, 3, 4 (A et B). Aucun désaccord entre les trois.

## Divergences et points à trancher par la démonstration

- **Le « cercle par les valeurs ».** B dit que 1-WL sépare la grille 3 × 3 quand un cercle passe par tous les éléments ; C dit que 1-WL confond toujours et que le niveau tombe à 2 ; A dit que 2-WL sépare. Ce ne sont pas les mêmes relations : B ordonne circulairement tous les éléments, A et C relient entre elles les valeurs de même étiquette. La démonstration doit définir chaque variante et donner son niveau.
- **Graphe non connexe.** A ne traite que la version sans paires ni sortes ; C donne la condition par composante ; à énoncer proprement ou à sortir de l’énoncé.
- **Prémisses citées, non relues par les explorateurs :** équivalence entre jeu à pions et logique à comptage pour des structures à plusieurs relations ; Seymour–Thomas ; comptage d’homomorphismes ; inclusion du point fixe avec comptage dans la logique infinitaire ; largeur L de la grille L × L ; largeur du tore pour L ≥ 5 (prépublication).
- **Empreintes.** A hache les signatures de 3-WL sur K3,3 et la grille 3 × 3 ; une collision ne peut que fusionner des classes, donc les séparations annoncées restent sûres.

## Ce que la démonstration doit retenir

1. Théorème principal par la voie de A (subdivision, puis théorèmes publiés), avec la voie de B comme contrôle indépendant.
2. Corollaires : arbre 1, anneau 2, grille L × L : L sous la prémisse de largeur, tores 3 × 3 et 4 × 4 par largeur calculée, tore général conditionnel.
3. Codages A et C, les variantes de cercle, la portée.
4. Chaque prémisse externe avec sa source, son numéro d’énoncé et la mention « lue » ou « non lue ».
