<!-- CYC-0090, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 7 décembre 2026, contexte neuf, distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0090/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0090.md, en entier), recette 06_LEAN/README.md et RECETTE.txt, modèles de forme 06_LEAN/CYC-0086/formalisation.md et 06_LEAN/CYC-0089, critères 00_GOVERNANCE/QUALITY_GATES.md. Non lus : explorations, confrontation, carte, programmes du rédacteur, expérience de la phase 6, critique, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. -->

# Formalisation du cycle CYC-0090 : identités de clauses, contractions, phase cubique et argument des rôles

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Les six cibles proposées, dans un seul fichier, [Clauses.lean](Clauses.lean). D'abord les majorations (M1) à (M4) et l'écriture 𝒦₂, point par point, avec des coefficients entiers (multipliés par 2 ou 4). Ensuite les contractions de la seconde preuve (Ψ = C₂ ⊗ (3, 4), φ^{⊗3}, Ψ₃) et le lemme 1.6 à trois bits : aucun des 128 polynômes de degré ≤ 2 n'égale δ₀. Puis le cœur combinatoire du théorème 3.3 (étapes 2 à 4), sous une forme abstraite. Trois fonctions T₀, T₁, T₂ sur 𝔽₂² × 𝔽₂³ forment sur chacun des sept plans W de 𝔽₂³ une copie de 𝒦₁ ou de 𝒦₂, dans un ordre quelconque. Alors l'une d'elles a pour tranche x = 0 la fonction ±½(−1)^{δ₀}, qui n'est κ·(−1)^q pour aucun scalaire entier κ ni aucun q de degré ≤ 2. Enfin deux faits finis de la proposition 3.1 : (F1), et le cas 1 par énumération des 2¹¹ polynômes quadratiques sur 𝔽₂⁴. Toutes les preuves finies passent par `decide`, jamais par `native_decide`.

**R(3, 2) = 4 est-il donc démontré formellement ?** Non. Lean ne connaît ni le rang ni les termes élémentaires. Le pivot de la preuve principale, la classification des écritures à trois termes de C₂ ⊗ C₂ (proposition 3.2), entre comme **hypothèse** (`ChaqueCopie`) du théorème des rôles. Le certificat à trois bits de la seconde preuve reste hors de Lean. Le lemme 1.6 n'est vérifié que pour les termes réels (ℓ = 0, scalaire réel). Lean vérifie toutes les identités et tous les calculs finis cités, et le raisonnement qui mène de la classification à la contradiction.

**Quels axiomes ?** Sur les 33 déclarations, 26 n'en emploient aucun. Six emploient `propext` et `Quot.sound`, une (`role_ecriture`) `propext` seul : tous appartiennent au sous-ensemble admis. `labo.py controler-lean` a contrôlé `Cyc90.roles_cubique` et enregistré son reçu.

## Ce que le carnet savait déjà

