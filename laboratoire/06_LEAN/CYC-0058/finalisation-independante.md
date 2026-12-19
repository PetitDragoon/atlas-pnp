# CYC-0058 · Vérification indépendante de la contraction 11/16

Le 28 novembre 2026, le formaliseur de phase 7, distinct des trois explorateurs, a relu la proposition exploratoire et vérifié les deux facteurs de la règle corrigée dans un fichier Lean autonome. La déclaration principale est `Cyc58Final.selection_contracts`. Elle calcule les coefficients sur l’ensemble des survivants du préfixe et établit `16 D′ ≤ 11 D` sur le sous-ensemble des faux. Lorsque chaque faux est touché, `Cyc58Final.full_coverage_halves` établit `2 D′ ≤ D`. Ce second résultat s’applique en particulier lorsque la sélection prend les m clauses. [Énoncé figé](../../01_PROBLEM/cycle-0058/spec.md) · [Correction après contradiction](../../05_PROOFS/CRITICISM/CYC-0058-reponse.md) · [Source autonome](Final.lean)

## Des colonnes choisies au nombre de faux non touchés

Chaque affectation porte un booléen par colonne. Les listes conservent les occurrences distinctes qui partagent le même vecteur. Pour les P colonnes choisies, la preuve suppose que chaque faux survivant initial vérifie la densité entière `m ≤ P × poids`. À chaque étape, `MaxGain` demande que la colonne retenue maximise son nombre d’incidences parmi les m colonnes, sur les seuls faux encore intacts. Dans la règle du cycle, le résultat de la requête d’une extension vaut le nombre de vrais plus le nombre de faux restants après cette extension. Le minimiser maximise donc les incidences sur le résidu. Une colonne déjà choisie a zéro incidence sur ce résidu.

Le double comptage fournit `R ≤ P h` pour chaque gain h au résidu R. La filtration par les colonnes calcule la liste des gains, sa longueur, leur somme et le nombre final M de faux non touchés. Si P=1, la première étape touche tous les faux. Pour P=q+1 avec q>0, l’inégalité s’écrit `q R ≥ (q+1) R′`. Pour remonter k étapes, la preuve multiplie les quatre premiers termes du développement de `(1+1/q)^k` par `6q³`. La formule entière obtenue vérifie la récurrence requise et atteint au moins `16q³` quand k=P. Ainsi `8 M ≤ 3 D`. La preuve accepte D=0 et les gains nuls.

## Des comptes du suffixe au verdict

Le potentiel entier vaut le nombre d’affectations encore touchées par le suffixe, augmenté de deux fois le nombre d’affectations où le suffixe et la parité courante sont nuls. La somme des potentiels des deux enfants vaut deux fois celui du parent. Au premier bit, la parité initiale est nulle et fixer le coefficient à 1 fait décroître ce potentiel ou le conserve. Les bits suivants utilisent exactement les deux comptes du suffixe nul, avec choix de zéro en cas d’égalité. Les vrais survivants ont des valeurs nulles sur les colonnes choisies et conservent donc leur parité initiale. On déduit `2 D′ ≤ D+M` pour les coefficients effectivement construits.

`Cyc58Final.budget_bound` itère une contraction entière sur toute suite de préfixes la vérifiant. Si le nombre initial de faux est au plus 2ⁿ, le budget après j tours est le quotient entier de `2ⁿ × numʲ` par `denʲ`. Avec `score = solutions + faux`, `Cyc58Final.decide_from_budget` justifie les tests de score nul, de dépassement du budget et d’épuisement du budget.

## Portée et rejeu

La construction du préfixe initial, la traduction des contraintes des requêtes en polynômes cubiques, la réalisation du choix maximal par le compteur d’interpolation et son coût binaire relèvent de la preuve du cycle. Le fichier Lean vérifie la contraction sur les listes finies et la correction des tests arithmétiques de décision. La contribution exploratoire reste disponible dans son fichier d’origine. [Preuve du cycle](../../05_PROOFS/DRAFTS/CYC-0058.md) · [Contribution exploratoire](Selection.lean)

Depuis la racine, la commande suivante se termine avec le code 0, sans avertissement, sous Lean 4.24.0.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean laboratoire/06_LEAN/CYC-0058/Final.lean
```

Le source contrôlé porte l’empreinte SHA-256 `8a913c956c3ff375ddbd2f1ff6fb747f97b42d22bed57bcd824c339afcdeff76`. Les quatre inspections d’axiomes n’emploient que des axiomes standard de Lean, au plus `propext`, `Classical.choice` et `Quot.sound`.
