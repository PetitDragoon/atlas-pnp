# CYC-0040 · Parité d’un segment et remplacement à interface fixée

Pour une suite finie de transitions XOR, Lean vérifie que deux valeurs prescrites aux extrémités se prolongent exactement lorsque leur différence modulo deux est la parité des décalages. Lean vérifie aussi le remplacement d’un bloc dans un contexte quelconque pour chaque affectation des ports et des états partagés, puis l’applique au bloc d’égalités du banc. [Source Lean](Interface.lean) · [Démonstration mathématique, § 2, 4 et 6](../../05_PROOFS/DRAFTS/CYC-0040.md)

## Segments de transitions

1. `Interface40.projection_segment` quantifie sur une liste arbitraire de bits `decalages` et deux booléens `a` et `b`. Le prédicat `chaine` choisit après chaque arête une valeur `z` qui satisfait sa transition, puis exige que le dernier état coïncide avec `b`. L’induction donne l’équivalence avec `b = a XOR parite(decalages)`. Dans le sens de la reconstruction, le témoin du premier pas est `a XOR d`. Le segment vide admet exactement les extrémités égales.
2. `Interface40.projection_tour` fixe le même booléen aux deux extrémités. La condition devient `parite(decalages) = false` pour chacune des deux valeurs possibles de ce site.
3. `Interface40.projection_sites_successifs` fixe la valeur du premier site et reçoit pour chaque segment suivant ses décalages et la valeur prescrite à son arrivée. L’arrivée d’un segment sert de départ au suivant. L’existence des prolongements le long de tous les segments équivaut à la conjonction de leurs équations de parité. La liste vide donne une conjonction vraie. Pour une décomposition cyclique, la dernière paire porte la valeur du premier site.

## Recollement et application au banc

`Interface40.remplacement_conditionnel` prend comme hypothèse une projection locale exacte pour chaque couple `(p,s)`. Le bloc dépend seulement des ports `p`, des états partagés `s` et de son témoin intérieur `i`. Le contexte dépend de ces mêmes `p,s` et de son témoin extérieur `e`. Ces arguments distincts expriment la séparation des intérieurs. Les types de témoins peuvent être vides. Dans le sens de la reconstruction, la projection livre un témoin local compatible avec l’affectation fixée et le témoin extérieur d’origine.

`Interface40.remplacement_liaisons` instancie le théorème pour toute liste de valeurs de sites liés. Le témoin intérieur `t` doit valoir le port `u` et chaque site lié doit valoir `t`. Après substitution, le contexte garde exactement les mêmes prolongements conditionnels dès que chaque site lié vaut `u`. Une liste vide couvre le banc sans liaison. Le type de l’affectation publique est arbitraire, ce qui permet au contexte de lire également tous les ports du chemin.

La formalisation commence avec les décalages déjà calculés et les segments déjà ordonnés, ou avec le bloc d’égalités déjà identifié. L’extraction des quartets signés du DIMACS, la découverte de la frontière, la justification du découpage du graphe, le projecteur par résolution, la minimalité des sites et les coûts sont traités dans les autres pièces du cycle. L’énoncé du cycle vise le niveau 3.

## Vérification

Le 28 novembre 2026, Lean 4.24.0, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a accepté la source d’empreinte SHA-256 `8e4e624247b32735f198155cec6f1097f58259d95e7c59dd606baa2e25a8f57e`. Commande depuis la racine du projet et sortie des cinq contrôles d’axiomes :

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0040/Interface.lean
```

```text
'Interface40.projection_segment' does not depend on any axioms
'Interface40.projection_tour' does not depend on any axioms
'Interface40.projection_sites_successifs' does not depend on any axioms
'Interface40.remplacement_conditionnel' does not depend on any axioms
'Interface40.remplacement_liaisons' does not depend on any axioms
```

Contribution de **lean40**, formaliseur indépendant du cycle.