- **Recherche par les mots** dans `laboratoire/06_LEAN/` (`grep -rliE "quadrati|degré ≤ 2|stabilisat|clause"` et `grep -rlE "xor|\^\^\^"` sur les `*.lean`). Plusieurs formalisations codent 𝔽₂ par des booléens ou des entiers avec xor (cycles 2, 10, 12, 21, 33, 58, 85, 86). Le cycle 88 ([Motif.lean](../CYC-0088/Motif.lean)) traite des polynômes par composantes homogènes, mais sur un anneau commutatif et sans phase. Aucune formalisation ne porte sur une phase quadratique (−1)^q, un terme stabilisateur ou une clause. `memoire.py mots "formalisation Lean phase quadratique"` ne rend aucune fiche pertinente.
- **Recherche par le sens** (`mots_sens.py`, index `~/.cache/second-cerveau/pnp`, k = 8). Question posée : « Quelle formalisation Lean montre qu'une phase cubique n'est pas une phase quadratique sur F2 ? ». Elle rend la fiche du dépôt extérieur `khanukov/p-np2`, la fiche de cadrage du cycle (2026-12-06, section « Témoin »), la fiche 48 sur les profils quadratiques et cubiques, et des veilles OpenAI. Aucune ne contient de formalisation réutilisable ici.
- **Forme reprise** des cycles 86 et 89 : préambule `Init` seul, valeurs entières, décomptes par `decide`, `maxRecDepth` local.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Clauses.lean](Clauses.lean), 437 lignes, SHA-256 `9c887d486d5749e687d2503f75ea782daee39b5683a182f3c78fa2911e940dbe` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, celui que fixe `noyaux.json` |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0090/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Clauses.lean` |
| Résultat | code de sortie 0 sur trois compilations, sorties identiques (33 lignes de `#print axioms`, rien d'autre). Temps réel : 13,8 s, puis 12,6 s et 12,2 s. |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `decide +kernel`, ni `axiom` (contrôle par `grep -nE`, aucune occurrence hors des `#print axioms`) |
| Options | `set_option maxRecDepth 100000` sur deux déclarations (`psi3_vecteur`, `cas1_exhaustif`), pour laisser l'élaborateur dérouler `decide`. Le noyau revérifie chaque terme. |
| Contrôle officiel | `python3 -B laboratoire/labo.py controler-lean --modele-rapporte claude-opus-5-5 CYC-0090 formaliseur-cyc90 "$PWD/.outils/lean-4.24.0-darwin_aarch64/bin/lean" laboratoire/06_LEAN/CYC-0090/Clauses.lean Cyc90.roles_cubique`. Réponse : « Preuve contrôlée par Lean et reçu enregistré. » Reçu : déclaration `Cyc90.roles_cubique`, axiomes `Quot.sound`, `propext`, SHA-256 de la source et du binaire ci-dessus. Aucune cible n'est figée : le reçu ne contient pas de correspondance de cible. |

### Contre-épreuves par mutation

Cinq énoncés faux, compilés dans des copies de travail hors du dépôt, sont tous rejetés : `decide` prouve que la proposition est fausse (code 1).
1. (M1) avec + v⊗v remplacé par − v⊗v.
2. La contraction avec 3 et 4 échangés.
3. L'analogue de `delta_non_quadratique` à deux bits. Il est faux, puisque δ₀ = (1 + x₁)(1 + x₂) y est quadratique.
4. (F1) avec la borne 4 au lieu de 5.
5. `deux_points_determinent` avec le seul point (0, 0). Les valeurs en (0, 0) ne suffisent pas à fixer le rôle.

### Axiomes imprimés

```text
'Cyc90.paire' does not depend on any axioms
'Cyc90.paire_K2' does not depend on any axioms
'Cyc90.quatre_termes' does not depend on any axioms
'Cyc90.quatre_termes_23' does not depend on any axioms
'Cyc90.cinq_termes' does not depend on any axioms
'Cyc90.cinq_termes_variante' does not depend on any axioms
'Cyc90.huit_termes' does not depend on any axioms
'Cyc90.restriction_C3' does not depend on any axioms
'Cyc90.contraction_deux' does not depend on any axioms
'Cyc90.contraction_deux_C2' does not depend on any axioms
'Cyc90.contraction_une' does not depend on any axioms
'Cyc90.psi_vecteur' does not depend on any axioms
'Cyc90.phi_cube' does not depend on any axioms
'Cyc90.psi3_vecteur' does not depend on any axioms
'Cyc90.delta_non_quadratique' does not depend on any axioms
'Cyc90.phase_non_quadratique' does not depend on any axioms
'Cyc90.phase_non_quadratique_scalaire' depends on axioms: [propext, Quot.sound]
'Cyc90.phase_quadratique_deux' does not depend on any axioms
'Cyc90.role_ecriture' depends on axioms: [propext]
'Cyc90.perm_injective' does not depend on any axioms
'Cyc90.deux_points_determinent' does not depend on any axioms
'Cyc90.tranche_phase' depends on axioms: [propext, Quot.sound]
'Cyc90.phi_zero' does not depend on any axioms
'Cyc90.couverture' depends on axioms: [propext, Quot.sound]
'Cyc90.v3_phi' does not depend on any axioms
'Cyc90.phi_injective' does not depend on any axioms
'Cyc90.roles' depends on axioms: [propext, Quot.sound]
'Cyc90.roles_cubique' depends on axioms: [propext, Quot.sound]
'Cyc90.exemple_non_vide' depends on axioms: [propext, Quot.sound]
'Cyc90.F1' does not depend on any axioms
'Cyc90.Z_sept' does not depend on any axioms
'Cyc90.bilineaire' does not depend on any axioms
'Cyc90.cas1_exhaustif' does not depend on any axioms
```

