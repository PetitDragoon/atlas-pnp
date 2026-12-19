<!-- CYC-0083, formaliseur (phase 7). Session Claude (Opus 5.5), 3 décembre 2026, contexte distinct de la rédaction, de la critique et de l'audit. Pièces lues : cible figée, démonstration (sections 0 à 11, annexe A en partie), modèle CYC-0079 et recette 06_LEAN/README.md. Non lus : critique en cours, notes de direction, memoire/evaluation. Aucune opération git. -->

# Formalisation de l'absence de symétrie cyclique (CYC-0083)

`Cyc83.absence`, dans [Cycliques.lean](Cycliques.lean), reprend la cible de `cible.lean.txt` octet pour octet. Le théorème est **prouvé en entier** pour tout n impair ≥ 9, sans `sorry`, sans axiome ajouté et sans `native_decide`. Le contrôle officiel (`labo.py controler-lean`) l'a accepté et a déposé la source et le reçu.

| Pièce | Valeur |
|---|---|
| Source déposée | `Cycliques.lean`, 670 lignes, SHA-256 `1901bf4744860ecec4d8a7ea1a035cb50ae6835f2d7e5d19749529201e481e19` |
| Cible | SHA-256 `c1715df80df46ee03e4994b872aeafeaaac78bdb3779c243c95170c9ec2c9713` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437` |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Compilation | `lean -DwarningAsError=true Cycliques.lean` : code 0, sortie vide, 10 à 12 s de temps réel (environ 16 s de temps processeur) sur trois mesures |
| Contrôle officiel | environ 21 s de temps réel (compilation, cible, correspondance) |

## Axiomes imprimés

Sortie exacte de `#print axioms Cyc83.absence`, et de la déclaration de correspondance compilée par le contrôle contre la cible originale :

