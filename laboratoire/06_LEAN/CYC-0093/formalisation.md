<!-- CYC-0093, formaliseur. Session Claude (Opus 5.5, claude-opus-5-5), 8 décembre 2026, contexte neuf, distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0093/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0093.md, sections 0 à 3.4, plus les passages qui citent la restriction de matrice et l'ensemble sans arc), recette 06_LEAN/README.md, modèle de forme 06_LEAN/CYC-0089/formalisation.md et Potentiel.lean. Non lus : explorations, confrontation, carte, critique, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. -->

# Formalisation du cycle CYC-0093 : ensemble sans cycle élargi, potentiel, colonnes libres et protection de la partition

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Le cœur combinatoire du lemme 1, dans [SansCycle.lean](SansCycle.lean). Dans un cadre abstrait (étiquettes, horaires, relation « proche », clé ψ dans un ordre strict), ψ ∘ a croît strictement le long des arcs qui partent de U(ψ), donc U(ψ) n'a aucun cycle orienté. Le corollaire 2 (potentiel) en est un cas particulier. Le passage au rang va plus loin qu'au cycle 89 : pour toute M admissible, sur **tout anneau commutatif** (ℚ et ℤ compris), les colonnes de I − M indexées par une liste d'étiquettes distinctes de U(ψ) sont linéairement indépendantes ; l'ordre topologique est construit dans la preuve, il n'est plus supposé. Même conclusion pour un ensemble S × T sans arc. Enfin le cœur déterministe du lemme 13 (ii) : si w₀ est le premier point de B(x, β + ρ) et dist(x, w₀) ≤ β − ρ, toute la boule B(x, ρ) est rattachée à w₀ ; avec l'enchaînement qui en tire u ∈ U(ψ) au théorème 14.

**Le lemme 1 et le théorème 14 sont-ils donc démontrés formellement ?** Pas en entier. Lean ne définit pas le rang : le pas « k colonnes libres ⟹ rang ≥ k » reste hors de Lean (c'est la définition du rang sur un corps). Toute la partie probabiliste est hors de Lean : la moyenne sur les tirages, la loi uniforme du premier point, Jensen, et « un tirage atteint la moyenne ».

**Quels axiomes ?** `propext`, `Quot.sound` et `Classical.choice`, tous dans le sous-ensemble admis. Les énoncés de graphe (`arc_croit`, `sans_cycle`) n'emploient aucun axiome. `Classical.choice` vient de `grind` (identités d'anneau) et d'un raisonnement par l'absurde (M[m, w] ≠ 0 ⟹ arc). Ni `sorry`, ni `axiom`, ni `native_decide`.

## Ce que le carnet savait déjà