`propext` et `Quot.sound` viennent des instances de décision des quantificateurs existentiels sur `Fin n` et des lemmes de `simp` et `omega` employés dans `phase_non_quadratique_scalaire`. `Classical.choice` n'apparaît nulle part.

### Cadre Lean

- **Points.** Un point de 𝔽₂ⁿ est une suite de n booléens (`true` = 1). Un point de 𝔽₂³ est aussi un triplet `B3 = Bool × Bool × Bool`. Les quantificateurs « pour tout x ∈ 𝔽₂ⁿ » sont n quantificateurs booléens. `decide` les déplie tous, d'où des preuves exhaustives sur 16, 32, 64 ou 512 points.
- **Valeurs.** Les fonctions sont à valeurs dans `Int`. Les coefficients ½ et ¼ disparaissent par multiplication de l'identité par 2 ou par 4. On note `d2`, `C2`, `v2` (deux bits), `d3`, `C3`, `v3` (trois bits) et `ph b` = (−1)^b. `sb f` = f(0) + f(1) est la somme sur une variable.
- **Polynômes de degré ≤ 2 sur 𝔽₂.** Ils sont donnés par leurs coefficients booléens. Sur 𝔽₂³ (`q3`), on compte une constante, trois coefficients linéaires et trois produits, soit 7 coefficients et 2⁷ = 128 polynômes. La consigne parlait de 8 coefficients, mais le compte est 7, et 128 est bien 2⁷. Sur 𝔽₂⁴ (`q4`), on compte 1 + 4 + 6 = 11 coefficients. Comme x² = x sur 𝔽₂, c'est la forme réduite, et toute fonction de degré ≤ 2 s'écrit ainsi.

## 2. Table des déclarations et correspondance avec la démonstration

Toutes les déclarations compilent (code 0). « Aucun » dans la colonne des axiomes veut dire « does not depend on any axioms ».

### 2.1 Majorations (section 2 de la démonstration)

| Nom Lean | Énoncé en mots | Passage | Tactique | Axiomes |
|---|---|---|---|---|
| `paire` | 2·C₂(x)C₂(y) = 1 − 2·d(x)d(y) + v(x)v(y) sur les 16 points de 𝔽₂⁴ | (M1), et 𝒦₁ de la proposition 3.2 | `decide` | aucun |
| `paire_K2` | 2·C₂(x)C₂(y) = 2·d(x)d(y) + v(x) + v(y) | 𝒦₂ de la proposition 3.2 (« que 𝒦₂ soit une écriture se vérifie à la main ») | `decide` | aucun |
| `quatre_termes` | C₃(x)C₃(y) = 1 − δ(x) − δ(y) + δ(x)δ(y) sur les 64 points | (M2) pour (3, 3), cible 3 de la consigne | `decide` | aucun |
| `quatre_termes_23` | même identité pour C₂ ⊗ C₃ (32 points) | (M2) pour (2, 3), donc (3, 2) par échange | `decide` | aucun |
| `cinq_termes` | 4·C₂^{⊗3} = 1 + v(y)v(z) + v(x)v(z) + v(x)v(y) − 4·d(x)d(y)d(z) (64 points) | (M3) | `decide` | aucun |
| `cinq_termes_variante` | 4·C₂^{⊗3} = 4·d⊗d⊗d + 1⊗1⊗v + 1⊗v⊗1 + v⊗1⊗1 + v⊗v⊗v | variante de (M3) | `decide` | aucun |
| `huit_termes` | C₃^{⊗3} = (1 − δ)^{⊗3} sur les 512 points | (M4), forme factorisée de l'inclusion-exclusion | `decide` | aucun |

