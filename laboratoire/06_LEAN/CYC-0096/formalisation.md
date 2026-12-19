<!-- CYC-0096, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 11 et 12 décembre 2026, contexte neuf, rôle distinct des explorateurs, du rédacteur, de l'expérimentateur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0096/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0096.md, §0 à §7 en entier, puis seulement les intertitres des §8 à §10 et « Ce qui reste ouvert »), recette 06_LEAN/README.md, RECETTE.txt et noyaux.json, modèles de forme 06_LEAN/CYC-0091 (formalisation.md, Pont.lean, en-tête) et 06_LEAN/CYC-0087 (formalisation.md). Non lus : explorations, confrontation, carte, critique, notes de la direction, programmes du rédacteur et des explorateurs, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation, aucune requête réseau. Seul appel à labo.py : controler-lean. -->

# Formalisation du cycle CYC-0096 : certificats formels, obstruction de niveau 1 et rang par blocs

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Trois blocs, dans [Degre.lean](Degre.lean) (777 lignes, 41 théorèmes), et un complément dans [Temoins.lean](Temoins.lean) (616 lignes).
- (I) **Les certificats, comme identités de polynômes formels.** Les cinq certificats de base du §4 : W en degré 9 sur ℤ, W en degré 6 sur 𝔽₂, le bloc de degré 9 réduit modulo 2 (degré 6), I₃ en degré 4 sur 𝔽₂, et I₃ en degré 6 sur ℤ. Pour ce dernier, Lean construit les multiplicateurs par le développement de det(I + F) du §4.1, puis prouve qu'ils sont, coefficient par coefficient, ceux d'une forme simplifiée, qui est contrôlée comme certificat. [Temoins.lean](Temoins.lean) ajoute les huit certificats des autres témoins : W complété, S et ⟨3⟩ sur ℤ en degré 9 et sur 𝔽₂ en degré 6 ; W₄ en degré 12 et 8. Pour chacun, Lean prouve, pour **tout monôme**, que le coefficient de Σ_J g_J f_J vaut 1 sur le monôme 1 et 0 ailleurs. Il prouve aussi que tout produit g_J f_J est de degré ≤ D et que l'un d'eux atteint D. Les équations f_J sont construites à partir de la définition de l'énoncé, pas recopiées.
- (II) **L'obstruction de niveau 1** (proposition 2.1, première preuve), en général. Sur tout anneau commutatif où 2 ≠ 0, et pour tout N, les quatre familles d'équations C′ = −Cᵀ, c = CᵀT, c = C′ᵀT et −Tᵀc = 1 sont contradictoires. L'hypothèse est plus faible que « 2 non diviseur de zéro » ou « 2 inversible ». Lean donne aussi les instances ℤ, 𝔽₃, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃, et une solution explicite des quatre équations sur 𝔽₂.
- (III) **L'inégalité de rang par blocs** (lemme 6.1 (d)), sur tout anneau commutatif. « rang ≥ k » y est écrit : il existe P et Q avec P M Q = I_k. Si Y et Z vérifient cette condition aux ordres r et s, alors [[X, Y], [Z, 0]] la vérifie à l'ordre r + s. La construction est celle du texte : N = [[X″, I_r], [I_s, 0]] et son inverse [[0, I_s], [I_r, −X″]].

**Le théorème du cycle (D_F(T) = 3d, ou 2d en caractéristique 2) est-il donc démontré formellement ?** Non. Lean contrôle les identités finies qui portent les majorants et le cœur algébrique du minorant. Il ne contrôle pas le passage d'un certificat de degré ≤ 3d − 1 aux quatre équations du (II), qui demande la graduation (lemme 1.2) et l'identification des coefficients. Il ne contrôle pas non plus le transport (lemme 3.1) en général, le lemme de la quadrique, les faisceaux 2 × 2 × 2, le lemme de contraction (§7) ni la fin de la preuve (§8). Le § 3 dresse la liste complète.

**Quels axiomes ?** Dans Degre.lean, 2 déclarations n'emploient aucun axiome, 5 emploient `propext` seul, 6 `propext` et `Quot.sound`, et 28 les trois axiomes admis (`propext`, `Classical.choice`, `Quot.sound`). Les huit certificats de Temoins.lean emploient les trois. `Classical.choice` vient des tactiques `grind`, `simp` et `omega`, et de `Classical.byContradiction` dans `support`. `labo.py controler-lean` a contrôlé `Cyc96.W_Z_degre9` et enregistré son reçu.

## Ce que le carnet savait déjà