- **Recherche par les mots** dans `laboratoire/06_LEAN/` (`grep -rlE "Grind.CommRing|Rattache|partition|Atteint|TransGen"` sur les `*.lean`). Le cycle 88 ([Motif.lean](../CYC-0088/Motif.lean)) emploie déjà la classe `Lean.Grind.CommRing` du cœur pour un anneau commutatif quelconque : forme reprise ici. Aucune partition métrique ni clôture transitive formalisée ailleurs ; les « partitions » des cycles 58 et 65 sont des partitions de listes booléennes, sans rapport.
- **Cycle 89** ([formalisation](../CYC-0089/formalisation.md), [Potentiel.lean](../CYC-0089/Potentiel.lean)) : potentiel sur des mots de Hamming, `noyau_triangulaire` sur ℤ avec une suite **donnée** rangée par φ décroissant. Ses deux restes ouverts n° 2 (coefficients rationnels, autre corps) et n° 4 (extraction de l'ordre) sont levés ici pour la forme « colonnes libres ». Le reste n° 1 (définition du rang) demeure.
- Pas de recherche par le sens : la consigne limitait les lectures à l'énoncé, à la démonstration et aux conventions Lean.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [SansCycle.lean](SansCycle.lean), 483 lignes, SHA-256 `af027cb44659bf78d6029eab28e37967122c54ecde79c13449f7cb06cd1ca62b` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, le même qu'aux cycles 83 à 89 |
| Bibliothèques | aucune importation : le préambule `Init` seul (pas de Mathlib) |
| Commande | depuis `laboratoire/06_LEAN/CYC-0093/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true SansCycle.lean` |
| Résultat | code de sortie 0 sur trois compilations successives ; la sortie ne contient que les lignes de `#print axioms`. Temps réel : 6,29 s, 3,95 s, 1,64 s. |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `decide +kernel`, ni `axiom` (contrôle par `grep -nE`, aucune occurrence) |
| Tactiques notables | `omega` (arithmétique entière), `grind` (identités d'anneau commutatif : 0·x = 0, (1 − 0)·x = x, x + 0 = x) ; chaque terme est revérifié par le noyau |
| Contrôle officiel | `labo.py controler-lean` **non lancé**, comme au cycle 89 : aucune cible n'est figée, le cycle vise le niveau 3, et la commande exige la phase 7 et dépose une pièce dans la base. La direction peut la lancer si elle le souhaite. |

### Axiomes imprimés

Sortie exacte :

```text
'Cyc93.fort_dans_U' does not depend on any axioms
'Cyc93.arc_croit' does not depend on any axioms
'Cyc93.atteint_croit' does not depend on any axioms
'Cyc93.sans_cycle' does not depend on any axioms
'Cyc93.diagonale_exclue' does not depend on any axioms
'Cyc93.potentiel_dans_U' depends on axioms: [propext, Quot.sound]
'Cyc93.somme_nulle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.somme_seul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.somme_erase' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.existe_maximal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.colonnes_independantes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.colonnes_libres' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.colonnes_U' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.colonnes_potentiel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.colonnes_produit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.produit_sans_arc' does not depend on any axioms
'Cyc93.admissible_restreinte' does not depend on any axioms
'Cyc93.idMoins_restreinte' does not depend on any axioms
'Cyc93.colonnes_U_rat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.colonnes_U_int' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc93.protection' depends on axioms: [propext, Quot.sound]
'Cyc93.rattache_unique' does not depend on any axioms
'Cyc93.diametre_morceau' depends on axioms: [propext, Quot.sound]
'Cyc93.separation' depends on axioms: [propext, Quot.sound]
'Cyc93.protection_donne_U' depends on axioms: [propext, Quot.sound]
'Cyc93.plage_theoreme14' depends on axioms: [propext, Quot.sound]
```

## 2. Correspondance avec la démonstration

| Énoncé de la démonstration | Théorème Lean | Statut |
|---|---|---|
| Lemme 1 : arc u → w entre éléments de U(ψ) ⟹ ψ(a_w) > ψ(a_u) | `arc_croit` (seul u ∈ U est requis) | compilé, aucun axiome |
| Lemme 1 : aucun cycle orienté dans U(ψ) | `atteint_croit`, `sans_cycle` | compilé, aucun axiome |
| Lemme 1, forme forte de C ⟹ forme restreinte à A(X) | `fort_dans_U` | compilé, aucun axiome |
| Lemme 1 : M[u, u] = 0 pour u ∈ U(ψ) | `diagonale_exclue` (découle de la seule condition d'ordre) | compilé, aucun axiome |
| Lemme 1 : rang(I_X − M) ≥ \|U(ψ)\|, sur tout corps | `colonnes_independantes`, `colonnes_libres`, `colonnes_U` ; instances `colonnes_U_rat`, `colonnes_U_int` | compilé jusqu'à « colonnes libres » ; propext, Quot.sound, Classical.choice |
| Corollaire 2 : U_φ ⊂ U(φ), φ lipschitzienne sur S(X) seulement | `potentiel_dans_U` | compilé ; propext, Quot.sound |
| Corollaire 2 : c_X(R) ≥ \|U_φ\| | `colonnes_potentiel` | compilé jusqu'à « colonnes libres » |
| Ensemble S × T sans arc (dist(t, s) ≥ R) | `produit_sans_arc`, `colonnes_produit` | compilé |
| Restriction d'une matrice admissible (théorème 29 (iii)) | `admissible_restreinte`, `idMoins_restreinte` | compilé, aucun axiome |
| Lemme 13 (ii), partie déterministe | `protection` | compilé ; propext, Quot.sound |
| Unicité du rattachement (ordre π injectif) | `rattache_unique` | compilé, aucun axiome |
| Lemme 13 (i) : diamètre d'un morceau ≤ 2β | `diametre_morceau` | compilé |
| Théorème 14 : a et d dans deux morceaux distincts | `separation` (si dist(a, d) > 2β) | compilé |
| Théorème 14 : l'événement donne u ∈ U(ψ) | `protection_donne_U` | compilé |
| Théorème 14 : R ≤ 1 + m_s/4 et m_s ≥ 1 ⟹ R ≤ m_s | `plage_theoreme14` | compilé |
| Lemme 13 (ii) inégalité de probabilité, (iii), théorème 14 en moyenne, théorème 4, lemmes 3, 5, 6, … | — | **non formalisé** |

## 3. Énoncés Lean et traduction

Cadre commun : `E` type des étiquettes (l'ensemble X), `H` type des horaires, `a d : E → H`, `proche : H → H → Prop` (« dist ≤ R − 1 »), `ψ : H → β`, `lt` un ordre strict sur β (hypothèses `trans` et `irrefl`). `Arc a d proche u w := proche (d u) (a w)`.

**U(ψ).**

```lean
def DansU (a d : E → H) (proche : H → H → Prop) (lt : β → β → Prop) (ψ : H → β) (u : E) : Prop :=
  ¬ proche (a u) (d u) ∧ ∀ w : E, proche (d u) (a w) → lt (ψ (a u)) (ψ (a w))
```

u ∈ U(ψ) si a_u n'est pas proche de d_u et si ψ(a_u) < ψ(a_w) pour toute étiquette w dont l'horaire de départ est proche de d_u. C'est la condition sur B(d_u, R − 1) ∩ A(X) de la démonstration. `DansUFort` est la forme de C (tout horaire y proche de d_u) ; `fort_dans_U` : la forme forte entraîne la forme restreinte.

**Croissance et absence de cycle.**

```lean
theorem arc_croit (hu : DansU a d proche lt ψ u) (h : Arc a d proche u w) : lt (ψ (a u)) (ψ (a w))
theorem atteint_croit (trans : ∀ x y z, lt x y → lt y z → lt x z)
    (h : Atteint (ArcU a d proche lt ψ) u w) : lt (ψ (a u)) (ψ (a w))
theorem sans_cycle (trans : …) (irrefl : ∀ x, ¬ lt x x) (u : E) :
    ¬ Atteint (ArcU a d proche lt ψ) u u
```

`ArcU` est l'arc entre deux éléments de U(ψ), `Atteint` la clôture transitive (chemins d'au moins un arc). Traduction : ψ ∘ a croît strictement le long de tout chemin de U(ψ), donc aucun chemin de U(ψ) ne revient à son départ. Les boucles u → u sont aussi exclues.

```lean
theorem diagonale_exclue (irrefl : ∀ x, ¬ lt x x)
    (h : ∀ w : E, proche (d u) (a w) → lt (ψ (a u)) (ψ (a w))) : ¬ proche (d u) (a u)
```

La condition d'ordre seule interdit que a_u soit proche de d_u (prendre w = u).

**Potentiel.**

```lean
def ProcheR (dist : H → H → Nat) (R : Nat) (x y : H) : Prop := dist x y + 1 ≤ R
def Lip (S : H → Prop) (dist : H → H → Nat) (φ : H → Int) : Prop :=
  ∀ x y, S x → S y → φ x - φ y ≤ (dist x y : Int) ∧ φ y - φ x ≤ (dist x y : Int)
theorem potentiel_dans_U (hS : ∀ u, S (a u) ∧ S (d u)) (hφ : Lip S dist φ)
    (hu : φ (a u) + R ≤ φ (d u)) : DansU a d (ProcheR dist R) (· < ·) φ u
```

Si φ est entière et 1-lipschitzienne sur une partie S qui contient tous les horaires de X, et si φ(d_u) − φ(a_u) ≥ R, alors u ∈ U(φ) pour « proche » = dist ≤ R − 1. La distance est quelconque (à valeurs entières) : ni symétrie ni inégalité triangulaire ne servent.

**Colonnes libres (passage au rang).**

```lean
def somme (l : List E) (f : E → K) : K          -- Σ_{w ∈ l} f(w)
def IdMoins (M : E → E → K) (x w : E) : K := (if x = w then 1 else 0) - M x w
def Admissible (arc : E → E → Prop) (M : E → E → K) : Prop := ∀ u w, M u w ≠ 0 → arc u w

theorem colonnes_independantes [DecidableEq E] [Lean.Grind.CommRing K]
    (arc : E → E → Prop) (lt : β → β → Prop) (trans : …) (irrefl : …)
    (cle : E → β) (M : E → E → K) (hM : Admissible arc M) :
    ∀ (n : Nat) (l : List E), l.length = n → l.Nodup →
      (∀ u ∈ l, ∀ w ∈ l, arc u w → lt (cle u) (cle w)) →
      ∀ c : E → K, (∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) →
        ∀ w ∈ l, c w = 0
```

Soit K un anneau commutatif, l une liste d'étiquettes distinctes et une clé à valeurs dans un ordre strict qui croît strictement le long de tout arc entre deux éléments de l (boucles comprises). Pour toute M admissible, la sous-matrice principale de I − M sur l a un noyau nul. Preuve : on prend un élément m de clé maximale ; la ligne m de I − M sur l vaut 1 en m et 0 ailleurs ; donc c(m) = 0 ; on retire m et on recommence. L'ordre topologique est ainsi construit, pas supposé.

- `colonnes_libres` : même conclusion quand la combinaison s'annule sur toutes les lignes ; c'est l'indépendance linéaire des colonnes de I − M indexées par l.
- `colonnes_U` : cas l ⊂ U(ψ), avec cle = ψ ∘ a (via `arc_croit`).
- `colonnes_potentiel` : cas l ⊂ U_φ.
- `colonnes_produit` : cas l ⊂ S × T avec dist(t, s) ≥ R pour s ∈ S, t ∈ T (ordre vide, aucun arc).
- `colonnes_U_rat`, `colonnes_U_int` : instances K = ℚ (`Rat`, corps de l'énoncé) et K = ℤ.

**Restriction.**

```lean
def restreinte (Y : E → Prop) [DecidablePred Y] (M : E → E → K) (u w : E) : K :=
  if Y u ∧ Y w then M u w else 0
theorem admissible_restreinte (hM : Admissible arc M) : Admissible arc (restreinte Y M)
theorem idMoins_restreinte (hx : Y x) (hw : Y w) : IdMoins (restreinte Y M) x w = IdMoins M x w
```

La restriction d'une matrice admissible à une partie reste admissible, et I − (restriction) coïncide avec I − M sur cette partie.

**Protection (lemme 13 (ii), partie déterministe).**

```lean
def Rattache (dist : P → P → Int) (π : P → Nat) (β : Int) (y w : P) : Prop :=
  dist y w ≤ β ∧ ∀ w', dist y w' ≤ β → π w ≤ π w'
theorem protection (dist) (symm : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z) (π : P → Nat) (β ρ : Int) (x w₀ : P)
    (hpremier : ∀ w', dist x w' ≤ β + ρ → π w₀ ≤ π w')
    (hproche : dist x w₀ ≤ β - ρ) :
    ∀ y, dist x y ≤ ρ → Rattache dist π β y w₀
```

y est rattaché à w si w est à distance ≤ β de y et vient le premier (rang π minimal) parmi ces points. Si w₀ vient le premier parmi les points de B(x, β + ρ) et si dist(x, w₀) ≤ β − ρ, tout y de B(x, ρ) est rattaché à w₀.

- `rattache_unique` : si π est injectif, le centre de rattachement est unique.
- `diametre_morceau` : deux points rattachés au même centre sont à distance ≤ 2β.
- `separation` : si dist(a, d) > 2β, a et d ont des centres distincts.
- `protection_donne_U` : avec `cen y` le centre de y, κ le rang des morceaux et ψ = κ ∘ cen, si w₀ vérifie les hypothèses de `protection` en x = d_u, si κ(cen a_u) < κ(w₀) et si dist(a_u, d_u) > ρ, alors u ∈ U(ψ) (forme forte) pour « proche » = dist ≤ ρ, ρ = R − 1.
- `plage_theoreme14` : pour des entiers 1 ≤ R, 1 ≤ m, 4(R − 1) ≤ m, on a R ≤ m.

## Écarts entre l'énoncé Lean et l'énoncé de la démonstration

1. **Rang.** Lean prouve l'indépendance linéaire des colonnes de I − M indexées par U (et le noyau nul de la sous-matrice principale). Il ne définit pas le rang. Le pas « |U| colonnes libres ⟹ rang ≥ |U| » est la définition du rang sur un corps, mais il n'est pas écrit.
2. **Plus général que la démonstration.** La clé ψ est à valeurs dans un ordre strict quelconque (pas forcément ℝ, pas forcément total). Le corps est remplacé par un anneau commutatif quelconque. X n'a pas besoin d'être fini (seule la liste l l'est). La distance du potentiel n'a besoin ni d'être symétrique ni de vérifier l'inégalité triangulaire.
3. **Arcs et boucles.** La démonstration ne trace d'arc que pour u ≠ w. En Lean l'arc u → u existe quand a_u est proche de d_u ; il est exclu dans U(ψ) par la condition d'ordre, ce qui donne directement M[u, u] = 0.
4. **Ensemble U.** Il est donné comme une liste sans répétition, pas comme une partie finie ; |U| est la longueur de la liste.
5. **Horaires de X.** A(X) est représenté par les a_w, w ∈ E, avec E le type des étiquettes de X. S(X) est une partie S quelconque qui contient tous les a_u et d_u.
6. **Protection.** Les distances, β et ρ sont des entiers ; la démonstration prend β réel. Cela suffit pour le théorème 14 : les distances de Hamming sont entières et ρ = R − 1 aussi, donc dist ≤ β équivaut à dist ≤ ⌊β⌋ et ⌊β ± ρ⌋ = ⌊β⌋ ± ρ ; on applique `protection` à ⌊β⌋. Pour un espace métrique à distances réelles, il faudrait la même preuve sur un corps ordonné (non écrite). L'ordre π est un rang entier ; la permutation uniforme n'est pas modélisée.
7. **Le premier point.** `protection` suppose que w₀ vient le premier dans B(x, β + ρ) ; elle ne demande ni w₀ ∈ B(x, β + ρ) explicitement, ni ρ ≥ 0, ni π injectif. L'injectivité ne sert qu'à l'unicité du centre.

## Ce qui n'est pas formalisé

1. **Le rang** et l'inégalité c_X(R) ≥ |U| elle-même (point 1 des écarts).
2. **Toute la partie probabiliste** : la loi uniforme de w₀ dans B(x, β + ρ) et la minoration g_x(β − ρ)/g_x(β + ρ) du lemme 13 (ii) ; l'intégration en β, Jensen et la borne N^{−8ρ/Δ} du lemme 13 (iii) ; l'ordre aléatoire des morceaux (facteur ½) ; la linéarité de l'espérance et « un tirage atteint la moyenne » des théorèmes 4 et 14, de la proposition 10 et du théorème 16.
3. **Lemme 3** (identité de la moyenne, lois Bin(2m, ½) et pas ±1 de probabilité π_r), **lemme 5** (monotonie de ρ₂), **lemme 6** (queues), **proposition 7** (Paley–Zygmund), **lemme 8**, **corollaire 9**. Le caractère lipschitzien de φ_ξ est la variante « par position » de `compte_lipschitz` du cycle 89 ; il n'est pas réécrit ici.
4. **Proposition 11** (cliques, motif interdit, glouton) et **lemme 12** (plongement de type négatif).
5. **Théorèmes cités** : Arora 2008 (théorème 3.1) et Chang 2024 (théorème 3), donc les théorèmes 16 et suivants qui en dépendent ; McShane (prolongement φ̃ du corollaire 2) n'est pas écrit non plus.
6. **Question 3 et planchers** : lemmes 22 à 25, théorèmes 26 à 29, constantes en flottants, coût C_q. De la construction du théorème 29, seule l'admissibilité d'une restriction est formalisée (`admissible_restreinte`) ; l'inégalité de rang « sous-matrice principale ⟹ rang plus petit » ne l'est pas.
7. **Remarque 15** (partition exponentielle de Miller) : non formalisée.

## Erreurs ou imprécisions trouvées dans la démonstration en formalisant

Aucune erreur dans les parties formalisées. Trois remarques :

1. **Lemme 1 : la condition dist(a_u, d_u) ≥ R est redondante.** La condition d'ordre, appliquée à w = u (a_u ∈ A(X)), interdit dist(d_u, a_u) ≤ R − 1 ; par symétrie de la distance, cela donne dist(a_u, d_u) ≥ R (`diagonale_exclue`). Cette condition ne coûte rien, mais elle n'est pas une hypothèse indépendante. Pour la forme forte de C, la conclusion est la même.
2. **Lemme 1 : seule la transitivité et l'irréflexivité de < servent.** « ψ : S(X) → ℝ » peut être remplacé par un ordre strict quelconque. Le passage au rang n'a besoin que d'un élément de clé maximale, qui existe dans toute liste finie non vide pour un ordre strict (`existe_maximal`). Aucun ordre topologique total n'est à construire à part.
3. **Lemme 13 (ii) : la partie déterministe ne demande que l'inégalité triangulaire et la symétrie.** Ni ρ ≥ 0, ni β ≥ Δ/4 ne servent à l'inclusion de la boule ; β − ρ ≥ 0 ne sert qu'à g_x(β − ρ) ≥ 1. La démonstration le dit implicitement ; c'est conforme.

## Condition de réexamen

Rouvrir la formalisation, après avoir figé une cible avec `labo.py figer-cible`, si un cycle vise le niveau 4 sur c_X(R) ≥ |U(ψ)| : il faudra alors définir le rang sur ℚ et prouver « k colonnes libres ⟹ rang ≥ k ». Rouvrir aussi si la critique ou l'audit change la définition de U(ψ), de l'arc ou de l'admissibilité. [SansCycle.lean](SansCycle.lean) reste valable tant que l'arc est « a_w proche de d_u » et l'admissibilité « M[u, w] ≠ 0 ⟹ arc u → w, diagonale comprise ».