Pour `huit_termes`, Lean vérifie C₃ = 1 − δ sur chaque bloc et la factorisation. Le développement de (1 − δ)^{⊗3} en huit termes ±δ^{⊗S} est l'algèbre de l'anneau ℤ ; il n'est pas écrit terme à terme. **Non formalisé** : que chaque terme employé soit élémentaire (indicatrice de sous-espace, (−1)^δ quadratique sur 𝔽₂², produits tensoriels), puisque Lean n'a pas la notion de terme. Le fait que (−1)^δ soit une phase quadratique en largeur deux est vérifié séparément (`phase_quadratique_deux`).

### 2.2 Contractions (théorème 4.1, propositions 5.2 et 6.1)

| Nom Lean | Énoncé en mots | Passage | Tactique | Axiomes |
|---|---|---|---|---|
| `restriction_C3` | C₃(x₁, x₂, 0) = C₂(x₁, x₂) | lemme 1.2 (c), instance | `decide` | aucun |
| `contraction_deux` | Σ_{y₂,y₃} C₃(x₁, x₂, 0)·C₃(y₁, y₂, y₃) = C₂(x₁, x₂)·(3 si y₁ = 0, 4 sinon) | théorème 4.1, étape 1, « la même fonction s'obtient à partir de C₃ ⊗ C₃ » (voie de A), cible 4 | `decide` | aucun |
| `contraction_deux_C2` | même somme à partir de C₂ ⊗ C₃ | théorème 4.1, étape 1 | `decide` | aucun |
| `contraction_une` | Σ_{y₃} C₃(x₁, x₂, 0)·C₃(y₁, y₂, y₃) = (1 − d(x₁, x₂))·(2 − d(y₁, y₂)) | seconde contraction de la cible 4 (cible de B, (1 − δ) ⊗ (2 − δ)) | `decide` | aucun |
| `psi_vecteur` | Ψ = (0, 3, 3, 3, 0, 4, 4, 4) dans l'ordre x₁ + 2x₂ + 4y₁ | théorème 4.1, étape 1 | `decide` | aucun |
| `phi_cube` | φ^{⊗3} = (1, 2, 2, 4, 2, 4, 4, 8) | proposition 5.2 | `decide` | aucun |
| `psi3_vecteur` | restriction à x₃ = y₃ = 0 puis somme sur x₂, y₂, w₂, w₃ : Ψ₃ = (3, 6, 6, 12, 4, 8, 8, 16) | proposition 6.1, contraction | `decide`, `maxRecDepth` | aucun |

Ces énoncés vérifient les **valeurs** des fonctions contractées. Ils ne vérifient pas que la contraction ne fait pas croître le rang (lemmes 1.2 à 1.4, corollaire 1.5).

### 2.3 Phase cubique (lemme 1.6, cible 5)

| Nom Lean | Énoncé en mots | Passage | Tactique | Axiomes |
|---|---|---|---|---|
| `delta_non_quadratique` | pour chacun des 128 polynômes q de degré ≤ 2 sur 𝔽₂³, il existe x avec q(x) ≠ δ₀(x) | lemme 1.6, dernière phrase (« δ = q + constante » est impossible), k = 3 | `decide` | aucun |
| `phase_non_quadratique` | (−1)^{δ₀} ≠ ±(−1)^q pour tout q de degré ≤ 2 | lemme 1.6, forme phase, scalaire ±1 | `decide` | aucun |
| `phase_non_quadratique_scalaire` | (−1)^{δ₀} ≠ κ·(−1)^q pour tout κ entier et tout q de degré ≤ 2 | lemme 1.6, scalaire réel (évaluation en 0 : κ = ±1) | `cases`, `simp`, `omega`, puis le précédent | `propext`, `Quot.sound` |
| `phase_quadratique_deux` | v = (−1)^{1 + a + b + ab} sur deux bits | lemme 1.6, cas k ≤ 2 | `decide` | aucun |

**Ce qui manque au lemme 1.6.** La démonstration part d'un multiple κ(−1)^δ d'un terme complexe c·1_A·i^ℓ·(−1)^q. Elle en déduit A plein (support), c/κ réel (valeur en 0), ℓ = 0 (i^ℓ réel en tout point), puis δ = q + constante. Lean vérifie la dernière étape et le cas d'un scalaire entier. Les réductions « A plein, ℓ = 0, scalaire réel » demandent les nombres complexes et ne sont pas écrites. Le cas k > 3 se ramène à k = 3 en posant x₄ = … = x_k = 0, ce qui n'est pas écrit non plus. Le corollaire 3.4 n'a besoin que de k = 3.

