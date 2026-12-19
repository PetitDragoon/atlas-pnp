# CYC-0018 · Multiplicités des deux lampes

Le théorème `Lampes.quatre_effectifs` porte sur toute liste finie d’entrées `xs` et tout prédicat booléen `f`. Pour chaque occurrence de `x`, la liste `sorties f xs` contient les deux couples obtenus en fixant successivement $U=0$ et $U=1$. La seconde lampe prend la valeur de $U$ quand $f(x)=1$, et la valeur opposée quand $f(x)=0$. Avec $N$ la longueur de la liste et $s$ le nombre d’occurrences satisfaisant $f$, Lean démontre la table suivante par récurrence sur la liste. [Source Lean](Lampes.lean)

| $U$ | $V$ | Nombre d’occurrences |
| --- | --- | --- |
| 0 | 0 | $s$ |
| 0 | 1 | $N-s$ |
| 1 | 0 | $N-s$ |
| 1 | 1 | $s$ |

En additionnant les deux cases où $U=1$, on trouve $N$. En additionnant les deux cases où $V=1$, on trouve également $N$. Pour appliquer le théorème à une formule sur $n$ variables, la liste énumère chaque affectation complète une fois, y compris les choix sur les noms déclarés inutilisés. Sa longueur vaut alors $2^n$, donc le nombre de sorties vaut $2^{n+1}$.

`Lampes.coincidence_iff` établit que la liste contient $(1,1)$ si et seulement si une entrée de la liste satisfait $f$. Le lemme `Lampes.graphe_final` vérifie les quatre clauses de la porte finale par examen des huit triplets $(t,U,V)$. Pour tout $(t,U)$ fixé, elles admettent exactement la valeur $V$ prescrite.

## Correspondance avec la 3-CNF émise

Le transfert de la table aux modèles complets de la 3-CNF utilise la preuve écrite que chaque affectation source détermine une unique valeur pour chacun des fils auxiliaires et que le fil résultat vaut $f(x)$. Le source Lean couvre la porte finale et le décompte sémantique. La compilation des clauses de $F$, la fraîcheur des noms, la borne de coût en bits et les deux implications entre l’existence du décideur promis et $P=NP$, y compris le recours à la NP-complétude de 3-SAT, relèvent de la démonstration écrite.

## Vérification du 28 novembre 2026

Commandes exécutées depuis la racine du projet.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0018/Lampes.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0018/Lampes.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a terminé avec le code 0. La commande `#print axioms` relève `propext` et `Quot.sound` pour chacun des deux théorèmes sur les listes, et aucun axiome pour le graphe de la porte finale. L’empreinte SHA-256 de `Lampes.lean` est `10dd360b642cf9ed310ded7b821d432a3cff7f11074c37d6da282c9b5a0edc33`.
