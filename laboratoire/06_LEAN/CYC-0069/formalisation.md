# CYC-0069 · Comptes du témoin et positivité de la contraction

Le théorème `Cyc69.contraction_positive_of_interior` prouve qu’une colonne autorisée, dont tous les ports utilisés sont strictement intérieurs, suffit à rendre le numérateur de la contraction strictement positif dès que chaque ligne admet un mot. Le théorème `Cyc69.witness_counts` établit que les deux 3-CNF du cycle ont respectivement zéro et quatre modèles. [Source Lean](Support.lean) · [Énoncé du cycle](../../01_PROBLEM/cycle-0069/spec.md) · [Démonstration mathématique](../../05_PROOFS/DRAFTS/CYC-0069.md)

## Témoin à cinq variables

Chaque clause contient trois littéraux. La liste ordonnée des clauses parcourt les quatre choix de signes sur $a,b$ avec $x$ positif, puis les quatre choix sur $c,d$ avec $x$ négatif. Le booléen `flip` change le signe de $x$ dans la seule clause du second groupe où $c$ et $d$ sont tous deux positifs. Le théorème `same_incidence_one_sign` vérifie les huit clauses, l’égalité des listes d’incidences ordonnées, la distinction des trois variables de chaque clause et la différence d’exactement un signe sur les vingt-quatre positions.

Le lemme `formula_value` calcule la valeur de chaque formule pour toute affectation aux cinq variables. Elle vaut $\mathrm{flip}\land x\land\neg c\land\neg d$. Si le signe change, $a$ et $b$ restent libres. Le lemme `enumeration_exact` prouve que chaque affectation se trouve une fois dans la liste sur laquelle `modelCount` compte les modèles.

## Poids des configurations

Une ligne déclare ses ports et énumère ses mots booléens admis. Les mots sont des fonctions sur le type commun des ports, consultées uniquement aux ports de la ligne. Pour représenter une table indicatrice de la démonstration, on énumère une fois chaque mot local admis avec un prolongement arbitraire hors de la ligne. La preuve de positivité s’applique même en présence de répétitions.

Pour un dénominateur commun $D>0$, une colonne fournit en chaque port un entier $n_i$ compris entre $0$ et $D$, ainsi qu’un bit d’admissibilité. Dans une ligne, le poids entier d’un mot est le produit des $n_i$ aux bits vrais et des $D-n_i$ aux bits faux. La somme des poids des mots donne le numérateur de la ligne. La contribution d’une colonne autorisée est le produit de ces numérateurs. Les autres colonnes contribuent zéro. Toutes les colonnes d’un même réseau emploient les mêmes lignes et le même $D$. Le dénominateur rationnel commun de leurs contributions est donc $D^N$, où $N$ est la somme des longueurs des listes de ports.

Le noyau raisonne sur les entiers naturels. Il quantifie sur tout type de ports, toute liste finie de lignes et de colonnes, et toute colonne présente et autorisée. Il demande un mot admis dans chaque ligne et $0<n_i<D$ pour chaque port de ces lignes dans la colonne choisie. Un tel mot a un produit strictement positif. La somme de chaque ligne est donc positive, leur produit est positif et sa présence dans la somme finale donne la conclusion. Les autres colonnes peuvent atteindre les bornes $0$ et $D$. Pour des listes de ports vides, le produit vide vaut un. L’énoncé entier couvre également $D=0$ lorsque les hypothèses sont satisfaites, alors que l’interprétation rationnelle exige $D>0$.

## Raccord avec la déformation

La démonstration mathématique construit le point rationnel $T^*$, montre que $W(T^*)X$ appartient au cube fermé pour toute colonne et au cube ouvert aux ports réels pour la colonne toute à un. Cette colonne est admise par les égalités de subdivision. Le passage à un dénominateur commun sur ces données finies permet alors d’appliquer le théorème de positivité. La construction du réseau, l’identification avec le polynôme $F$, les estimations sur $W(T^*)$, la famille de copies disjointes et les bornes de coût relèvent de la démonstration mathématique. Le niveau visé par l’énoncé du cycle est 3.

## Rejeu du 29 novembre 2026

Depuis la racine du projet, les deux commandes suivantes contrôlent le source.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean laboratoire/06_LEAN/CYC-0069/Support.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0069/Support.lean
```

Lean 4.24.0 ARM64, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, termine avec le code 0 sans avertissement. Les quatre déclarations inspectées sur la paire de formules sont sans axiome. Le théorème de positivité dépend de `propext` et de `Quot.sound`. L’empreinte SHA-256 du source est `2126cf31679372d5392eac202ab6b0d2e07e6adef77401f067728a405845bc59`.