- **Par les mots, dans `laboratoire/06_LEAN/`** (`grep -rliE "Nullstellensatz|polyn[oô]me formel|forme polaire|rang par blocs|Fin 2"` sur les `.lean` et les `.md`). Réponses : CYC-0087, CYC-0088, CYC-0091, CYC-0094 et CYC-0095.
  - CYC-0088 (`Motif.lean`) et CYC-0094 (`Repliement.lean`) représentent déjà un polynôme comme somme formelle non normalisée `List (Mono × R)`, avec un coefficient défini comme somme des termes d'un même exposant. J'ai repris ce principe, avec l'ordre (coefficient, monôme).
  - CYC-0087 et CYC-0091 prouvaient leurs identités en tout point entier. Ce cycle ne le peut pas : sur 𝔽₂, une égalité de fonctions ne dit rien des polynômes.
  - Le « rang par blocs » de CYC-0095 est une identité arithmétique sur des groupes (m_h, d_h, b_h), pas l'inégalité matricielle de ce cycle.
  - Aucune formalisation antérieure ne porte sur un tenseur, sur les équations de décomposition ou sur un certificat du Nullstellensatz donné terme à terme sur 𝔽₂.
- **Par les mots, dans le carnet.** `memoire.py mots "Lean certificat Nullstellensatz"` rend cinq fiches : le blocage « une borne qui tombe quand le système monte d'un cran », les deux fiches des Mycielski généralisés (cycles 87 et 91), le cadrage T2 et le relevé pequalnp du 6 décembre. `memoire.py mots "formalisation tenseur rang"` rend la fiche des deux clauses ternaires, le cadrage T2, la fiche des méta-mathématiques des bornes de circuits algébriques, les familles OpenAI 282 et 348 et la fiche VP–VNP par la géométrie métrique. Aucune ne contient une formalisation réutilisable ici.
- **Par le sens** : non lancée. `mots_sens.py` interroge un serveur local de plongements, et la consigne de ce rôle exclut toute requête réseau. Le rédacteur a fait les requêtes de fond du cycle (section « Ce que le carnet savait déjà » de la démonstration).
- **Forme reprise** du cycle 91 : préambule `Init` seul, faits finis par `decide`, arguments généraux sous hypothèses nommées, sommes finies écrites à neuf sur `Lean.Grind.CommRing`.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Sources | [Degre.lean](Degre.lean), 777 lignes, SHA-256 `73c23a207d0e322228c3e548889ec453cf8dd9ae66ace733127ba544b36e2a23` ; [Temoins.lean](Temoins.lean), 616 lignes, SHA-256 `f977856170b4e107fd0a1e43d52fbca068eff7b454800585178298b0dc20cd54`. Les sections 1 à 3 de Temoins.lean sont la copie exacte de celles de Degre.lean (contrôlé par comparaison de texte), car la recette n'autorise aucune importation hors d'`Init`. |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613eb9b6d4ec95db23e3e00af9ac6657f24b, Release), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, celui que fixe `noyaux.json` |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commandes | depuis `laboratoire/06_LEAN/CYC-0096/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Degre.lean`, puis la même avec `Temoins.lean` |
| Résultat | code de sortie 0 pour les deux fichiers, dans le dépôt, le 12 décembre 2026. Degre.lean : 41 lignes de `#print axioms` et rien d'autre, 14,3 s de temps réel (23,1 s de temps processeur). Temoins.lean : 18 lignes de `#print axioms` et rien d'autre, 22,9 s (41,4 s). Une compilation antérieure en copie de travail a donné les mêmes axiomes. |
| Interdits | `grep -nE "sorry\|admit\|native_decide\|decide \+kernel\|^axiom\|^import" Degre.lean Temoins.lean` : aucune occurrence. |
| Options | `set_option linter.unusedSectionVars false` dans deux sections génériques. `set_option maxRecDepth 100000` pour les sections des certificats. `set_option maxHeartbeats 0` pour `I3_det_egal` et pour la section des témoins transportés (Temoins.lean), afin que l'élaborateur déroule `decide`. Le noyau revérifie chaque terme. |
| Contrôle officiel | `python3 -B laboratoire/labo.py controler-lean --modele-rapporte claude-opus-5-5 CYC-0096 formaliseur-cyc96 "$PWD/.outils/lean-4.24.0-darwin_aarch64/bin/lean" laboratoire/06_LEAN/CYC-0096/Degre.lean Cyc96.W_Z_degre9`, lancée depuis la racine. Réponse : « Preuve contrôlée par Lean et reçu enregistré. » (14,9 s). Aucune cible n'est figée : le reçu ne contient pas de correspondance de cible. Un premier essai, avec la version qui réunissait les deux fichiers sur une machine chargée, avait dépassé le délai de 300 s de `controle_lean` sans rien déposer. C'est pourquoi les témoins transportés ont été séparés et que les multiplicateurs de I₃ sont contrôlés sous forme simplifiée. |