### 2.4 Argument des rôles (théorème 3.3, étapes 2 à 4 ; cible 6)

Objets. `terme t r` donne les six termes du tableau de la section 3.3, multipliés par 2 : t = `false` pour 𝒦₁ (rôles −2·δ⊗δ, 1⊗1, v⊗v), t = `true` pour 𝒦₂ (2·δ⊗δ, v⊗1, 1⊗v). `perm p` parcourt les six permutations de {0, 1, 2}. Une configuration `role t p j` attribue à l'indice j le terme de rôle `perm p j` du type t. `base w` donne une base de chacun des sept plans linéaires de 𝔽₂³, et `phi w` l'identification φ_W : V₂ → W, u ↦ u₁a ⊕ u₂b. Enfin `ChaqueCopie T` est l'hypothèse sur trois fonctions T₀, T₁, T₂ : V₂ × 𝔽₂³ → ℤ (valeurs ×2) : pour chaque plan W, il existe un type t et un ordre p tels que T_j(x, φ_W(u)) = `role t p j x u` pour tous j, x, u.

| Nom Lean | Énoncé en mots | Passage | Tactique | Axiomes |
|---|---|---|---|---|
| `role_ecriture` | chacune des 12 configurations somme à 2·F | proposition 3.2 (𝒦₁, 𝒦₂ sont des écritures), contrôle de la table | `decide` | `propext` |
| `perm_injective` | les six `perm p` sont injectives | « ensembles de fonctions » : l'ordre est une bijection | `decide` | aucun |
| `deux_points_determinent` | si deux configurations ont, indice par indice, les mêmes valeurs en (0, 0) et en (x₀, 0), avec x₀ = (1, 0), elles ont les mêmes termes partout | étapes 2 et 3 : le multiensemble en (0, 0) fixe le type, la valeur −½ en (x₀, 0) fixe le rôle | `decide` | aucun |
| `tranche_phase` | dans toute configuration, un indice j a pour tranche x = 0 la fonction ±(−1)^{δ₀(u)} (×2) | étape 4, lecture du tableau (tranche de ½v⊗v ou de ½·1⊗v) | `decide` | `propext`, `Quot.sound` |
| `phi_zero` | φ_W(0) = 0 | (0, 0) et (x₀, 0) sont dans toutes les copies | `decide` | aucun |
| `couverture` | tout y ∈ 𝔽₂³ est dans un des sept plans | étape 4, « tout y appartient à un sous-espace W de dimension 2 » | `decide` | `propext`, `Quot.sound` |
| `v3_phi` | (−1)^{δ₀} sur 𝔽₂³ lue par φ_W est (−1)^{δ₀} sur V₂ | étape 1, « δ et v de Y restreintes à W » | `decide` | aucun |
| `phi_injective` | chaque φ_W est injective | W est bien un plan, φ_W une bijection sur W | `decide` | aucun |
| `roles` | sous `ChaqueCopie T`, il existe j et un signe s avec T_j(0, y) = s·(−1)^{δ₀(y)} (×2) pour tout y ∈ 𝔽₂³ | théorème 3.3, étapes 2 à 4, k = 3 | preuve écrite (`obtain`, `rw`) sur les lemmes finis | `propext`, `Quot.sound` |
| `roles_cubique` | sous `ChaqueCopie T`, il existe j tel que y ↦ T_j(0, y) n'est κ·(−1)^{q(y)} pour aucun κ entier et aucun q de degré ≤ 2 | théorème 3.3, conclusion par le lemme 1.6, version réelle | preuve écrite, `calc` | `propext`, `Quot.sound` ; **contrôlé par `labo.py controler-lean`** |
| `exemple_non_vide` | `ChaqueCopie` est satisfaite par T = (−2·d⊗δ₀, 1, v⊗(−1)^{δ₀}) | non-vacuité de l'hypothèse | `decide` | `propext`, `Quot.sound` |

