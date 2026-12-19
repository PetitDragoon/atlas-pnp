# CYC-0010 · Expériences sur la bascule avant projection

Le nœud de référence est celui dont les feuilles calculent la parité de CYC-0008. Le sélecteur reçoit la liste brute des clauses. L’oracle identifie ensuite le nœud par ses occurrences et recompte le bord des deux côtés. Le compilateur reçoit uniquement les clauses, le plan, sa géométrie et le numéro de nœud. Il lit les feuilles de ce nœud avant de construire les supports des enfants. Un deuxième contrôle interroge tous les nœuds sans en désigner un d’après les étiquettes. [Moteur](moteur.py) · [Règle gelée](../../01_PROBLEM/cycle-0010/regle.md)

## Parité gardée

Les deux présentations, initiale et renommée avec permutation des occurrences et inversion de l’ordre des littéraux, donnent les mêmes mesures de travail ci-dessous. Le nombre d’additions de lignes sur ces entrées ne mesure ni leurs longueurs binaires ni le coût total de sélection. Aux tailles 3 à 8, DPLL sur les clauses d’origine contrôle exhaustivement chaque mot du bord pour chaque présentation, soit 2 016 mots. À toute taille testée, le programme vérifie exactement les noms et le second membre de chacune des deux équations de sortie ainsi que le verdict de la racine, demandée séparément. [Programme](parite_gardee.py) · [18 relevés](parite_gardee.json)

| Données | Clauses d’entrée | Occurrences lues au bloc | Paquets XOR | Additions de lignes | Paires de résolution | Sortie du bloc |
|---:|---:|---:|---:|---:|---:|---|
| 3 | 37 | 9 | 2 | 2 | 0 | 2 branches |
| 8 | 182 | 29 | 7 | 7 | 0 | 2 branches |
| 16 | 622 | 61 | 15 | 15 | 0 | 2 branches |
| 32 | 2 270 | 125 | 31 | 31 | 0 | 2 branches |
| 64 | 8 638 | 253 | 63 | 63 | 0 | 2 branches |

À huit données, 384 des 512 mots sont acceptés. En présentation initiale, l’ancien calcul s’arrête au nœud 270 avant le bloc 303. La nouvelle requête pour 303 construit directement une équation pour la garde et une autre pour la parité, en alternative. À 64 données, l’ancienne CNF du bord nécessite exactement 2⁶³ clauses par la preuve de CYC-0008. La nouvelle requête porte sur un bloc de 253 feuilles au sein de 8 638 clauses. L’évaluation directe de la racine rend SAT dans les 18 cas. [Borne de CYC-0008](../CYC-0008/adversaire.md)

## Autres contrôles du compilateur

Le parcours automatique des arbres complets pour n=3,4,5 demande 353 supports, dont 313 rendus par le calcul affine et 40 refus. Parmi les succès, les 311 bords d’au plus huit variables ont été comparés à DPLL sur 3 775 mots. Un ancêtre peut réussir par lecture anticipée alors qu’une requête isolée sur un descendant refuse. Il n’y a donc aucune hypothèse cachée exigeant le succès de tous les intermédiaires.

Les 256 tables de vérité ternaires ont été testées sur les huit choix de coordonnées visibles, avec des noms non contigus. Les 2 048 projections ont accepté ou rejeté les 6 912 mots conformément à DPLL. Une série supplémentaire de 240 formules signées, avec répétitions, tautologies et clauses vides possibles, donne 114 sorties affines, 47 sorties CNF et 79 refus. Les 2 536 mots des sorties exactes concordent avec l’oracle. [Contrôles inclus dans la campagne](parite_gardee.py)

## Parité masquée et limite de la reconnaissance complète

La seconde campagne teste un recodage par deux variables privées fraîches par clause ternaire, puis une condensation locale découverte par les occurrences. Elle enregistre le refus de la règle gelée, la conservation du support et le succès de la condensation séparément. [3-CNF masquée et réparation](masquage.md) · [Relevés](masquage.json)

Sur les 14 présentations de cette famille, le détecteur ne trouve aucun paquet au nœud ciblé. La condensation retrouve les deux branches dans les 14 cas. Un dernier test attaque la condensation elle-même. On remplace le second sélecteur du gadget par une copie dans deux de ses quatre occurrences et l’on impose l’égalité des deux copies par deux clauses. Le support du bloc est préservé. Le détecteur retrouve toutes les égalités entre copies, mais la condensation retrouve zéro paire d’occurrences jumelles. Les huit présentations de tailles 3, 4, 8, 16 aboutissent à un refus. À 16 données, le bloc a 361 feuilles et 60 égalités sont reconnues. Pour les tailles 3 et 4 les deux présentations totalisent 96 mots de bord vérifiés par DPLL sur les clauses brutes. [Programme et vérifications du second masque](ports_copies.py)

Un troisième contrôle transforme 256 instances sources constituées de sous-ensembles des huit clauses signées sur trois variables. Dans chaque cas il retrouve le nœud réel au bord de deux noms, contrôle les quatre clés sous ce nœud et vérifie la satisfaisabilité de la formule entière. Une des sources produit l’égalité, les 255 autres le cube entier. La difficulté pour les instances de taille arbitraire résulte de la réduction démontrée dans le manuscrit. [Réduction et contrôle de 1 024 clés](egalite.py) · [Démonstration](../../05_PROOFS/DRAFTS/CYC-0010.md)

## Reproduire depuis la racine du projet

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0010/parite_gardee.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0010/masquage.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0010/ports_copies.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0010/egalite.py
```
