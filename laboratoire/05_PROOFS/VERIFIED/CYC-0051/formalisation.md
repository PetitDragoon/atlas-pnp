# Formalisation des deux minima de CYC-0051

Le 28 novembre 2026, le contrôle de phase 7 du registre a accepté `Circle51.deuxMinima` sous Lean 4.24.0. La déclaration prouve les deux minima pour tout entier *k* ≥ 3. Le coût compte chaque clause de largeur quatre une seule fois parmi les ancêtres du vide désigné. La largeur maximale de quatre s’applique à toutes les lignes du DAG. [Énoncé figé](Cible.terme) · [Définitions du DAG et du coût](Base51.lean)

## Les deux minima

| Famille | Hypothèses | Minorant sur tout DAG admissible | Témoin qui atteint le minorant |
|---|---|---|---|
| Cœurs partagés | Une application surjective de `Fin (2*k)` vers `Fin g` affecte les obligations aux cœurs. | `shared_lower` impose un coût au moins égal à *g*. | `Construction.shared_upper` fournit un DAG de coût au plus *g*. Le minorant appliqué à ce DAG donne l’égalité. |
| Pivot neutre commun | Les 2*k* obligations ont chacune leurs quatre axes privés. Seul le pivot de la signature −+−+ est partagé entre les cœurs. | `neutral_lower` impose un coût au moins égal à 2*k*. | `Construction.neutral_upper` fournit un DAG de coût au plus 2*k*. Le minorant appliqué à ce DAG donne l’égalité. |

Dans la première famille, la surjectivité permet de choisir une obligation représentante par cœur pour la minoration. Dans la seconde, chaque obligation fournit son propre témoin quaternaire. La fermeture du résidu sous la résolution de largeur au plus trois force l’existence de ces témoins. La séparation des noms libres empêche que deux témoins comptés désignent la même clause canonique. Pour les majorants, le certificat de cœur produit les quatre unités d’axes avec une seule étiquette quaternaire possible par cœur. Les gardes et les inférences sur le cercle conduisent ensuite au vide en largeur au plus trois. [Minoration](Lower51.lean) · [Séparation](Separate51.lean) · [Construction](Construction.lean) · [Assemblage des minima](Minima51.lean)

## Reçu du registre

| Pièce | SHA-256 |
|---|---|
| Cible Lean figée | `f638626960d4688b14d071ac4bcbe8a7d35ffb3fa1053526242738d6333cce08` |
| Source Lean autonome | `a7a9b0e768c17f002d57036fa9b13597c6cbbcd54d69bd6c93a8712a017e897c` |
| Binaire Lean homologué, arm64-apple-darwin23.6.0 | `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437` |
| Reçu `journal-lean` | `bdd3e0d122fc5dcb6c6df87a839dad0d10f9d6d5da421db20700649a07ff7ebd` |

J’ai comparé les seize corps de modules avec le source autonome enregistré sous `source-lean`. Il reproduit chaque corps à l’identique, dans une section par module, avec un unique import de `Std`. Le registre a compilé la proposition figée séparément et accepté `Circle51.deuxMinima` comme preuve directe de cette proposition. Le reçu déclare les mêmes trois axiomes pour le théorème et pour `PnpCorrespondance` (`propext`, `Classical.choice`, `Quot.sound`). Le reçu intégral se consulte depuis la racine avec `python3 -B laboratoire/labo.py lire CYC-0051 journal-lean`.

La correction sémantique `minimum_unsatisfiable` donne l’insatisfaisabilité de chaque formule couverte. La connexité et la satisfaisabilité après suppression de chaque axiome gardent le niveau 3 acquis dans CYC-0049. La longueur minimale des réfutations demeure ouverte. [Correction sémantique](Compile51.lean) · [Portée mathématique de CYC-0049](../../05_PROOFS/DRAFTS/CYC-0049.md)
