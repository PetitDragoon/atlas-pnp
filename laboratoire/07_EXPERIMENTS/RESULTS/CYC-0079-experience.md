# CYC-0079 · Expérience : la cible relue par le calcul, et la preuve Lean compilée

Exécuté par la direction le 29 novembre 2026. Scripts : `laboratoire/07_EXPERIMENTS/CYC-0079/cible_miroir.py` ; sortie : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0079-miroir.txt`. Lean 4.24.0 (arm64, révision 797c613e), bibliothèque standard seule, binaire homologué du laboratoire.

## 1. La cible dit-elle ce que dit l’énoncé ?

| Contrôle | Résultat |
|---|---|
| La cible s’élabore comme proposition, avec `import Std` seul | oui |
| `#eval` de la table R de la cible, exécuté par Lean | 1000, 0100, 0010, 0001, 0011 |
| Miroir Python de la cible : fonctions qui satisfont Poly et la normalisation, n = 0 à 4 | 0, 1, 3, 15, 158 |
| Parmi elles, celles pour lesquelles la conclusion vaut | 0, 1, 3, 15, 158 |
| Effectifs de CYC-0078 pour les polymorphismes normalisés de (R, NAE₄), arités 1 à 4 | 1, 3, 15, 158 |

Le miroir relit la cible telle qu’elle est écrite : table R par sa formule, colonnes i ↦ R (M i) c, négation de « les quatre valeurs sont égales ». Il ne réutilise pas le calculateur de CYC-0078. L’accord des effectifs indique que l’hypothèse de la cible désigne les mêmes fonctions que l’énoncé du cycle précédent. Pour n = 0, aucune fonction ne satisfait l’hypothèse : l’énoncé y est vrai par vacuité, comme annoncé.

## 2. La preuve Lean, compilée par la direction

Source : `laboratoire/06_LEAN/CYC-0079/Forcage.lean`, 211 lignes, SHA-256 `5ba4a391f4b750ea3022718a863b9e3f0a978a117b3dba683e7e11ef5a994cce`. Écrite par une session GPT-6.2 Astra qui pouvait compiler ; recompilée ici sans son concours.

| Contrôle | Résultat |
|---|---|
| `lean -DwarningAsError=true Forcage.lean` | code 0, sortie vide |
| Aucun `sorry`, `axiom`, `unsafe`, `native_decide` dans le source | vérifié par recherche de texte |
| `#print axioms Cyc79.forcage` | propext, Classical.choice, Quot.sound |
| `theorem PnpEssai : <cible figée> := @Cyc79.forcage`, dans un fichier à part | accepté |
| `Cyc79.projection_est_polymorphisme` (non-vacuité, n = 1) | accepté ; axiome : propext |
| `Cyc79.parite_sans_derniere_ligne` (sans la ligne 0011, la parité de trois bits satisfait l’hypothèse et aucun couple ne force) | accepté ; axiomes : propext, Quot.sound |

SHA-256 de la cible figée : `445fdc2356a48010e7e255882baa845e9b5553b96eb783ee82511290245c7368`.

## 3. Ce qui n’est pas exécuté ici

- Le contrôle officiel du laboratoire (`controler-lean`), qui appartient à la phase 7 : il recompile la cible séparément et exige que la preuve soit la déclaration seule.
- Le miroir ne dépasse pas n = 4 ; au-delà, seuls la preuve et les calculs de CYC-0078 (jusqu’à l’arité 9) couvrent l’énoncé.
- Rien de la suite de CYC-0078 (ensembles forçants disjoints, choix compatible avec les mineurs, réduction) n’est formalisé.
