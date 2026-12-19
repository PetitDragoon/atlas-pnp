# CYC-0008 · Parité conditionnelle sur le plan sélectionné

Pour chaque n ≥ 3, le plan de CYC-0006 contient un nœud de bord n+1 dont la description exacte en CNF sur ce bord exige 2^(n−1) clauses de largeur n+1. La formule entière est satisfaisable. Sur les 18 instances calculées, changer l’ordre d’élimination permet au même moteur ternaire de terminer.

## Famille et géométrie

Le bloc contient les variables publiques x₁,…,xₙ,a et les privées p₂,…,pₙ. En posant p₁ = x₁, on encode pᵢ = pᵢ₋₁ ⊕ xᵢ par les quatre clauses ternaires qui interdisent chacune un triplet incorrect. Le bloc ajoute la porte de sortie a ∨ ¬pₙ. Il contient 4(n−1)+1 occurrences. À l’extérieur, on ajoute n+1 gardes et toutes les paires positives sur les 2n+2 variables publiques ou gardes. L’instance compte m = 4(n−1)+1+(2n+2)(2n+1)/2 clauses et 3n+1 variables. Le modèle global prend a, les xᵢ et les gardes vrais, et pᵢ vrai si et seulement si i est impair.

Le graphe induit par les privées est un chemin. Aussi longtemps que le plan de degré minimum n’a éliminé que des privées, le remplissage ne relie aucune privée à un garde. Parmi les 2n variables du bloc, une privée a donc au plus 2n−1 voisines. La clique extérieure garantit au moins 2n+1 voisines pour chacun de ses sommets. Ainsi toutes les privées passent en premier, quelle que soit la numérotation. La largeur induite est exactement 2n+1, atteinte au premier sommet de la clique. Si la largeur dépasse le seuil, la clique entière forme un cœur au-dessus du seuil. Dans le graphe initial chaque privée a degré au plus quatre, inférieur au seuil. La procédure de CYC-0006 conserve donc l’ordre de degré minimum dans les deux branches possibles.

Chaque feuille du bloc contient une privée. Après l’élimination d’un ensemble strict de privées, chaque composante connexe éliminée fournit un sous-arbre dont la portée résiduelle inclut les privées voisines encore présentes. Cela se voit en réunissant au bucket de chaque pivot tous les sous-arbres adjacents et en retirant le seul pivot de la portée. Grâce à la connexité du chemin, une composante peut cesser d’avoir une voisine privée seulement lorsque le chemin entier a disparu. Les feuilles de la clique attendent dans des buckets extérieurs. Il existe donc, à la dernière privée, un nœud constitué de toutes les feuilles du bloc seul. Les variables communes aux feuilles de ce nœud et à son complément sont exactement x₁,…,xₙ,a. Cet argument couvre toute permutation de clauses et tout renommage bijectif. Les indices des nœuds et le départage entre privées peuvent changer.

## Support exact et borne

Pour une clé (x,a), les équations déterminent toutes les privées de manière unique. La clé est admise si a=1 ou si la parité des xᵢ est paire. Sur les 2^(n+1) clés, 3·2^(n−1) sont admises. Les clés interdites ont a=0 et une parité impaire. Changer une seule coordonnée d’une clé interdite produit une clé admise, y compris lorsqu’on change a.

Toute clause valide pour le support et fausse sur une clé interdite doit donc mentionner chacune des n+1 coordonnées. Si elle en omettait une, elle resterait fausse sur la voisine admise obtenue en la changeant. Une clause non tautologique de largeur n+1 ainsi normalisée exclut une seule clé. Il faut au moins 2^(n−1) clauses, et interdire chaque clé séparément atteint exactement ce nombre. La borne vaut même sans plafond de largeur en l’absence de variables auxiliaires. Elle dépend du format. Un diagramme de décision binaire ordonné teste a d’abord, puis suit la parité des bits lus dans l’ordre des xᵢ avec au plus deux états par couche, soit au plus 2n nœuds de décision.

## Campagne reproductible

