# CYC-0058 · Contraction d’une ligne obtenue par comparaison de deux comptes

Contrôle indépendant du 28 novembre 2026. Pour un préfixe arbitraire, le théorème `Cyc58.selection_contracts` établit `4F′ ≤ 3F`, où `F` est le nombre de faux survivants avant la nouvelle ligne et `F′` leur nombre après. Il utilise la liste de coefficients calculée par `beginBits`. Son premier bit vaut un. Pour chaque bit suivant, l’algorithme compare les deux comptes sur la fibre de suffixe nul et choisit zéro en cas d’égalité. [Énoncé du cycle](../../01_PROBLEM/cycle-0058/spec.md) · [Preuve Lean](Selection.lean)

## Couverture des faux survivants

Une affectation est un élément d’un type arbitraire. Chaque colonne est une fonction booléenne de ce type. Les sommes sur des listes finies préservent la multiplicité des affectations donnant le même vecteur de violations. Dans `Cyc58.greedy_step`, la liste des lignes contient les faux survivants encore découverts et la liste des colonnes contient les `m>0` indices. Si chaque ligne a au moins `m/P` violations et que la colonne choisie maximise le nombre de lignes touchées, le double comptage des incidences donne `R ≤ P h`, où `R` est le résidu avant le choix et `h` le gain de cette colonne. La densité s’écrit sous sa forme entière `m ≤ P·poids`.

`CoverageTrace P U hits` demande cette inégalité à chaque étape, la taille du résidu étant la somme des gains restant à faire et du résidu final `U`. Pour chacune des `P>0` étapes on a en particulier `U ≤ P h`. En sommant puis en divisant par `P`, `Cyc58.half_covered` déduit `U ≤ Σ hits`. Les cas `U=0`, les derniers gains nuls et les choix répétés sont admis.

## Choix des bits sur le préfixe courant

La liste `rows` comprend ici tous les survivants du préfixe, solutions comprises. Le potentiel entier additionne pour chaque affectation une contribution de 1 si une colonne libre reste violée. Sur le suffixe entièrement nul, il ajoute 2 si la parité fixée vaut zéro et 0 sinon. `Cyc58.potential_decomposition` écrit ce potentiel comme le nombre de lignes ayant un suffixe non nul, augmenté de deux fois le compte de la fibre de suffixe et de parité nuls. Le premier terme est commun aux deux valeurs du prochain bit. `Cyc58.potential_split` établit que les potentiels des deux fils somment à deux fois celui du père.

Au départ, la parité déjà fixée est identiquement nulle. Sur la fibre du suffixe nul, fixer le premier bit à un garde un sous-ensemble des affectations que garderait la valeur zéro. `Cyc58.first_fixed_le` et `Cyc58.first_potential_le` justifient le choix direct, y compris en cas d’égalité. Aux étapes restantes, `Cyc58.chosen_potential_le` et `Cyc58.final_potential_le` prouvent d’abord la décroissance locale, puis celle de toute la suite. `Cyc58.beginBits_length` vérifie que la liste publiée comporte un bit par colonne.

`Cyc58.score_bound` donne `2 score ≤ N + Z`, où `N` compte les survivants du préfixe et `Z` ceux dont toutes les colonnes choisies valent zéro. Le score compte explicitement les affectations de parité finale nulle pour les bits calculés. Les trois identités de comptabilité posées par le théorème final sont `N=C+Σ hits+U`, `Z=C+U` et `score=C+F′`. La borne de couverture fournit alors `4F′ ≤ 3(Σ hits+U)`. Le nombre de solutions `C` figure dans ces identités de preuve. Les fonctions de choix des bits prennent uniquement les lignes et les colonnes comme arguments.

## Correspondance et portée

Le double comptage vérifie un choix de colonne satisfaisant la propriété de maximum. La preuve de contraction reçoit les gains de ces choix, avec les identités entre les résidus et les ensembles comptés. Le calcul d’un maximum à partir du texte des clauses, la certification des gains par les requêtes du manuscrit, les degrés, le coût binaire et la boucle de décision complète relèvent de la démonstration du cycle et de son audit. Dans ce noyau Lean, les comptes de fibres ont pour sémantique une somme sur une liste. L’application à chaque préfixe provient de la quantification sur toutes les listes de survivants vérifiant les hypothèses. La vérification porte sur un noyau du résultat local de niveau 3.

## Rejeu

Depuis la racine du projet, exécuter la commande suivante.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean laboratoire/06_LEAN/CYC-0058/Selection.lean
```

Lean 4.24.0 natif ARM64, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, termine avec le code 0 et sans avertissement. Les treize inspections d’axiomes donnent au plus `propext` et `Quot.sound`. La déclaration à transmettre à `controler-lean` est `Cyc58.selection_contracts`. Le SHA-256 du source est `e23ba3d544af50b5424d44336a6dc2422bd3e7ccfb33f9683153497d58e3c29e`.