**Lecture de la preuve Lean de `roles`.** On prend la configuration (t, p) du plan 0, et l'indice j que `tranche_phase` lui associe. Soit y ∈ 𝔽₂³, et soit W un plan qui le contient (`couverture`), de configuration (t′, p′). Les points (0, 0) et (x₀, 0) sont dans les deux copies (`phi_zero`), donc les deux configurations y coïncident indice par indice. Par `deux_points_determinent`, elles coïncident partout. Donc T_j(0, y) = T_j(0, φ_W(u)) = `role t p j 0 u` = s·v(u) = s·(−1)^{δ₀(y)} (`v3_phi`). C'est la preuve du texte, à une nuance près. Le texte fixe d'abord le type par le multiensemble en (0, 0) (étape 2), puis le rôle par la valeur −½ en (x₀, 0) (étape 3). La version Lean emploie un fait fini un peu plus fort : la paire de valeurs ((0, 0), (x₀, 0)) distingue les six termes. Les deux paires (−2, 0) et (2, 0) des termes ∓δ⊗δ diffèrent, ainsi que (1, 1), (1, −1), (−1, 1) et (−1, −1).

**Ce que `ChaqueCopie` encode, et ce qu'il n'encode pas.**
- Dans le texte, l'hypothèse est la conclusion de l'étape 1. Pour chaque plan W et chaque identification φ_W, l'ensemble {T_j ∘ (id × φ_W)} est 𝒦₁ ou 𝒦₂. Lean ne demande qu'**une** identification par plan, ce qui affaiblit l'hypothèse et renforce donc le théorème. L'invariance des six termes par GL(2, 2) × GL(2, 2) n'est pas nécessaire en Lean.
- Les valeurs entières (×2) ne restreignent rien. Dans le texte, T_j est à valeurs complexes. Mais sous l'hypothèse, T_j vaut sur chaque copie un terme du tableau, donc une valeur de ½ℤ. Comme les copies couvrent V₂ × 𝔽₂³ (`couverture`), 2T_j est partout entier.
- L'**étape 1 elle-même** n'est pas formalisée. Elle demande la restriction d'un terme élémentaire (lemme 1.2), le fait qu'aucune restriction ne s'annule (proposition 3.1) et la classification (proposition 3.2).
- `exemple_non_vide` montre que l'hypothèse n'est pas contradictoire à elle seule. La contradiction du théorème 3.3 vient de l'élémentarité de la tranche, c'est-à-dire du lemme 1.6. C'est exactement ce que dit la démonstration : la tranche d'un terme est un multiple de terme (lemme 1.2), alors qu'elle vaut ±½(−1)^δ.
- Le théorème est écrit pour k = 3. Le passage à k ≥ 3 n'est pas écrit, et le corollaire 3.4 n'en a pas besoin.

### 2.5 Faits finis de la proposition 3.1 (hors des cibles demandées)

| Nom Lean | Énoncé en mots | Passage | Tactique | Axiomes |
|---|---|---|---|---|
| `F1` | tout hyperplan affine {α·x + β·y = c}, (α, β) ≠ 0, contient au plus 5 points de Z | (F1) | `decide` | aucun |
| `Z_sept` | Z a 7 points | définition de Z | `decide` | aucun |
| `bilineaire` | aucune matrice B ∈ 𝔽₂^{2×2} ne vérifie xᵀBy = 1 pour tous x, y non nuls | cas 1, dernière ligne | `decide` | aucun |
| `cas1_exhaustif` | aucun des 2¹¹ polynômes de degré ≤ 2 sur 𝔽₂⁴ ne vaut 0 sur Z et 1 sur P | cas 1, après ℓ = 0 : φ = (−1)^{q′} vaut 1 sur Z et −1 sur P | `decide`, `maxRecDepth` | aucun |

`cas1_exhaustif` contrôle par énumération la conclusion que le texte tire de la décomposition q′ = Q₁ + Q₂ + xᵀBy. Il ne couvre pas les étapes complexes du cas 1 (quotient ψ = g₁/g₂, normalisation, ℓ = 0). (F2) et le cas 2 (comptage sur les sous-espaces affines) ne sont pas formalisés.

## 3. La lacune

### 3.1 Ce que Lean ne contrôle pas