Exécution depuis la racine du projet, sans dépendance additionnelle.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0008/adversaire.py
```

Le script transmet les seules clauses à `regle.selectionner`. Après la sélection, il repère le bloc par comptage de ses feuilles, redescend jusqu’à chacune d’elles, puis recalcule le bord en relisant toutes les occurrences intérieures et extérieures. Il appelle `fusion.calculer` avec ce plan, prend le premier refus effectivement renvoyé, recalcule sa résolvante signée et vérifie par DPLL que la falsifier rend les feuilles du refus incompatibles. Il teste aussi, sur chaque clé des coordonnées de la résolvante, l’équivalence entre celle-ci et la projection existentielle de la paire de clauses du refus.

La présentation I conserve l’ordre et les noms du générateur. La présentation R renomme toutes les variables avec la graine 8000+n, mélange les occurrences avec la graine 202608+n et inverse l’ordre des littéraux. Un troisième contrôle permute les occurrences et inverse les littéraux en gardant les identifiants de I. Il retrouve littéralement le même arbre, une fois les indices des feuilles remplacés par leurs clauses canoniques. Les indices ci-dessous sont en postordre, à partir de zéro.

| n | Clauses | Largeur / seuil | Taille du bord | Nœud du bloc I / R | Premier refus I / R | Feuilles au refus I / R |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 37 | 7 / 27 | 4 | 55 / 55 | 55 / 55 | 9 / 9 |
| 4 | 58 | 9 / 27 | 5 | 89 / 89 | 88 / 86 | 8 / 9 |
| 5 | 83 | 11 / 30 | 6 | 131 / 131 | 113 / 127 | 8 / 8 |
| 6 | 112 | 13 / 30 | 7 | 181 / 181 | 155 / 157 | 8 / 9 |
| 7 | 145 | 15 / 33 | 8 | 239 / 214 | 207 / 180 | 9 / 8 |
| 8 | 182 | 17 / 33 | 9 | 303 / 303 | 270 / 270 | 8 / 8 |
| 16 | 622 | 33 / 39 | 17 | 1101 / 1042 | 1004 / 943 | 8 / 9 |
| 32 | 2270 | 65 / 45 | 33 | 4203 / 4203 | 3978 / 3974 | 8 / 8 |
| 64 | 8638 | 129 / 51 | 65 | 16489 / 16240 | 16008 / 15755 | 8 / 8 |

À n=3, le refus intervient au bloc entier. À partir de n=4, chacune des tailles mesurées s’arrête sur un sous-bloc strict. Par exemple, pour n=4 en présentation I, le pivot 6 donne les parents (−7,3,6) et (−6,−2,−1), puis la résolvante (−7,−2,−1,3) au nœud 88. Les huit feuilles de ce nœud sont incompatibles avec l’affectation qui met les variables 7, 2, 1 à vrai et la variable 3 à faux. Au nœud 89 du bloc, la borne sémantique est déjà de huit clauses de largeur cinq. Aucune CNF du bloc n’a été fournie par le moteur après son arrêt.

Pour les six tailles de 3 à 8 et les deux présentations, un oracle DPLL extérieur au moteur contrôle chacune des 2016 clés cumulées directement sur les feuilles du bloc avec la clé fixée. Il accepte 1512 clés et en rejette 504. Pour chaque taille, un second calcul sans plafond élimine successivement les pᵢ sur le bloc seul et compare l’ensemble obtenu aux clauses interdisant individuellement les clés rejetées. À n=8, il obtient exactement 128 clauses de largeur 9 dans chaque présentation. Les tailles 16, 32 et 64 servent aux contrôles de l’arbre, du refus, du modèle global et du second arbre. Leur CNF exponentielle est déduite de la preuve.

## Portée du changement d’arbre

Le script construit aussi un arbre avec `choix.planifier_ordre` en passant a, pₙ,…,p₂, puis les gardes et les xᵢ. Cet ordre motivé par la construction sert de comparaison. Le pivot a apparaît seulement positivement, donc son élimination décharge toutes les clauses qui le contiennent, y compris la porte de sortie. La sortie de chaque XOR peut ensuite être oubliée en remontant la chaîne. Pour toute paire d’entrées, les quatre clauses autorisent exactement une sortie et leur projection est vraie. Il reste les clauses positives de la clique. Sur les dix-huit plans construits de cette manière, `fusion.calculer` termine avec le statut `vrai` à la racine. L’obstruction concerne donc la coupe réelle de la règle CYC-0006 et la CNF sans auxiliaire sur son bord. Elle ne donne aucune borne pour tous les arbres, pour tous les formats ou pour la complexité de SAT.
