# Projection d’un pivot et témoin de poids dans Lean

Le 27 novembre 2026, le noyau de Lean 4.24.0 a vérifié les six déclarations ci-dessous dans [Projection.lean](Projection.lean). Le module importe uniquement `Std`.

## Élimination exacte d’un pivot

Fixons une affectation quelconque des variables conservées. Le pivot est une variable fraîche. L’entrée est constituée de trois listes indépendantes de clauses, L, A et B. On garde les clauses L, on ajoute le pivot positif à chaque résidu de A et le pivot négatif à chaque résidu de B. Le mot « indépendante » signifie ici que L ne contient aucune occurrence du pivot. Les trois listes peuvent partager librement les autres variables.

- `satisfait_projection` caractérise la satisfaction de la liste formée de L et de toutes les concaténations c ++ d, pour c dans A et d dans B. Il faut et il suffit de satisfaire L et, pour chacune de ces paires, de satisfaire c ou d.
- `prolonger_projection` construit la valeur du pivot. Si tous les résidus de A sont vrais, le pivot peut être faux. Sinon, un résidu faux de A impose que tout résidu de B soit vrai, et le pivot peut être vrai.
- `elimination_pivot` établit l’équivalence entre la satisfaction de la formule projetée et l’existence d’une valeur commune du pivot qui satisfait toute la formule initiale.
- `largeur_deux` vérifie que chaque clause produite a longueur au plus deux si les clauses de L ont longueur au plus deux et si chaque résidu de A ou B a longueur au plus un.

Les listes et les clauses peuvent être vides ou contenir des répétitions. Deux résidus vides de signes opposés produisent la clause vide. Si A ou B est vide, la liste des couples est vide. Les trois listes d’entrée sont déjà réparties suivant le pivot. La classification d’une CNF brute, la normalisation des tautologies et doublons, l’itération sur plusieurs pivots et la borne de taille après déduplication sortent du type des théorèmes.

## Projection du poids vers HWB

`Compte x k` est une relation inductive. Son cas de base donne zéro pour le mot vide. Ses deux transitions conservent le compteur pour un bit faux et l’incrémentent pour un bit vrai. `compteur_exact` prouve par induction que cette relation équivaut à k = `x.count true`. Il établit l’existence et l’unicité de la valeur finale pour tout mot.

`projection_compteur` établit que l’existence d’un entier k accepté par le compteur avec le k-ième bit vrai équivaut à HWB(x). Le premier bit a l’indice 1, et la lecture à zéro ou après la fin vaut faux. Le résultat inclut le mot vide et les mots de poids nul. Cette preuve porte sur le témoin entier et la fonction booléenne projetée. L’encodage du compteur en clauses ou en diagramme de décision, la taille d’un ROBDD et la complexité de SAT restent hors de sa portée.

## Vérification reproductible

Depuis la racine PNP, exécuter les deux commandes.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean --version
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0004/Projection.lean
```

Le compilateur Apple Silicon annonce la révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. L’empreinte SHA-256 du source vérifié est `4029f46a599ea3ffaec634d3a312f305ba910ad3f79376925941d53154241352`. La compilation termine avec le code 0 et affiche les dépendances suivantes.

```text
'Projection.satisfait_projection' depends on axioms: [propext, Quot.sound]
'Projection.prolonger_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Projection.elimination_pivot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Projection.largeur_deux' depends on axioms: [propext, Quot.sound]
'Projection.compteur_exact' depends on axioms: [propext]
'Projection.projection_compteur' depends on axioms: [propext]
```

Toutes les dépendances affichées appartiennent au socle standard de Lean. Cette vérification locale accompagne la démonstration mathématique du cycle, dont le niveau visé est 3.