1. **La définition du rang et des termes élémentaires.** Lean n'a ni 1_A·i^ℓ·(−1)^q avec A affine, ni ℂ, ni le rang R. Les lemmes 1.1 à 1.5 (règle de i, restriction, produit, somme sur une variable, contraction) ne sont pas formalisés. En particulier, rien ne garantit en Lean que les contractions vérifiées en 2.2 ne font pas croître le rang.
2. **L'ensemble des termes.** L'énumération des 36 720 termes de 𝔽₂⁴ et des 1 080 termes de 𝔽₂³, et sa conformité à la définition, ne sont pas en Lean.
3. **La classification** (proposition 3.2) : 𝒦₁ et 𝒦₂ sont les seules écritures à trois termes de C₂ ⊗ C₂. Elle entre comme hypothèse `ChaqueCopie` de `roles` et de `roles_cubique`. Lean ne vérifie que la partie facile : 𝒦₁ et 𝒦₂ sont des écritures (`paire`, `paire_K2`, `role_ecriture`).
4. **Les certificats exhaustifs** : R(Ψ) ≥ 4 (théorème 4.1), R(φ^{⊗3}) ≥ 4 (proposition 5.2), R(Ψ₃) ≥ 5 (proposition 6.1), ainsi que les lemmes 1.7 (réduction modulo P) et 1.8 (collisions) qui fondent leur complétude.
5. **La preuve par les supports** (proposition 3.1). Seuls (F1), la fin du cas 1 et l'énoncé exhaustif `cas1_exhaustif` sont vérifiés. (F2), le cas 2 et les étapes complexes du cas 1 restent sur papier.
6. **Le lemme 1.6 sur ℂ.** Seule la version réelle (scalaire entier, ℓ = 0) est vérifiée. Les réductions « A plein, c/κ réel, ℓ = 0 » ne le sont pas.
7. **L'étape 1 du théorème 3.3** (restriction aux copies X × W, et aucune restriction nulle), la proposition 5.1 (R(2, 3) ≥ 4 par la classification) et la généralisation à k ≥ 3.

### 3.2 Ce qu'il faudrait pour un niveau 4

Les estimations suivantes sont des ordres de grandeur pour Lean 4 sans Mathlib, puisque la recette interdit de télécharger des paquets. Ce ne sont pas des mesures.

- **Énoncé à figer** (avec `labo.py figer-cible`, dans un futur cycle, avant la démonstration). La forme la plus sobre évite ℂ. On code une valeur de ℤ[i] par deux entiers, et un terme par ses paramètres : un sous-espace affine de 𝔽₂⁵ donné par une base échelonnée et un translaté, une forme ℓ, un polynôme q. L'énoncé dit alors : pour tous termes g₁, g₂, g₃ sur 𝔽₂⁵ et tous coefficients c₁, c₂, c₃ de ℚ(i), Σ c_j g_j ≠ C₃ ⊗ C₂. Il faut ensuite un lemme qui passe de ℂ à ℚ(i). Une dépendance linéaire entre vecteurs à coefficients dans ℤ[i] existe sur ℂ si et seulement si elle existe sur ℚ(i). Ce lemme demande un peu d'algèbre linéaire (élimination de Gauss) : 300 à 600 lignes sans Mathlib.
- **Voie par la preuve principale.** Formaliser les termes et les lemmes 1.1 à 1.3 (500 à 900 lignes) et la proposition 3.1 par les supports (400 à 800 lignes). Il reste la classification, le vrai coût. Il s'agit de 25 245 premiers termes, de 36 720 candidats et de clés de droites dans des quotients de dimension ≤ 14 sur 𝔽_P. Le rédacteur mesure 6 096 s de calcul en Python. Le noyau de Lean évalue `decide` des ordres de grandeur plus lentement qu'un programme compilé. Ce calcul est hors de portée de `decide` et demanderait `native_decide`, qui ajoute l'axiome `Lean.ofReduceBool`, que la recette refuse. La seule voie admise est un **certificat vérifiable** : pour chaque paire (g₁, classe de κ₁), un témoin court que le noyau contrôle. Sa taille et son temps de contrôle restent à mesurer. Ou bien la preuve à la main de la classification, que la démonstration signale comme manquante (section 10).
- **Voie par la seconde preuve.** C'est l'objet le plus petit : 1 080 termes sur 8 points. Il faut formaliser le lemme 1.4 (somme sur une variable, trois cas, avec le facteur 1 + i), soit 600 à 1 000 lignes. Il faut ensuite le certificat R(Ψ) ≥ 4 : 1 080 premiers termes × 1 080 candidats, soit environ 1,2 million de clés de droites dans des quotients de dimension ≤ 6. Par `decide`, cela dépasse très probablement le budget du noyau (le rédacteur mesure 5,2 s en Python). Un certificat par paires, compressé par les symétries affines, pourrait tenir. C'est la voie la plus courte vers le niveau 4 pour R(3, 2) = 4, et elle couvre R(C_j ⊗ C_k) ≥ 4 par restriction.
- **Ce qui est déjà prêt.** Les pièces de ce fichier en forment la couche finie. Les identités et les contractions serviraient telles quelles. Le théorème `roles` deviendrait un lemme de la voie principale dès que l'étape 1 serait démontrée.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser. Ce n'est pas une critique complète.

