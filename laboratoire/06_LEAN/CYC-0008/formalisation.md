# CYC-0008 · Supports positifs et largeur de la parité gardée

Le 27 novembre 2026, Lean 4.24.0 a vérifié deux résultats du cycle. Pour toute CNF positive et tout bord, la projection conserve exactement les clauses dont toutes les variables sont au bord. Pour le support gardé du bloc adverse, chaque mot rejeté oblige toute CNF exacte sur les coordonnées originales à employer une clause de largeur au moins $n+1$, où $n$ désigne le nombre de bits de données. [Source Lean](Support.lean)

## Projection positive

`SupportPositif.support_exact` quantifie sur une liste finie de clauses positives originales, un masque de bord et une affectation booléenne. L'affectation est représentée par une fonction totale. Seules ses valeurs au bord entrent dans l'accord demandé au prolongement.

Dans le sens direct, toute clause entièrement au bord a la même valeur sur la clé et sur tout prolongement. Dans le sens réciproque, `completer` conserve la clé et fixe toutes les autres coordonnées à un. Chaque clause écartée a au moins une variable hors bord que ce choix satisfait. Ce prolongement commun vaut simultanément pour toutes les clauses.

Le filtre `visibles` agit sur les occurrences originales. L'appartenance à une liste suffit à la sémantique des clauses et de leur conjonction, ce qui permet les répétitions de littéraux et de clauses. Une variable du bord absente des clauses reste libre. La formule vide satisfait toute clé. Une clause vide est entièrement visible pour tout bord et rend le support vide. Si le bord est vide et que les clauses sont toutes non vides, la clé vide se prolonge par le tout-à-un. Lorsque le filtre donne une liste non vide de clauses toutes non vides, `deux_temoins` établit que le tout-à-un satisfait le descripteur et que le tout-à-zéro le falsifie. Ces conclusions couvrent en particulier les sous-formules de triplets positifs, quelle que soit leur place dans l'arbre.

## Obstruction sur les coordonnées du bord

Le mot $x$ attribue un booléen à chaque coordonnée. Une clause signée est une liste de couples formés d'une coordonnée et d'une valeur qui satisfait le littéral. Si une clause fausse en $x$ devient vraie après le basculement de $i$, `coordonnee_necessaire` prouve que la clause contient $i$. Pour une liste de coordonnées distinctes, `largeur_voisins` en déduit une borne sur la longueur de la clause dès que chaque basculement produit un mot admis par la relation.

Dans `pariteGardee`, la relation admet le mot si le garde $a$ vaut un ou si la parité des données est paire. Pour un mot rejeté, le garde vaut zéro et la parité est impaire. Basculer le garde lève la contrainte. Basculer un bit de données change la parité puisque les coordonnées sont distinctes. Ainsi `largeur_cnf_gardee` extrait, pour chaque mot rejeté et toute CNF exacte, une clause qui rejette ce mot et dont la longueur atteint au moins $n+1$, sous l'hypothèse que le garde est distinct des $n$ données. Dès $n=3$, une description exacte à clauses de largeur trois sur ces coordonnées est impossible. Le théorème `largeur_parite` donne la borne $n$ pour la parité seule.

Les hypothèses formelles portent sur la relation du bord. L'identification de cette relation avec la projection de la chaîne de clauses XOR au nœud construit, le dénombrement des clauses nécessaires, la construction de l'arbre, l'implantation Python et les coûts relèvent de la démonstration et des expériences du cycle. Le noyau Lean vérifie uniquement les théorèmes énoncés dans le source.

## Reproduction

Depuis la racine du projet, exécuter la commande suivante.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0008/Support.lean
```

Code de sortie observé 0. Les dix commandes `#print axioms` ont donné les dépendances suivantes. Révision de Lean `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. SHA-256 du source `d146c05e5a25dc6d62c460a6462f862a0d7f9881f3fbd1e9f6596ffd7d679d4c`.

| Théorèmes | Axiomes utilisés |
|---|---|
| `deux_temoins` | Aucun |
| `complet_sur_bord`, `parite_bascule`, `voisins_gardes` | `propext` |
| `coordonnee_necessaire` | `propext`, `Quot.sound` |
| `complet_satisfait`, `support_exact`, `largeur_voisins`, `largeur_parite`, `largeur_cnf_gardee` | `propext`, `Classical.choice`, `Quot.sound` |
