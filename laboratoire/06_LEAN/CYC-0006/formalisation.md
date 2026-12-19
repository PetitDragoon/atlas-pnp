# Prolongement des affectations publiques de la 3-CNF de parité

Le 27 novembre 2026, Lean 4.24.0 a vérifié que, dans la famille à une variable privée par paire, toute affectation publique possède un unique prolongement privé satisfaisant la formule entière. Si l'on conserve seulement certaines clauses, toute affectation de n'importe quelle partie des variables publiques se prolonge en un modèle des clauses conservées. [Source Lean](Extension.lean)

## Correspondance avec les clauses

Les trois positions d'une clause sont, dans l'ordre, les publiques \(x_i,x_j\) puis la privée \(y_e\). Un signe positif est codé par `true`. Le tableau donne l'unique triplet qui falsifie chaque clause, avec 0 pour faux et 1 pour vrai.

| Clause | Triplet exclu |
|---|---|
| \(x_i \lor x_j \lor \neg y_e\) | 001 |
| \(x_i \lor \neg x_j \lor y_e\) | 010 |
| \(\neg x_i \lor x_j \lor y_e\) | 100 |
| \(\neg x_i \lor \neg x_j \lor \neg y_e\) | 111 |

Le théorème `quatre_clauses` examine les huit triplets booléens. La conjonction des quatre clauses est vraie exactement lorsque \(y_e=x_i\mathbin{\mathrm{xor}}x_j\).

## Étendue du prolongement

`prolongement_unique` quantifie sur un type d'indices publics \(I\), un type d'indices privés \(E\), une application d'extrémités \(E\to I\times I\) et toute affectation \(x:I\to\mathrm{Bool}\). L'indice \(e\) désigne sa propre variable privée, et chaque équation fixe sa valeur. La clique du cycle s'obtient en prenant les couples \(i<j\) pour \(E\).

Dans `prolongement_sous_formule`, un prédicat arbitraire indique, pour chaque paire et chacune de ses quatre clauses, si la clause figure dans le sous-arbre. Le même prolongement canonique satisfait tous les choix de ce prédicat. Le théorème `projection_publique` part d'une affectation publique partielle. Il donne la valeur 0 aux publiques libres, calcule les privées par xor et prouve l'accord avec tous les bits imposés. L'unicité porte sur la formule entière après fixation de toutes les publiques. Une sous-formule vide, par exemple, peut laisser des privées libres.

Cette formalisation établit la projection pleine sur toute partie des publiques, y compris la partie vide. La taille des frontières d'un arbre, le nombre de lignes produites par un format concret, le comportement du sélecteur et les bornes de temps relèvent de la démonstration et des expériences du cycle.

## Reproduction et axiomes

Depuis la racine du projet, la commande suivante compile le source avec avertissements traités en erreurs et affiche les dépendances de chacun des quatre résultats.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0006/Extension.lean
```

Code de sortie observé 0. Révision de Lean `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. SHA-256 du source `da06a23348162320519c16642bac1396aab8b8b35dfa3ea1becd293b106a4fa8`.

| Théorème dans l'espace de noms `ExtensionXor` | Axiomes utilisés |
|---|---|
| `quatre_clauses` | Aucun |
| `prolongement_unique` | `Quot.sound` |
| `prolongement_sous_formule` | `propext`, `Quot.sound` |
| `projection_publique` | `propext`, `Quot.sound` |