1. **Les étapes 2 et 3 du théorème 3.3 tiennent, et un fait plus simple les résume.** Les six termes de 𝒦₁ ∪ 𝒦₂ ont des paires de valeurs ((0, 0), (x₀, 0)) deux à deux distinctes (`deux_points_determinent`). Un seul point ne suffit pas : la mutation 5 est rejetée, puisque ½·1⊗1 et ½·v⊗v valent tous deux ½ en (0, 0).
2. **L'hypothèse de l'étape 1 n'est pas contradictoire à elle seule** (`exemple_non_vide`). Toute la force de la minoration passe par l'élémentarité de la tranche, donc par le lemme 1.6 et par le lemme 1.2 appliqué à y ↦ (0, y). C'est cohérent avec la section 9 de la démonstration (« lemme 1.6, le seul obstacle de la preuve principale »).
3. **Une seule identification par plan suffit.** L'invariance par GL(2, 2) × GL(2, 2) affirmée à l'étape 1 est juste (la table ne dépend que de « x = 0 ou non »). Elle n'est pas nécessaire si l'on fixe une identification par plan, comme en Lean.
4. **La valeur 3 = 2² − 1 de la seconde preuve** est vérifiée (`contraction_deux`, `contraction_deux_C2`, `psi_vecteur`), ainsi que la cible de B, (1 − δ) ⊗ (2 − δ) (`contraction_une`).
5. **Le cas 1 de la proposition 3.1 se contrôle aussi par énumération** (`cas1_exhaustif`) : aucun polynôme quadratique sur 𝔽₂⁴ ne sépare Z de P. Cela recoupe l'argument bilinéaire du texte (`bilineaire`).

## 5. Rejeu

Depuis la racine du projet :

```sh
cd laboratoire/06_LEAN/CYC-0090
../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Clauses.lean
shasum -a 256 Clauses.lean    # 9c887d48…40dbe
grep -nE "sorry|admit|native_decide|decide \+kernel|^axiom" Clauses.lean   # aucune occurrence
cd ../../..
python3 -B laboratoire/labo.py controler-lean CYC-0090 formaliseur-cyc90 "$PWD/.outils/lean-4.24.0-darwin_aarch64/bin/lean" laboratoire/06_LEAN/CYC-0090/Clauses.lean Cyc90.roles_cubique
```

La dernière commande enregistre un nouveau reçu ; elle n'est à relancer que pour un nouveau contrôle officiel.

## 6. Condition de réexamen

Rouvrir la formalisation, en figeant d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :
- un cycle vise le niveau 4 pour R(3, 2) = 4 ou pour le corollaire 3.4 (voie de la seconde preuve recommandée, section 3.2) ;
- une preuve à la main de la classification (proposition 3.2) est écrite. `roles` en fournit alors la suite, et seule l'étape 1 resterait à formaliser ;
- la critique ou l'audit modifie le tableau de la section 3.3, les contractions ou le lemme 1.6. [Clauses.lean](Clauses.lean) reste valable tant que 𝒦₁ et 𝒦₂ sont les écritures du tableau.
