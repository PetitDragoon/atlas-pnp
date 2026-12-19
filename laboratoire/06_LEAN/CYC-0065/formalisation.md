# CYC-0065 · Recouvrement des modèles et compte exact des feuilles

Le théorème `Cyc65.uniform_component_leaves` donne exactement $(M+1)^t$ feuilles pour tout arbre complet partant de $t$ composantes à $M$ choix, quel que soit l’ordre dans lequel l’arbre les traite. Sur le volet sémantique, `Cyc65.accepted_at_leaf` vérifie l’équivalence point par point pour les deux variantes du découpage. [Source Lean](Recouvrement.lean) · [Énoncé du cycle](../../01_PROBLEM/cycle-0065/spec.md)

## Modèles d’une feuille

On fixe une affectation. Soient $g$ la valeur du résidu, $h$ celle de la clause du cœur et $p$ la conjonction des pétales. Le parent évalue directement toutes les clauses de la forme $h\lor p_i$. Le fils gauche vaut $g\land h$. À droite, le recouvrement teste $g\land p$ et la partition ajoute la condition $\neg h$. Le lemme `guard_units` identifie cette condition à la conjonction des unités complémentaires du cœur.

Le lemme `children_union` prouve que le OU des deux valeurs redonne le parent. Pour le recouvrement, `cover_overlap` calcule l’intersection $g\land h\land p$. Le lemme `cover_excess` montre que l’addition des indicatrices des deux fils ajoute exactement l’indicatrice de cette intersection au résultat du parent. Pour la partition, `partition_disjoint` donne une intersection vide.

Le type `SplitTree` exige à chaque nœud que sa formule ait, pour toute affectation, la valeur du résidu conjoint aux clauses sélectionnées. Il garde le même type d’affectations dans les deux fils, par exemple les fonctions de `Fin n` dans `Bool` sur les variables déclarées. La liste des prédicats des feuilles conserve chaque occurrence. Par induction, le OU de cette liste sur une affectation vaut la valeur de la racine. Le lemme `partition_leaf_multiplicity` établit en outre que le nombre de feuilles acceptant cette affectation vaut exactement 1 si elle satisfait la racine, et 0 sinon.

## Nombre de feuilles et de nœuds

Un état de `ComponentTree` est la liste des nombres de choix restants. Pour tout indice portant $q+1$, le fils gauche ramène ce nombre à $q$, le droit le ramène à zéro et les autres nombres restent en place. Une feuille exige que toutes les entrées soient nulles. Le constructeur `construct` donne un arbre complet pour chaque liste, y compris la liste vide.

Le potentiel vaut $\prod_i(q_i+1)$. Pour une composante dont la valeur passe de $q+1$ à $q$ ou à zéro, sa contribution au potentiel passe de $q+2$ à $q+1$ ou à 1. La somme des deux potentiels conserve donc le potentiel du parent et chaque feuille a le potentiel 1. Le théorème `component_leaves` en déduit la formule pour des nombres de choix initiaux quelconques. Le théorème central la spécialise à $t$ entrées égales à $M$. Enfin `component_nodes` démontre que le nombre total de nœuds augmenté de 1 vaut le double du nombre de feuilles.

## Raccord avec le témoin NON

Pour appliquer le résultat aux bicliques, la démonstration du cycle vérifie qu’à partir d’un $K_{M,M}$ intact le premier pivot fixe un côté. Dans une composante active $K_{q,M}$ avec $1\le q<M$, seuls les sommets du côté de taille $q$ atteignent le seuil $M$. Le fils gauche en retire un, le droit absorbe toutes les arêtes de la composante. L’indépendance des variables des composantes et du noyau contradictoire permet d’identifier les autres entrées de la liste avant et après le pas. Le cas $M\ge3$ garantit que le noyau reste sous les seuils de branchement. Cette correspondance entre les clauses du témoin et les transitions, la normalisation par subsomption ainsi que les bornes de coût binaire relèvent de la preuve sur papier. Le contrôle Lean porte sur la sémantique du découpage et le dénombrement des arbres ainsi obtenus. [Démonstration, section sur les bicliques](../../05_PROOFS/DRAFTS/CYC-0065.md)

## Rejeu du 28 novembre 2026

Depuis la racine de PNP, ces commandes compilent le fichier et en contrôlent la version.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean laboratoire/06_LEAN/CYC-0065/Recouvrement.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0065/Recouvrement.lean
```

Lean 4.24.0 ARM64, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, termine avec le code 0 et sans avertissement. Les onze inspections d’axiomes donnent au plus `propext` et `Quot.sound`. Le théorème central utilise uniquement `propext`. L’empreinte SHA-256 du source est `c843a3f32a9445b93b7cca47892e990d1922c52b826729788c02685c515d9f9b`.