```text
'Cyc83.absence' depends on axioms: [propext, Classical.choice, Quot.sound]
'PnpCorrespondance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`Classical.choice` vient de `sym5`, qui choisit une colonne par position (`Classical.choose`) pour fabriquer la matrice M. `propext` et `Quot.sound` viennent de `funext` et des réécritures de `simp`.

## Ce qui est prouvé, et la correspondance avec la démonstration

La cible est une proposition à `let C` ; le théorème l'introduit, puis emballe les hypothèses (Sym), (Pli), (Id0) et (Rot) dans la structure `Hyp`, avec `C` remplacé par la définition `col` de même corps. (Id1) est introduite sous le nom `_h1` et ne sert pas, comme l'annonce la démonstration (fait 3).

**Représentation.** Un ensemble X ⊆ ℤ_n est un mot `Fin n → Bool`. `S n P` est l'ensemble des positions v < n qui vérifient un prédicat linéaire P. `arc n ℓ` est l'arc [0, ℓ), et `two n x y z` le mot à deux arcs 1^x 0^y 1^z 0^(n − x − y − z) lu depuis 0, c'est-à-dire la classe (x, y, z, n − x − y − z) de la démonstration.

| Démonstration | Lean | Contenu |
|---|---|---|
| (Sym), forçage et conflit | `Col`, `a1` à `a6`, `sym5` | Si chaque position porte une colonne de A, l'une des cinq lignes est vraie. `a1` à `a6` vérifient les six colonnes par `decide` sur les codes de la cible. |
| Fait 1 | `rotk` | Invariance par s crans, par récurrence sur s à partir de (Rot). |
| Faits 2 et 4 (Rot) | `rotS` | Si P lu en v équivaut à Q lu en v + s (mod n), alors f(S P) = f(S Q). |
| Faits 3 et 4 (Comp) | `rotSc`, `comp_arc` | Même chose avec le complément, par (Pli). |
| Lemme 1 | `ferm`, `ferm_arc` | Fermeture par union disjointe, matrice 1, 2, 3 de la démonstration. Seul usage de (Id0) dans la chaîne de `Cyc83.absence`. |
| Corollaires 1b, 1c | `mult` ; 1c en ligne dans `arcs` | h(jℓ) = 1 ; le cas ℓ divise n. |
| Lemme 2 | `G1`, `G2`, `G3`, `arcs` | Les trois matrices et la récurrence forte sur ℓ. |
| Proposition 3 (n ≥ 13) | `M1`, `M2`, `M3`, `M4` | T₁, T₂, T₃ vraies, puis conflit. |
| Arité 11 (proposition 4, m = 5) | `Ta`, `Tb`, `Tc`, `Td`, `K11` | Xa à Xd fausses, puis conflit. |
| Arité 9 | `N9a`, `N9b`, `M4` avec p = 0 | U et V vraies, puis N9c. |
| Théorème | `principal`, `Cyc83.absence` | Trois cas : n = 9, n = 11, n = 2p + 9 avec p ≥ 2. |

**Lignes des matrices.** Chaque matrice est écrite par ses plages, comme dans les tableaux de la démonstration. Chaque ligne est donnée comme réunion de plages, avec le point de départ du tableau. Deux obligations, toutes deux linéaires et décidées par `omega` :

- **colonnes** : pour chaque position, une découpe en plages, puis la colonne de la plage (`c1` à `c6`, cinq appels à `omega` chacun) ;
- **valeur de chaque ligne** : `rotS` ou `rotSc` avec le décalage s du tableau (par exemple s = 2p + 6 pour R₄ de M1, s = p + 7 pour R₅ de M4), qui ramène la ligne à un arc `arc n ℓ` ou à une classe `two n x y z`.

Toutes les lignes, toutes les classes et tous les points de départ de la démonstration (sections 3 à 6) ont été retrouvés sans correction. Lean a accepté chaque tableau tel qu'écrit.

## Écarts avec la démonstration écrite

1. **Lemme 2, choix de k.** La démonstration pose k = ⌊(n − 1)/ℓ⌋ − 1. La formalisation pose K = ℓ⌊n/ℓ⌋ − ℓ et r = n mod ℓ, d'où b = ℓ − r, L = ℓ + r, q = n − 2ℓ. Quand ℓ ne divise pas n, ⌊(n − 1)/ℓ⌋ = ⌊n/ℓ⌋, donc K = kℓ : ce sont les mêmes matrices. Quand r = 0, K = n − ℓ et la contradiction h(n − ℓ) = 1 contre le fait 3 est le corollaire 1c avec j = n/ℓ − 1, traité en ligne.
2. **Récurrence forte.** Elle est faite par récurrence ordinaire sur une borne N (« pour tout ℓ ≤ N »), ce qui revient au même.
3. **Faits 2 et 4.** Ils ne sont pas énoncés à part : chaque identité de rotation ou de complément est prouvée au point d'usage, par `rotS` ou `rotSc` et `omega`, avec le décalage exact. Cela couvre le fait 2 (I(a, ℓ) = I(0, ℓ) + a), (Rot) et (Comp) du fait 4, et les égalités « exactes » annoncées dans G3, M2, M3 et M4.
4. **Matrices.** La matrice M n'est pas écrite comme une fonction par plages. `sym5` la reconstruit, position par position, à partir de la colonne que les cinq lignes y imposent. C'est équivalent, et c'est l'origine de `Classical.choice`.
5. **N9c.** `M4` est prouvée pour tout p ≥ 0 et sert telle quelle pour n = 9 avec p = 0, puisque T₂ = U et T₃ = V à p = 0. La démonstration le remarque (section 6) ; la formalisation l'utilise.
6. **Arité 11.** La proposition 4 n'est formalisée qu'à m = 5, avec des paramètres numériques. La version pour tout m ≥ 5 (section 5) n'est pas formalisée ; elle n'est pas nécessaire au théorème.
7. **Lemme inutilisé.** La source déposée contient `arc0` (h(0) = 0, par (Id0)), écrit puis non employé. Il n'entre pas dans la preuve de `Cyc83.absence` ; dans cette preuve, (Id0) ne sert que dans `ferm`. Une version sans `arc0` compile aussi, mais le dépôt `source-lean` était déjà figé ; le fichier du dossier a été remis à l'identique du dépôt (même SHA-256).

## Difficultés

Aucune obligation n'est restée ouverte. Le premier essai a compilé avec un seul avertissement (hypothèse inutilisée dans `ferm_arc`), corrigé avant le contrôle. Trois points de conception ont évité l'arithmétique modulaire en n variable, que `omega` ne traite pas :

- les ensembles sont des prédicats linéaires sur v < n, sans `%` ;
- la rotation est ramenée à la disjonction w = v + s ou w + n = v + s ;
- le seul produit, ℓ⌊n/ℓ⌋, est généralisé en une variable A avant `omega`.

Le contrôle complet tient en 21 s, loin de la limite de 300 s par compilation du contrôleur.
