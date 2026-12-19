# CYC-0013 · Contrôle Lean de la réparation d’un mot

Le théorème `Tomographie.reparation_singleton` porte sur deux prédicats `R` et `T` d’un même type de mots à égalité décidable, et sur un mot `z` de ce type. Pour le cycle, `R` désigne le support observé et `T` le modèle proposé. Lean vérifie l’équivalence suivante. [Source Lean](../../06_LEAN/CYC-0013/Controle.lean)

$$
\bigl(z\notin R\;\land\; T=R\cup\{z\}\bigr)
\quad\Longleftrightarrow\quad
\bigl(z\in T\;\land\; R=T\setminus\{z\}\bigr).
$$

Chaque égalité de supports signifie que les deux prédicats se correspondent en tout mot. Le membre de gauche décrit le test d’acceptation une fois le candidat et le témoin choisis. Le membre de droite certifie que ce témoin est l’unique mot manquant et que le support observé ne contient aucun intrus. La condition explicite d’absence à gauche empêche de déclarer manquant un mot déjà présent.

## Reproduction

Depuis la racine du projet, le 28 novembre 2026, la commande suivante a renvoyé le code 0 avec Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0013/Controle.lean
```

La commande `#print axioms` a produit `'Tomographie.reparation_singleton' does not depend on any axioms`. Empreinte SHA-256 de la source vérifiée : `8a81efdfde6c33f7b7e2919632e474b3ce5faad31a8c8ccc2edbd4ce40e27755`.

## Portée

Ce contrôle établit le critère sémantique de réparation pour un couple de supports donné. Son application au détecteur suppose que le compilateur calcule la projection correcte, que l’ajout du mot préserve les autres valeurs du diagramme et que la comparaison des racines décide l’égalité des supports. La correction de ces opérations, la recherche du témoin, le calcul des marges, l’unicité de la garde et les bornes de coût demeurent hors de cette formalisation partielle. Elle ne délivre aucun reçu de niveau 4. [Démonstration du cycle](../../05_PROOFS/DRAFTS/CYC-0013.md)