### Contre-épreuves par mutation

Treize énoncés faux ont été compilés dans des copies de travail hors du dépôt (`/tmp/session`), une à une, à partir de la version finale des deux fichiers. **Tous sont rejetés** (code 1, erreur à l'endroit muté, aucune autre). Pour sept d'entre eux, la copie prouve en plus la **négation** de l'énoncé muté. Deux lemmes, `refute_somme` et `refute_degre`, en tirent ¬ `Certificat` à partir d'un monôme témoin, et `decide` vérifie ce monôme.

| Mutation | Énoncé faux | Rejet | Négation prouvée |
|---|---|---|---|
| M1 | bloc W Z 9 avec −2 au lieu de −4 dans g[2,2,2] | `decide` : le contrôle rend faux (10,4 s) | oui : coefficient de x₁x₂y₁y₂z₁z₂X₁Y₁Z₁ ≠ 0 (aucun axiome) |
| M2 | W sur ℤ annoncé en degré 8 | `decide` (contrôle et témoin de degré) (10,8 s) | oui : un monôme de degré 9 de g₁₁₁f₁₁₁ a un coefficient non nul |
| M3 | bloc W F2 6 lu sur ℤ au lieu de 𝔽₂ | `decide` (14,7 s) | oui : coefficient constant −1 ≠ 1 |
| M4 | bloc I3 F2 4 lu sur 𝔽₃ | `decide` (14,4 s) | oui : coefficient constant 2 ≠ 1 |
| M5 | obstruction appliquée à 𝔽₂ | `decide` prouve que 2 ≠ 0 est faux dans `Fin 2` (14,6 s) | `obstruction_tombe_F2` (dans le dépôt) |
| M6 | obstruction sans l'hypothèse 2 ≠ 0 | `grind` échoue (14,2 s) | — (fausse sur 𝔽₂) |
| M7 | rang par blocs ≥ r + s + 1 | `omega` échoue (14,4 s) | — |
| M8 | rang par blocs avec +X″P₂ au lieu de −X″P₂ | preuve inachevée (14,2 s) | — |
| M9 | certificat de S donné pour les équations de W complété | `decide` (19,5 s) | — |
| M10 | W₄ sur 𝔽₂ annoncé en degré 7 | `decide` (22,4 s) | oui : monôme de degré 8 de coefficient non nul |
| M11 | g₃₃ = +1 au lieu de −1 dans les multiplicateurs simplifiés de I₃ | `decide` rejette `I3_det_egal` et `I3_Z_degre6` (11,9 s) | oui : coefficient constant ≠ 1 (aucun axiome) |
| M12 | bloc W F2 6 avec x₁²y₁z₁ au lieu de x₁y₁z₁ dans g[1,2,2] | `decide` (14,5 s) | oui : coefficient de x₁³y₁y₂z₁z₂ = 1 ≠ 0 |
| M13 | g₂₂ = +1 au lieu de −1 dans la construction par le déterminant | `decide` rejette `I3_det_egal` (13,0 s) | — |

**M12 est la mutation de principe.** Comme fonctions sur 𝔽₂, x₁²y₁z₁ et x₁y₁z₁ coïncident. Le bloc muté serait donc accepté par toute vérification en points de 𝔽₂. Le contrôle formel le rejette.

Une première série de contre-épreuves, lancée quatre par quatre en parallèle sur la version réunie, a dépassé 20 minutes par fichier et a été arrêtée. La machine saturait. La série séquentielle ci-dessus la remplace.

### Axiomes imprimés

```text
'Cyc96.coeff_hors' depends on axioms: [propext]
'Cyc96.support' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.egal_un' depends on axioms: [propext, Quot.sound]
'Cyc96.deg_borne' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.certificat_de' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.egal_formel' depends on axioms: [propext, Quot.sound]
'Cyc96.mono_length' depends on axioms: [propext]
'Cyc96.un_length' depends on axioms: [propext]
'Cyc96.hzI' depends on axioms: [propext]
'Cyc96.hz2' depends on axioms: [propext]
'Cyc96.W_Z_degre9' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.W_F2_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.W9_reduit_F2_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.I3_F2_degre4' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.I3_det_egal' depends on axioms: [propext, Quot.sound]
'Cyc96.I3_Z_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_zero' does not depend on any axioms
'Cyc96.sumF_succ' does not depend on any axioms
'Cyc96.sumF_congr' depends on axioms: [propext, Quot.sound]
'Cyc96.sumF_nul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_mul_left' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_mul_right' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_neg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_comm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.sumF_delta' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_niveau1' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.deux_ne_zero_de_inverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_F3' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_F5' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_F7' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_F1000003' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.obstruction_tombe_F2' depends on axioms: [propext, Quot.sound]
'Cyc96.tri_blk' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.tri_nul_gauche' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.tri_nul_droite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.tri_congr' depends on axioms: [propext, Quot.sound]
'Cyc96.tri_comb' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.rang_blocs' depends on axioms: [propext, Classical.choice, Quot.sound]

# Temoins.lean (les dix lemmes du cadre recopié donnent les mêmes axiomes que dans Degre.lean)
'Cyc96.Wc_Z_degre9' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.Wc_F2_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.S_Z_degre9' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.S_F2_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.U3_Z_degre9' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.U3_F2_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.W4_Z_degre12' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc96.W4_F2_degre8' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Tous appartiennent au sous-ensemble admis par la recette.

### Cadre Lean

- **Monômes et polynômes.** Un monôme est un vecteur d'exposants `Mono = List Nat`. Un polynôme est une somme formelle `Poly α = List (α × Mono)`, non normalisée.
  - `coeff p m` est la somme des coefficients des termes de `p` dont le monôme est égal à `m`. C'est le coefficient dans le module libre de base les monômes.
  - `pmul` développe tous les produits de termes, en additionnant les exposants (`mmul`). C'est le produit de l'algèbre du monoïde.
  - Aucune évaluation en un point n'intervient. Sur `Fin 2`, x et x² sont les vecteurs (1, …) et (2, …), distincts. La mutation M12 le montre.
- **Coefficients.** α = `Int` pour ℤ, α = `Fin 2` pour 𝔽₂. `Fin 2` a l'addition et la multiplication modulo 2 du cœur de Lean : c'est ZMod 2. Les coefficients entiers des blocs sont envoyés dans 𝔽₂ par `red2` (reste modulo 2).
- **Variables.** V^{(t)}_{a,i} porte le numéro 2(n₁ + ⋯ + n_{t−1}) + (i − 1)·n_t + (a − 1) (`var`, indices comptés depuis 0 dans Lean). `Vf ns t a i` reprend les indices depuis 1. Pour W et I₃, `NomsW` et `NomsI` donnent les noms x_a, X_a, y_b, Y_b, z_c, Z_c du §4.2. Tout monôme a exactement 2(n₁ + ⋯ + n_d) exposants (`mono_length`), comme le monôme 1 (`un_length`).
- **Équations.** `eqn ι ns T J = Q_{1,J} + Q_{2,J} − T_J`, avec Q_{i,J} = Π_t V^{(t)}_{J_t,i} construit par `Qm`. `eqns` les range selon les multi-indices J dans l'ordre lexicographique (`multi`), qui est l'ordre des blocs du texte. Les tenseurs sont des fonctions `List Nat → Int` écrites d'après l'énoncé (`TI`, `TW`, `TS`, `TU3`, `TW4`). W complété utilise `TW` au format 2 × 2 × 3.
- **Certificat.** `Certificat nv D fs gs` réunit quatre clauses :
  - autant de multiplicateurs que d'équations ;
  - ∀ m, coeff(Σ_J g_J f_J) m = δ_{m,1} ;
  - pour tout J et tout m, si coeff(g_J f_J) m ≠ 0, alors deg m ≤ D ;
  - il existe J et m de degré D avec coeff(g_J f_J) m ≠ 0.

  Les deux premières clauses énoncent l'identité dans α[V]. Les deux dernières disent que max_J deg(g_J f_J) = D, le degré d'un produit étant pris sur ses coefficients non nuls, après simplification.
- **Réduction au fini.** `verifCert` est un booléen calculé par `decide`. Le théorème `certificat_de` en déduit la clause universelle « ∀ m » par `coeff_hors` : un monôme absent de la liste a un coefficient nul. Le témoin de degré D est donné explicitement.
- **Sommes et matrices** (blocs II et III). Une somme Σ_{i<n} est `sumF`, définie par récurrence sur `Lean.Grind.CommRing R` (classe du cœur de Lean 4.24, qui couvre ℤ, `Fin n` et tout corps). Une matrice est une fonction `Nat → Nat → R` lue sur un rectangle. `tri m n P M Q i j` est l'entrée (i, j) de P M Q, et `blk` la matrice [[X, Y], [Z, 0]].

## 2. Table des déclarations et correspondance avec la démonstration

### 2.1 Polynômes formels et certificats (cadre)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `egal_formel` | deux listes ayant les mêmes coefficients sur leurs monômes ont les mêmes coefficients partout | cadre | `coeff_hors` |
| `coeff_hors` | un monôme qui n'apparaît dans aucun terme a un coefficient nul | cadre | récurrence |
| `support` | coefficient non nul ⇒ le monôme apparaît dans un terme | cadre | `coeff_hors` |
| `egal_un` | le contrôle booléen `verifUn` donne ∀ m, coeff P m = δ_{m,1} | cadre | `coeff_hors` |
| `deg_borne` | le contrôle booléen `verifDeg` donne : coefficient non nul ⇒ degré ≤ D | cadre | `support` |
| `certificat_de` | `verifCert` et un témoin de degré D donnent `Certificat` | définition du certificat (énoncé) | assemblage |
| `mono_length`, `un_length` | tous les monômes ont 2Σn_t exposants | cadre | `simp` |
| `hzI`, `hz2` | 0 + x = x dans ℤ et dans 𝔽₂ | cadre | `Int.zero_add`, `decide` |

### 2.2 Certificats de base (§4)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `W_Z_degre9` | le bloc « CERTIFICAT W Z 9 » (28 termes) est un certificat de W sur ℤ, de degré exactement 9 | §4.2 | `decide` |
| `W_F2_degre6` | le bloc « CERTIFICAT W F2 6 » (13 termes, g[2,2,2] = 0) est un certificat de W sur 𝔽₂, de degré exactement 6 | §4.4 | `decide` |
| `W9_reduit_F2_degre6` | le bloc de degré 9, réduit modulo 2, est un certificat de W sur 𝔽₂ de degré exactement 6 | §4.2, remarque calculée | `decide` |
| `I3_F2_degre4` | le bloc « CERTIFICAT I3 F2 4 » est un certificat de I₃ sur 𝔽₂, de degré exactement 4 | §4.4 | `decide` |
| `I3_det_egal` | pour chaque J, le multiplicateur construit par le développement 1 = −Σ f_aa − Σ_{a<b}(f_aa f_bb − f_ab f_ba) − det F (premier facteur × reste) a les mêmes coefficients que le multiplicateur simplifié `cI6n` | §4.1 | `decide`, `egal_formel` |
| `I3_Z_degre6` | les multiplicateurs simplifiés forment un certificat de I₃ sur ℤ de degré exactement 6 | §4.1 | `decide` |

Les trois blocs ont été recopiés du fichier de la démonstration par un programme de travail hors dépôt, qui ne fait que transcrire la syntaxe (`X1*Y2*Z2` → `[X 1, Y 2, Z 2]`). Chaque ligne du texte figure en commentaire au-dessus de sa traduction dans [Degre.lean](Degre.lean), ce qui permet de la relire. Pour I₃ sur ℤ, Lean construit les multiplicateurs à partir des équations par `pmul`, sans transcription (`cI6`) :
- g₁₁ = −1 − f₂₂ − f₃₃ − (f₂₂f₃₃ − f₂₃f₃₂) ;
- g₁₂ = f₂₁ + f₂₁f₃₃ − f₂₃f₃₁ ;
- g₁₃ = f₃₁ + f₂₂f₃₁ − f₂₁f₃₂ ;
- g₂₂ = −1 − f₃₃, g₂₃ = f₃₂, g₃₃ = −1 ;
- les autres sont nuls.

Une fois les termes semblables regroupés, ils se réduisent à 15 termes (`gI6n`) : g₁₁, g₁₂ et g₁₃ sont des mineurs 2 × 2 de degré 4, g₂₂ = −x₃y₃ − X₃Y₃, g₂₃ = x₃y₂ + X₃Y₂ et g₃₃ = −1. `I3_det_egal` prouve dans Lean l'égalité formelle des deux familles. `egal_formel` dit que deux listes de termes ayant les mêmes coefficients sur tous les monômes de l'une ou de l'autre ont les mêmes coefficients partout. Un polynôme étant la donnée de ses coefficients, ce sont les mêmes g_J. Le contrôle du certificat porte sur la forme simplifiée, beaucoup plus courte à développer. Lean n'énonce pas que `Certificat` passe d'une écriture à l'autre, car cela demanderait de regrouper les termes d'un produit ; c'est le sens de l'égalité « coefficient par coefficient ».

### 2.3 Obstruction de niveau 1 (proposition 2.1, première preuve)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `sumF_*` (9 lemmes) | sommes finies : congruence, nullité, additivité, scalaires, opposé, échange de deux sommes, découpage, somme contre un symbole de Kronecker | outils | récurrence, `grind` |
| `HypNiveau1` (définition) | C′[K,J] = −C[J,K] ; c_K = Σ_J C[J,K]T_J ; c_K = Σ_J C′[J,K]T_J ; −Σ_J c_J T_J = 1 | les trois familles de monômes du §2 | — |
| `obstruction_niveau1` | sur tout anneau commutatif où 2 ≠ 0, `HypNiveau1` est contradictoire, pour tout N | §2, « 2·TᵀCT = 0 et TᵀCT = −1 » | `sumF_comm`, `grind` |
| `deux_ne_zero_de_inverse` | si 1 ≠ 0 et 2 est inversible, alors 2 ≠ 0 | hypothèse « 2 inversible » | `grind` |
| `obstruction_Z`, `_F3`, `_F5`, `_F7`, `_F1000003` | instances, avec 2 ≠ 0 vérifié par `decide` | corps de la question 3 | `decide` |
| `obstruction_tombe_F2` | sur 𝔽₂, N = 1 et T = c = C = C′ = 1 vérifient les quatre équations | remarque du §4.3 | `decide` |

La preuve de Lean suit celle du texte. Posons A = Σ_K Σ_J C[J,K] T_J T_K. La deuxième équation donne Σ c T = A. La première et la troisième, avec l'échange des deux sommes, donnent Σ c T = −A. La quatrième donne A = −1. D'où 2·(−1) = 0, donc 2 = 0. **Le seul usage de la caractéristique est 2 ≠ 0** : l'énoncé vaut aussi sur ℤ/4, par exemple.

### 2.4 Rang par blocs (lemme 6.1 (d))

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `tri_blk` | P [[X, Y], [Z, 0]] Q se découpe en P_gauche X Q_haut + P_gauche Y Q_bas + P_droite Z Q_haut | multiplication par blocs | `sumF_split`, `simp` |
| `tri_nul_gauche`, `tri_nul_droite`, `tri_congr` | ligne nulle ou colonne nulle donnent 0 ; congruence | outils | `sumF_nul` |
| `tri_comb` | linéarité en la ligne de P | outils | `sumF_comm` |
| `rang_blocs` | si P₁YQ₁ = I_r et P₂ZQ₂ = I_s, alors P M Q = I_{s+r} pour P = [[0, P₂], [P₁, −X″P₂]], Q = [[Q₂, 0], [0, Q₁]] et X″ = P₁XQ₂ | lemme 6.1 (d), matrice N et son inverse | `tri_blk`, `sumF_delta`, `grind` |

Le P de Lean vaut N⁻¹·diag(P₁, P₂), avec N⁻¹ = [[0, I_s], [I_r, −X″]] : c'est la construction du texte, écrite en une seule matrice. Lean range les indices de sortie dans l'ordre (s, r) au lieu de (r, s). L'énoncé est symétrique en r + s = s + r.

### 2.5 Certificats des autres témoins (corollaire 2), dans Temoins.lean

| Nom Lean | Témoin, corps, degré exact | Construction (hors de Lean) |
|---|---|---|
| `Wc_Z_degre9`, `Wc_F2_degre6` | W complété (2 × 2 × 3), ℤ en degré 9, 𝔽₂ en degré 6 | lemme 3.1 depuis W, projection du troisième mode |
| `S_Z_degre9`, `S_F2_degre6` | S (2 × 2 × 3), ℤ en degré 9, 𝔽₂ en degré 6 | lemme 3.1 depuis I₃, aplatissement (12 \| 3), lignes (11), (22), (12), A₁ = M₀⁻¹S_R à coefficients entiers |
| `U3_Z_degre9`, `U3_F2_degre6` | ⟨3⟩ (3 × 3 × 3), ℤ en degré 9, 𝔽₂ en degré 6 | lemme 3.1 depuis I₃, aplatissement (1 \| 23), colonnes (11), (22), (33) |
| `W4_Z_degre12`, `W4_F2_degre8` | W₄ (2⁴), ℤ en degré 12, 𝔽₂ en degré 8 | lemme 3.1 depuis W, forme e₁* sur le mode 4 regroupé avec le mode 1 |

Les multiplicateurs ont été calculés par un programme de travail hors dépôt. Celui-ci applique la construction de la preuve du lemme 3.1, g_J = Σ_b A[b, α(J)] φ(g′_b), aux certificats de base. Pour S et ⟨3⟩ sur ℤ, il part de la forme simplifiée des multiplicateurs de I₃ (`gI6n`). Lean ne contrôle pas cette construction. Il vérifie que la famille obtenue est un certificat formel du témoin, de degré exactement 3d sur ℤ et 2d sur 𝔽₂. Les majorants D ≤ 3d et D ≤ 2d du corollaire 2 sont donc vérifiés sur ces quatre témoins, indépendamment du lemme 3.1. Comme les certificats sur ℤ restent des certificats sur tout corps (§ 3.1, point 6), ils couvrent aussi les corps de la question 3.

## 3. La lacune

### 3.1 Ce que Lean ne contrôle pas

1. **Du certificat aux équations du (II).** Lean n'a ni la graduation par Γ = ℤ^{d×2}/⟨E₁, E₂⟩ (lemme 1.2), ni la réduction à des multiplicateurs équilibrés, ni l'identification des coefficients des monômes Q_{1,K}Q_{2,J}, Q_{i,K} et 1. C'est ce passage qui fait d'un certificat de degré ≤ 3d − 1 une solution de `HypNiveau1`. Le minorant D_F(T) ≥ 3d n'est donc formalisé que dans sa partie algébrique. Le lemme 1.3 et le corollaire 1.4 (D multiple de d, D ≥ 2d) sont dans le même cas.
2. **Le témoin dual « moitié-moitié »** (seconde preuve de la proposition 2.1). Un contrôle fini, pour I₃ sur 𝔽₃ par exemple, demanderait d'énumérer les 455 monômes de degré ≤ 3 en 12 variables et d'évaluer la forme sur 4 095 couples. C'est hors de portée de `decide` dans cette représentation, sans encodage plus compact des monômes.
3. **Le lemme de transport 3.1 en général**, le corollaire 3.2 et la proposition 5.1 (cas A). Lean vérifie les certificats transportés, pas la construction.
4. **Le lemme de la quadrique 4.3.** Seules ses deux conclusions sur 𝔽₂ (les certificats de I₃ et de W) sont vérifiées.
5. **Les §6 à §8** : le lemme 6.1 hors du point (d), les faisceaux 2 × 2 × 2 (lemme 6.2, qui demande un corps algébriquement clos), le rang de W (lemme 6.3), **le lemme de contraction (§7)** et la fin de la preuve (§8). En particulier, **le passage « pas de témoin dual ⇔ certificat »** (lemme 1.1 et théorie des systèmes linéaires) reste hors de Lean.
6. **Le passage de ℤ à un corps F.** Un certificat à coefficients entiers reste un certificat sur F par le morphisme ℤ → F, et son degré ne croît pas. Lean l'établit directement sur 𝔽₂ (`W9_reduit_F2_degre6`), pas en général.
7. **L'équivalence entre « P M Q = I_k » et « rang ≥ k » sur un corps.** C'est un fait classique : un mineur k × k inversible donne P et Q, et réciproquement k = rang I_k ≤ rang M. Elle n'est pas écrite, faute de théorie du rang dans le cœur de Lean.

### 3.2 Ce qu'il faudrait pour un niveau 4

Le cycle ne vise pas le niveau 4, et aucune cible n'est figée. Les chiffres ci-dessous sont des ordres de grandeur sans Mathlib, pas des mesures.
- **Minorant 3d en entier.** Il faudrait formaliser la graduation sur les listes de termes : poids d'un monôme dans ℤ^{d×2}, projection sur la composante de poids 0, et montrer que cette projection commute à `pmul` par une équation homogène. Il faudrait ensuite décrire les monômes équilibrés de bidegré ≤ (1, 1) et identifier les coefficients pour obtenir `HypNiveau1`. Soit 600 à 1 200 lignes. Le (II) servirait tel quel.
- **Majorant en entier.** Il faudrait le lemme 3.1 sur les polynômes formels (substitution, compte des degrés par l'équilibre), soit 400 à 800 lignes, puis le lemme de contraction (§7), qui est de l'algèbre linéaire sur un corps algébriquement clos. Ce dernier est hors de portée raisonnable sans Mathlib.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser. Ce n'est pas une critique complète.

1. **L'obstruction demande seulement 2 ≠ 0.** Le texte conclut « 2 = 0 dans F ». Lean le confirme : la contradiction vient de 2·(−1) = 0, sans division ni intégrité. Le minorant 3d tient donc sur tout anneau commutatif où 2 ≠ 0, ℤ/4 compris, sous réserve du passage 1 du § 3.1.
2. **Le degré « atteint » se lit après simplification.** Dans le bloc de degré 9 réduit modulo 2, les termes de degré 9 ont des coefficients pairs : ils disparaissent sur 𝔽₂, et le degré tombe à 6. `Certificat` mesure le degré sur les coefficients non nuls, ce qui rend compte de cette chute.
3. **Le degré 6 de I₃ sur ℤ n'est pas atteint par tous les monômes du déterminant.** Dans g₁₁f₁₁, le monôme x₂y₂x₃y₃·x₁y₁ s'annule : il apparaît dans f₂₂f₃₃ et dans f₂₃f₃₂, et le mineur 2 × 2 le simplifie. Le témoin de degré 6 retenu par Lean est x₂y₂X₃Y₃·x₁y₁.
4. **Les trois blocs du texte sont justes tels qu'imprimés.** Aucune coquille n'a été trouvée : chaque bloc compile comme certificat, avec le degré annoncé.

## 5. Rejeu

Depuis la racine du projet :

```sh
cd laboratoire/06_LEAN/CYC-0096
../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Degre.lean
../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Temoins.lean
shasum -a 256 Degre.lean Temoins.lean    # 73c23a20…6e2a23, f9778561…20cd54
grep -nE "sorry|admit|native_decide|decide \+kernel|^axiom|^import" Degre.lean Temoins.lean   # aucune occurrence
```

Le contrôle officiel (`labo.py controler-lean`, § 1) enregistre un nouveau reçu à chaque appel. Il n'est à relancer que pour un nouveau contrôle.

## 6. Coût mesuré

- Session du formaliseur : environ 2 h 30 de temps réel sur deux jours, interruption comprise (une limite d'usage a coupé le travail le 11 au soir). Une grande part de ce temps est de l'attente de compilations sur une machine chargée, et environ 80 appels d'outils.
- Compilations finales dans le dépôt : 14,3 s pour Degre.lean et 22,9 s pour Temoins.lean. Contrôle officiel : 14,9 s.
- Contre-épreuves séquentielles : de 10,4 s à 22,4 s chacune, soit environ 3 min 15 au total.
- **Essais abandonnés.**
  - La version qui réunissait les deux fichiers et contrôlait I₃ sur la forme développée du déterminant prenait 72 s sur machine libre. Sous charge, elle a pris de 200 à 303 s, et le contrôle officiel a dépassé son délai de 300 s.
  - Le profil a montré que le temps part dans les `decide` sur les grandes sommes développées. Le contrôle coefficient par coefficient est quadratique en le nombre de termes, et l'élaborateur ne partage pas les sous-calculs.
  - Le remède retenu combine la forme simplifiée de I₃ avec `I3_det_egal`, et la séparation des témoins transportés.
- Programmes de travail, hors dépôt, dans le dossier temporaire de la session : `gen.py` (transcription des blocs), `gen2.py` à `gen4.py` (construction du lemme 3.1, forme simplifiée de I₃), `wit.py` (monômes témoins des contre-épreuves), `mut3.py` (contre-épreuves).
- Aucun téléchargement, aucune requête réseau, aucune opération git.

## 7. Bibliographie

Aucun travail n'est cité ici en dehors de ceux de la démonstration. Les renvois aux lemmes A.1, A.2 et A.5 de Xie 2026 et au certificat déterminantiel de Kunisky et Yu 2026 viennent du texte du rédacteur ; je n'ai lu aucune de ces sources. Aucune ligne de bibliographie n'est donc à ajouter pour ce fichier.

## 8. Condition de réexamen

Rouvrir la formalisation, en figeant d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :
- un cycle vise le niveau 4 pour le minorant 3d. La première étape est alors la graduation (§ 3.2), et `obstruction_niveau1` sert de dernière étape ;
- la critique ou l'audit modifie un bloc de certificat du §4, la définition des équations ou l'ordre des multi-indices. [Degre.lean](Degre.lean) reste valable tant qu'ils sont inchangés ;
- on veut d'autres témoins ou d'autres corps. Il suffit d'ajouter des données et un appel à `certificat_de`. Le coût croît comme le carré du nombre de termes développés de Σ g_J f_J. Au-delà de quelques centaines de termes, il faudra une normalisation triée des monômes, avec sa preuve de correction.
