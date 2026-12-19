# Couverture certifiée et frontière de la recherche

Sur les 256 liaisons de `reseau(4)`, le bit 1 signifie A → B et la liaison 0 porte ce bit. La référence P a les bits 1 sur tous les types 0 et 1. Le calcul vérifie une borne inférieure sur la taille de sa composante. Le verdict sur la connexité de toute la fibre reste ouvert.

## Comptage de l’union

Notons m le nombre de verticales A → B par interface. Les deux quotas de la couche donnent le même m aux quatre interfaces. Une colonne est uniforme si ses quatre flèches verticales ont toutes le même bit. Chacune des familles de ce tableau rejoint P dans le graphe complet des mouvements.

| Famille | Orientations | Dont toutes les colonnes sont uniformes |
|---|---:|---:|
| Toutes les colonnes uniformes, tous poids | 28 258 703 286 185 | 28 258 703 286 185 |
| Poids 1, positions quelconques | 171 202 884 643 363 | 102 675 549 375 |
| Poids 15, positions quelconques | 93 885 452 868 941 | 54 854 060 625 |

Les deux poids sont disjoints. Dans leurs intersections respectives avec la première ligne, la position minoritaire i est identique aux quatre interfaces. Pour chaque i, le produit des quatre nombres de mots horizontaux conformes compte ces états exactement une fois. On somme sur les seize valeurs de i en gardant la lecture de la couche 0. L’union contient **293 189 511 188 489** états étiquetés distincts. [Preuve et limites](../../05_PROOFS/DRAFTS/CYC-0056.md)

## Ce que les deux vérificateurs parcourent

Le premier énumère les mots horizontaux réalisables à masques de bord fixés avec la lecture historique. Les composantes de chaque couche sous mouvements horizontaux sont ensuite contractées. Le produit de quatre composantes représente un ensemble connexe de configurations complètes. Une transition entre produits exige des mots témoins sur lesquels le retournement est légal. On peut préparer ces témoins par des mouvements horizontaux puis exécuter le retournement. Les couches 1 et 3 partagent une table locale après comparaison de leurs liaisons et mouvements. Leurs choix de mots restent indépendants. Les détours qui relient les 270 composantes du sous-graphe uniforme dans le graphe complet sont vérifiés. [Calcul des colonnes](colonnes.md) · [Code C++17](colonnes.cpp)

Le second fixe les deux frontières extérieures d’une bande de deux couches, énumère toutes les classes horizontales conjointes, puis vérifie leur connexité quand la position du défaut de l’interface centrale peut changer. Pour le poids 15, la complémentation des bits transforme également la condition lue en bit 0. La preuve transporte la réponse de ce problème intermédiaire vers la lecture initiale. Les 2 048 instances de bandes conservent leurs coordonnées. [Calcul des secteurs 1 et 15](defaut.md) · [Vérificateur Python](defaut.py)

Depuis la racine, cette commande régénère les deux calculs, les intersections et la sortie complète avec Python 3 et un compilateur C++17.

```sh
python3 -B experiences/glace_connexite_huit.py | cmp - laboratoire/07_EXPERIMENTS/RESULTS/CYC-0056-fibre.json
```

[Programme de reproduction](../../../experiences/glace_connexite_huit.py) · [Certificat de comptage](../RESULTS/CYC-0056-fibre.json)

## Autres contrôles sur la fibre entière

L’énumération des cycles simples cachés donne 250 cycles de longueur six et 653 de longueur huit. Le choix du plus petit sommet comme origine et d’un sens de parcours enlève seulement les écritures répétées d’un même cycle. À chaque état, on vérifie le caractère dirigé dans les deux sens. Les 904 formules d’insatisfaisabilité du rapport B montrent que chaque état admet un mouvement et que tout mouvement peut être accompagné d’un autre à support disjoint. Leurs retournements forment un carré de quatre états. Les 128 pivots unitaires excluent un séparateur additif sur les bits. [Encodages, solveur et commandes](b.md)

Pour les invariants quadratiques binaires, les différences d’évaluations de polynômes sur des pas légaux ont rang 8 129 parmi 8 256 coefficients hors constante. Les 127 dimensions restantes sont engendrées par les identités de quota, constantes sur la fibre. Un échantillon de transitions fournit ici une borne par son **rang certifié**, sans supposer qu’il visite chaque composante. Enfin, un décagone caché se retourne dans une orientation donnée en exactement quatre mouvements courts, avec deux boules exhaustives disjointes pour exclure trois pas. [Vérificateur des rangs](c.md) · [Décagone et chemin](a.md)

## Obligation restante

Il reste à traiter tous les états où 2 ≤ m ≤ 14 et où les quatre masques verticaux ne sont pas tous égaux. Certains états de ce type peuvent apparaître dans les détours déjà utilisés. La preuve doit donner un chemin pour chacun ou deux états que sépare une propriété stable sous tous les mouvements.

Le test de bande qui permettait de fixer à volonté la position du défaut rencontre une obstruction réelle au poids 8. Entre les masques 0x3333 et 0xcccc, dans la couche 0, les huit sites A des colonnes x=2,3 requièrent seize liaisons horizontales à bit 1. Les sites B de ces deux colonnes en acceptent huit et seules quatre liaisons issues de ces A sortent des deux colonnes. Il manque donc au moins quatre places. Cette obstruction concerne deux masques voisins prescrits. Un chemin global peut modifier les deux masques.
