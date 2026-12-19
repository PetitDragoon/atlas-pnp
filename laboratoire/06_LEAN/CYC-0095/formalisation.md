<!-- CYC-0095, formaliseur. Session Claude (Opus 5.5, claude-opus-5-5), 10 décembre 2026, contexte neuf, distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : démonstration (05_PROOFS/DRAFTS/CYC-0095.md, sections 0 à 3.3), conventions 06_LEAN/CYC-0093 (formalisation.md, en-tête de SansCycle.lean), recette 06_LEAN/README.md. Non lus : explorations, confrontation, carte, critique, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation, aucune commande labo.py. -->

# Formalisation du cycle CYC-0095 : rang par blocs, double comptage, tiroirs pondérés et arithmétique du plancher en n^{2/3}

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Les maillons combinatoires et arithmétiques du théorème 13, dans [Plancher.lean](Plancher.lean). L'identité du rang par blocs (lemme 3). Le double comptage Σ_h X_h = Σ_h Y_h et m_h − b_h = X_h − Y_h (étapes 3 et 4). Le principe des tiroirs pondéré de l'étape 2. L'inégalité de la partie positive, ponctuelle et en espérance pour une loi uniforme finie (étape 4). Sur ℚ : le passage de l'étape 7 à l'étape 8, les trois cas, la masse et la variance des groupes légers (étape 6), et la fin du théorème 11. Les constantes 192, 8192, 24576 et leurs racines cubiques. L'arithmétique du corollaire 8 et du tourniquet de la proposition 10. Enfin la chute de rang pour une matrice 2 × 2 de polynômes entiers.

**Une erreur a-t-elle été trouvée ?** Une imprécision de constante, sans effet sur la borne finale. 24576^{1/3} ≈ 29,0739. La valeur 29,07 est un arrondi par défaut : le cas 3 donne E > θn^{2/3}/29,0739…, ce qui n'entraîne pas E > θn^{2/3}/29,07. Il faut écrire 29,08 (ou 24576^{1/3}). La borne finale θn^{2/3}/29,1 − 1 reste juste, car 29,1³ > 24576. La constante 20,16 est, elle, un bon arrondi par excès.

**Quels axiomes ?** `propext`, `Quot.sound` et `Classical.choice`, tous dans le sous-ensemble admis. Les contrôles de constantes n'emploient aucun axiome. `Classical.choice` vient de `grind`. Ni `sorry`, ni `admit`, ni `axiom`, ni `native_decide`.

## Ce que le carnet savait déjà

- Conventions du cycle 93 ([formalisation](../CYC-0093/formalisation.md), [SansCycle.lean](../CYC-0093/SansCycle.lean)) : même binaire, même commande, préambule `Init` seul, `grind` pour les identités d'anneau, `#print axioms` en fin de fichier. Reprises ici.
- Le cycle 93 avait une instance `Rat` mais aucune inégalité sur ℚ. Ici, les inégalités sur ℚ passent par les lemmes du cœur `Rat.mul_le_mul_of_nonneg_left/right`, `Rat.mul_lt_mul_of_pos_left/right`, `Rat.lt_of_mul_lt_mul_left`, `Rat.mul_pos`, `Rat.inv_pos`. `grind` ne traite pas bien les divisions par des constantes (t/4) : les énoncés sur ℚ sont écrits sans fraction numérique.
- Pas de recherche par le sens : la consigne limitait les lectures à la démonstration et aux conventions Lean.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Plancher.lean](Plancher.lean), 797 lignes, SHA-256 `285fd8526af6d2864143320843c07be125cef9e9b035f92b43179cee635c3719` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, le même qu'aux cycles 83 à 93 |
| Bibliothèques | aucune importation : le préambule `Init` seul (pas de Mathlib) |
| Commande | depuis `laboratoire/06_LEAN/CYC-0095/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Plancher.lean` |
| Résultat | code de sortie 0 ; la sortie ne contient que les lignes de `#print axioms` ; temps réel 2,9 s |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `decide +kernel`, ni `axiom` (contrôle par `grep -nE`, aucune occurrence) |
| Tactiques notables | `omega` (arithmétique entière linéaire), `grind` (identités d'anneau et de corps, arithmétique linéaire sur ℚ), `decide` (calculs exacts sur `Nat`) ; chaque terme est revérifié par le noyau |
| Contrôle officiel | `labo.py controler-lean` **non lancé** : aucune cible figée, le cycle ne vise pas le niveau 4, et la consigne interdit les commandes qui écrivent |

### Axiomes imprimés

```text
'Cyc95.sommeZ_add' depends on axioms: [propext, Quot.sound]
'Cyc95.sommeZ_sub' depends on axioms: [propext, Quot.sound]
'Cyc95.sommeZ_le' depends on axioms: [propext, Quot.sound]
'Cyc95.sommeZ_mul_const' depends on axioms: [propext]
'Cyc95.sommeZ_const_mul' depends on axioms: [propext]
'Cyc95.sommeZ_const' depends on axioms: [propext, Quot.sound]
'Cyc95.sommeZ_comm' depends on axioms: [propext, Quot.sound]
'Cyc95.rang_blocs_somme' depends on axioms: [propext, Quot.sound]
'Cyc95.rang_blocs' depends on axioms: [propext, Quot.sound]
'Cyc95.chute_blocs' depends on axioms: [propext, Quot.sound]
'Cyc95.forme_fine_meilleure' depends on axioms: [propext, Quot.sound]
'Cyc95.somme_hors' depends on axioms: [propext, Quot.sound]
'Cyc95.somme_selection' depends on axioms: [propext, Quot.sound]
'Cyc95.somme_X_par_occurrence' depends on axioms: [propext, Quot.sound]
'Cyc95.somme_Y_par_occurrence' depends on axioms: [propext, Quot.sound]
'Cyc95.somme_X_egale_somme_Y' depends on axioms: [propext, Quot.sound]
'Cyc95.m_moins_b' depends on axioms: [propext, Quot.sound]
'Cyc95.somme_Z' depends on axioms: [propext, Quot.sound]
'Cyc95.tiroirs_ponderes' depends on axioms: [propext, Quot.sound]
'Cyc95.etape2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.partie_positive' depends on axioms: [propext, Quot.sound]
'Cyc95.triangle_decale' depends on axioms: [propext, Quot.sound]
'Cyc95.abs_sub_le' depends on axioms: [propext, Quot.sound]
'Cyc95.abs_mul_nonneg' depends on axioms: [propext, Quot.sound]
'Cyc95.abs_somme' depends on axioms: [propext, Quot.sound]
'Cyc95.partie_positive_moyenne' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.x_formule' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.etape7_vers_8' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.cas1' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.cas2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.cas2_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.cas3' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.cas2_cube' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.cas3_cube' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.theoreme11_carre' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.etape6_masse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.etape6_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.constantes' does not depend on any axioms
'Cyc95.arrondi_20_16' does not depend on any axioms
'Cyc95.arrondi_29_07' does not depend on any axioms
'Cyc95.temoin_29_07' does not depend on any axioms
'Cyc95.arrondi_29_1' does not depend on any axioms
'Cyc95.seuil_n' depends on axioms: [propext, Quot.sound]
'Cyc95.seuil_n3' does not depend on any axioms
'Cyc95.logement_points' depends on axioms: [propext, Quot.sound]
'Cyc95.m_admissible' depends on axioms: [propext]
'Cyc95.d_egal_un' depends on axioms: [propext, Quot.sound]
'Cyc95.d_egal_un_grand' depends on axioms: [propext, Quot.sound]
'Cyc95.k2_d1' depends on axioms: [propext]
'Cyc95.tourniquet_distinct' depends on axioms: [propext, Quot.sound]
'Cyc95.tourniquet_charge' depends on axioms: [propext, Quot.sound]
'Cyc95.Poly.eval_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.eval_neg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.eval_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.eval_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.eval_det2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.det2_nul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.division_lineaire' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.det2_divisible' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc95.Poly.det2_divisible_carre' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. Correspondance avec la démonstration

| Énoncé de la démonstration | Théorème Lean | Statut |
|---|---|---|
| Lemme 3, dernière égalité : k − Σ_h min(m_h, d_h + b_h) = Σ_h (m_h − d_h − b_h)₊ | `rang_blocs`, `rang_blocs_somme` | compilé ; propext, Quot.sound |
| Lemme 3, conclusion : rang ≤ Σ min ⟹ k − rang ≥ ch_F(t) | `chute_blocs` | compilé ; propext, Quot.sound |
| Lemme 3, comparaison avec la carte (forme fine ≤ forme L3) | `forme_fine_meilleure` | compilé ; propext, Quot.sound |
| Étape 3 : m_h − b_h = X_h − Y_h | `m_moins_b` | compilé ; propext, Quot.sound |
| Étape 4 : Σ_h X_h = Σ_h Y_h pour chaque tirage | `somme_X_egale_somme_Y` | compilé ; propext, Quot.sound |
| Étape 4 : Σ_h Z_h = −Σ_h d_{t,h} = −ρ_t | `somme_Z` | compilé ; propext, Quot.sound |
| Étape 2 : il existe t avec q_t + 1 > 3D_t/π | `tiroirs_ponderes`, `etape2` | compilé ; propext, Classical.choice, Quot.sound |
| Étape 4 : Z₊ = (Z + \|Z\|)/2 et \|Z\| ≥ \|Z − m\| − \|m\| | `partie_positive`, `triangle_decale` | compilé ; propext, Quot.sound |
| Étape 4 : E Z₊ ≥ ½EZ + ¼E\|Z − EZ\| (loi uniforme sur une liste finie de valeurs entières) | `partie_positive_moyenne` | compilé ; propext, Classical.choice, Quot.sound |
| Étape 6 : masse π(θn/2 − S̄) des groupes légers ; σ_h² ≤ 3πS̄/θ | `etape6_masse`, `etape6_variance` | compilé (identité et inégalité finales seulement) |
| Étape 8, premier calcul : 3D_t/π ≥ A/max(1, √λ) − B/λ, A = 3θn/64, B = 9S̄ρ̄/(2θ) | `etape7_vers_8` | compilé ; propext, Classical.choice, Quot.sound |
| Étape 8 : x = 2B/A = 192·S̄ρ̄/(θ²n) | `x_formule` | compilé |
| Étape 8, cas 1 : q_t + 1 > 3θn/128 | `cas1` | compilé |
| Étape 8, cas 2 : q_t + 1 > θ³n²/(8192·S̄ρ̄) ; π ≤ ½ | `cas2`, `cas2_pi` | compilé |
| Étape 8, cas 3 : S̄ρ̄² > θ³n²/24576 | `cas3` | compilé |
| Cas 2 et 3 → bornes sur E : (E + 1)³ > θ³n²/8192, E³ > θ³n²/24576 | `cas2_cube`, `cas3_cube` | compilé |
| Théorème 11, dernière ligne : (E + 1)² > 2θn/3 | `theoreme11_carre` | compilé |
| Constantes 3/64, 192, 8192, 36864, 24576 | `constantes` | compilé, aucun axiome |
| Arrondis 20,16, 29,07, 29,1 | `arrondi_20_16`, `arrondi_29_07`, `temoin_29_07`, `arrondi_29_1` | compilé, aucun axiome ; **29,07 est faux** (voir les erreurs) |
| Théorème 13 : chaque terme du minimum ≥ θn^{2/3}/29,1 − 1 pour n ≥ 4 (terme 3θn/128) | `seuil_n`, `seuil_n3` | compilé (forme cubée entière) |
| Corollaire 8 : au plus ⌊kR/(k − d)⌋ points | `logement_points` | compilé |
| Corollaire 8, d = 1 : ⌊kR/(k − 1)⌋ = R + ⌊R/(k − 1)⌋, = R dès k ≥ R + 2 ; k = 2 : 2R | `d_egal_un`, `d_egal_un_grand`, `k2_d1` | compilé |
| Proposition 10 : m(k − d) ≤ kR ; tourniquet (copies distinctes, charge ≤ ⌈me/k⌉ ≤ R) | `m_admissible`, `tourniquet_distinct`, `tourniquet_charge` | compilé |
| Lemme 1, k = 2 : lignes liées en t ⟹ det N(t) = 0 ⟹ (T − t) divise det N ; N(t) = 0 ⟹ (T − t)² divise det N | `Poly.det2_nul`, `Poly.det2_divisible`, `Poly.det2_divisible_carre` | compilé (forme fonctionnelle, voir les écarts) |
| Lemme 1 général, lemmes 2, 4, 5, fait 6, lemme C, étapes 1 et 5, lemme 12, propositions 15 et 16 | — | **non formalisé** |

## 3. Énoncés Lean et traduction

Sommes : `sommeN l f` = Σ_{x ∈ l} f(x) dans `Nat`, `sommeZ l f` dans `Int`, par récurrence sur la liste.

**Rang par blocs (lemme 3).** Un groupe est un triplet (m_h, d_h, b_h) ; `-` sur `Nat` est la soustraction tronquée.

```lean
theorem rang_blocs (G : List (Nat × Nat × Nat)) :
    sommeN G (fun g => g.1) - sommeN G (fun g => min g.1 (g.2.1 + g.2.2))
      = sommeN G (fun g => g.1 - g.2.1 - g.2.2)
theorem chute_blocs (G : List (Nat × Nat × Nat)) (k rang : Nat)
    (hk : k = sommeN G (fun g => g.1))
    (hrang : rang ≤ sommeN G (fun g => min g.1 (g.2.1 + g.2.2))) :
    sommeN G (fun g => g.1 - g.2.1 - g.2.2) ≤ k - rang
theorem forme_fine_meilleure (G : List (Nat × Nat × Nat)) :
    sommeN G (fun g => min g.1 (g.2.1 + g.2.2))
      ≤ sommeN G (fun g => if g.1 = 0 then 0 else g.2.1 + g.2.2)
```

Avec k = Σ_h m_h : k − Σ_h min(m_h, d_h + b_h) = Σ_h (m_h − d_h − b_h)₊. Si le rang est au plus Σ_h min(m_h, d_h + b_h), la chute k − rang est au moins ch_F(t). Et la forme fine est au plus la forme de la carte, qui somme d_h + b_h sur les groupes touchés (m_h ≠ 0).

**Double comptage (étapes 3 et 4).** `L : List O` (occurrences tirées), `gv gc : O → α` (groupe de la variable, groupe de la clause), `G : List α` sans répétition qui contient tous les groupes. `ind p` vaut 1 si p, 0 sinon. `compteM`, `compteB`, `compteX`, `compteY` comptent respectivement gv o = h ; gc o = h ; gv o = h ∧ gc o ≠ h ; gc o = h ∧ gv o ≠ h.

```lean
theorem somme_X_egale_somme_Y (L : List O) (G : List α) (hG : G.Nodup) (gv gc : O → α)
    (hv : ∀ o ∈ L, gv o ∈ G) (hc : ∀ o ∈ L, gc o ∈ G) :
    sommeZ G (compteX L gv gc) = sommeZ G (compteY L gv gc)
theorem m_moins_b (L : List O) (gv gc : O → α) (h : α) :
    compteM L gv h - compteB L gc h = compteX L gv gc h - compteY L gv gc h
theorem somme_Z (L : List O) (G : List α) (hG : G.Nodup) (gv gc : O → α)
    (hv : ∀ o ∈ L, gv o ∈ G) (hc : ∀ o ∈ L, gc o ∈ G) (d : α → Int) :
    sommeZ G (fun h => compteX L gv gc h - compteY L gv gc h - d h) = - sommeZ G d
```

Σ_h X_h = Σ_h Y_h : chaque occurrence étrangère compte une fois au groupe de sa variable et une fois au groupe de sa clause. m_h − b_h = X_h − Y_h pour tout groupe h. Donc Σ_h (X_h − Y_h − d_h) = −Σ_h d_h.

**Tiroirs pondérés (étape 2).**

```lean
theorem tiroirs_ponderes {β : Type} (l : List β) (w y : β → Int) (p : Int)
    (h : sommeZ l y < sommeZ l w * p) : ∃ t ∈ l, y t < w t * p
theorem etape2 {β : Type} (X : List β) (q : β → Nat) (d : β → Int) (a b c n R : Int)
    (ha : 0 < a) (hc : 0 < c)
    (hHermite : 3 * n * R + 1 ≤ sommeZ X (fun t => (q t : Int) + 1))
    (hD : b * sommeZ X d ≤ a * c * n * R) :
    ∃ t ∈ X, 3 * b * d t < ((q t : Int) + 1) * (a * c)
```

Si Σ_t y_t < (Σ_t w_t)·p, un t vérifie y_t < w_t·p. Instance : D_t = d_t/c, π = a/b. Si Σ_t (q_t + 1) ≥ 3nR + 1 et Σ_t D_t ≤ πnR, alors il existe t avec (q_t + 1)·π > 3D_t.

**Partie positive (étape 4).** `absZ z` = |z|, `posZ z` = z₊, sur `Int`.

```lean
theorem partie_positive (z : Int) : 2 * posZ z = z + absZ z
theorem triangle_decale (z m : Int) : absZ (z - m) - absZ m ≤ absZ z
theorem partie_positive_moyenne (l : List Int) :
    2 * (l.length : Int) * sommeZ l id
      + sommeZ l (fun z => absZ ((l.length : Int) * z - sommeZ l id))
      ≤ 4 * (l.length : Int) * sommeZ l posZ
```

z₊ = (z + |z|)/2 ; |z| ≥ |z − m| − |m|. Pour une loi uniforme sur les N éléments de l, avec S = Σ z (donc EZ = S/N), l'inégalité E Z₊ ≥ ½EZ + ¼E|Z − EZ|, multipliée par 4N², s'écrit 4N·Σ z₊ ≥ 2N·S + Σ |Nz − S|. Les répétitions sont permises : toute loi à probabilités rationnelles et valeurs entières s'écrit ainsi.

**Étapes 6 à 8 sur ℚ.** Les définitions sont données sans division : A·64 = 3θn, B·(2θ) = 9S̄ρ̄, x·A = 2B. `q1` désigne q_t + 1.

```lean
theorem x_formule (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ) (hx : x * A = 2 * B) :
    x * θ * θ * n = 192 * S * ρ
theorem etape7_vers_8 (lam M π D : Rat) (hθ : 0 < θ) (hS : 0 < S) (hlam : 0 < lam)
    (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ)
    (hSn : 4 * S ≤ θ * n) (hM : 1 ≤ M) (hπ0 : 0 < π) (hπ2 : 2 * π ≤ 1)
    (hπ : π * (3 * S) = lam * θ)
    (hD : (1 - π) * π * (θ * n - 2 * S) * M⁻¹ - 8 * ρ ≤ 16 * D) :
    A * M⁻¹ - B * lam⁻¹ ≤ 3 * D * π⁻¹
theorem cas1 (q1 : Rat) (hθ : 0 < θ) (hn : 0 < n)
    (hA : A * 64 = 3 * θ * n) (hx : x * A = 2 * B) (hx1 : x < 1) (h : A - B < q1) :
    3 * θ * n < 128 * q1
theorem cas2 (q1 : Rat) (hθ : 0 < θ) (hn : 0 < n)
    (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ) (hx : x * A = 2 * B)
    (hx1 : 1 ≤ x) (h : A * x⁻¹ - B * (x * x)⁻¹ < q1) :
    θ * θ * θ * n * n < 8192 * S * ρ * q1
theorem cas2_pi (hS : 0 < S) (hx2 : x * x * (2 * θ) ≤ 3 * S) : 2 * (x * x * θ * (3 * S)⁻¹) ≤ 1
theorem cas3 (hθ : 0 < θ) (hn : 0 < n) (hS : 0 < S)
    (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ) (hx : x * A = 2 * B)
    (hx3 : 3 * S < x * x * (2 * θ)) :
    θ * θ * θ * n * n < 24576 * (S * ρ * ρ)
theorem cas2_cube (Y S ρ q1 E : Rat) (hS0 : 0 ≤ S) (hρ0 : 0 ≤ ρ) (hq0 : 0 ≤ q1)
    (hS : S ≤ E) (hρ : ρ ≤ E) (hq : q1 ≤ E + 1) (h : Y < 8192 * S * ρ * q1) :
    Y < 8192 * ((E + 1) * (E + 1) * (E + 1))
theorem cas3_cube (Y S ρ E : Rat) (hS0 : 0 ≤ S) (hρ0 : 0 ≤ ρ) (hS : S ≤ E) (hρ : ρ ≤ E)
    (h : Y < 24576 * (S * ρ * ρ)) : Y < 24576 * (E * E * E)
theorem theoreme11_carre (θn s ρ E : Rat) (hs0 : 0 ≤ s) (hρ0 : 0 ≤ ρ) (hs : s ≤ E) (hρ : ρ ≤ E)
    (h : 2 * θn < 3 * (s * (1 + ρ))) : 2 * θn < 3 * ((E + 1) * (E + 1))
theorem etape6_masse (θ n S π : Rat) (hθ : θ ≠ 0) (hS : S ≠ 0) :
    2 * (π * (θ * n - S) - n * (2 * S * θ⁻¹)⁻¹ * π * S) = π * (θ * n - 2 * S)
theorem etape6_variance (θ S π : Rat) (hθ : 0 < θ) (hθ1 : θ ≤ 1) (hS : 0 ≤ S) (hπ : 0 ≤ π) :
    π * (S + 2 * S * θ⁻¹) ≤ 3 * π * S * θ⁻¹
```

Traductions :
- `x_formule` : x = 192·S̄ρ̄/(θ²n).
- `etape7_vers_8` : si π ∈ ]0, ½], π = λθ/(3S̄), S̄ ≤ θn/4, M ≥ 1 et D ≥ ⅛(1 − π)π(θn/2 − S̄)/M − ρ̄/2 (la minoration de l'étape 7, multipliée par 16), alors 3D/π ≥ A/M − B/λ. M tient lieu de max(1, √λ) : il vaut 1 au cas 1 et x au cas 2.
- `cas1` : si x < 1 et q_t + 1 > A − B, alors q_t + 1 > 3θn/128.
- `cas2` : si x ≥ 1 et q_t + 1 > A/x − B/x², alors q_t + 1 > θ³n²/(8192·S̄ρ̄). `cas2_pi` : si x² ≤ 3S̄/(2θ), alors π = x²θ/(3S̄) ≤ ½.
- `cas3` : si x² > 3S̄/(2θ), alors S̄ρ̄² > θ³n²/24576.
- `cas2_cube`, `cas3_cube` : avec S̄, ρ̄ ≤ E et q_t + 1 ≤ E + 1, on obtient 8192·(E + 1)³ > θ³n² et 24576·E³ > θ³n² (Y = θ³n²).
- `theoreme11_carre` : si 3s(1 + ρ) > 2θn et s, ρ ≤ E, alors 3(E + 1)² > 2θn.
- `etape6_masse` : avec K = 2S̄/θ, π(θn − S̄) − (n/K)πS̄ = π(θn/2 − S̄). `etape6_variance` : π(S̄ + K) ≤ 3πS̄/θ quand θ ≤ 1.

**Constantes et arrondis** (calcul exact sur `Nat`, par `decide`) :

```lean
theorem constantes :
    3 * 64 = 3 * (8 * 2 * 4) ∧ 9 * 64 = 192 * 3 ∧ 9 * 8192 = 4096 * 18 ∧
    192 * 192 = 36864 ∧ 2 * 36864 = 3 * 24576
theorem arrondi_20_16 : 2015 ^ 3 < 8192 * 10 ^ 6 ∧ 8192 * 10 ^ 6 ≤ 2016 ^ 3
theorem arrondi_29_07 : 2907 ^ 3 < 24576 * 10 ^ 6 ∧ 24576 * 10 ^ 6 < 2908 ^ 3
theorem temoin_29_07 : 24575 < 24576 * 1 ^ 3 ∧ 2907 ^ 3 * 1 ^ 3 ≤ 24575 * 10 ^ 6
theorem arrondi_29_1 : 24576 * 10 ^ 3 < 291 ^ 3
theorem seuil_n (n : Nat) (hn : 4 ≤ n) : 1280 ^ 3 ≤ 873 ^ 3 * n
theorem seuil_n3 : 873 ^ 3 * 3 < 1280 ^ 3
```

- A = ⅜·½·¼·θn. 2B/A = 192 (9·64 = 192·3). A²/(4B) = 1/8192 (9·8192 = 4096·18). 192² = 36864 et 2·36864/3 = 24576.
- 8192^{1/3} ∈ ]20,15 ; 20,16] : 20,16 est un arrondi par excès, correct.
- 24576^{1/3} ∈ ]29,07 ; 29,08[ : 29,07 est un arrondi par défaut. Le témoin E = 1, θ³n² = 24575 vérifie l'hypothèse du cas 3 (24576·E³ > θ³n²) mais pas la conclusion annoncée (29,07³·E³ ≤ θ³n²).
- 29,1³ > 24576 : la borne finale en 29,1 est correcte.
- `seuil_n` : pour n ≥ 4, 3θn/128 ≥ θn^{2/3}/29,1, car (3·29,1)³·n ≥ 128³ ; `seuil_n3` : l'inégalité tombe pour n = 3.

**Corollaire 8 et proposition 10.**

```lean
theorem logement_points (k d R p : Nat) (hd : d < k) (h : (k - d) * p ≤ k * R) :
    p ≤ k * R / (k - d)
theorem m_admissible (k d R : Nat) : k * R / (k - d) * (k - d) ≤ k * R
theorem d_egal_un (k R : Nat) (hk : 2 ≤ k) : k * R / (k - 1) = R + R / (k - 1)
theorem d_egal_un_grand (k R : Nat) (hk : R + 2 ≤ k) : k * R / (k - 1) = R
theorem k2_d1 (R : Nat) : 2 * R / (2 - 1) = 2 * R
theorem tourniquet_distinct (k i j : Nat) (hij : i < j) (hjk : j < i + k) : i % k ≠ j % k
theorem tourniquet_charge (m e k R : Nat) (hk : 0 < k) (h : m * e ≤ k * R) :
    (m * e + k - 1) / k ≤ R
```

(k − d)·p ≤ kR donne p ≤ ⌊kR/(k − d)⌋ ; m = ⌊kR/(k − d)⌋ vérifie m(k − d) ≤ kR. Pour d = 1, ⌊kR/(k − 1)⌋ = R + ⌊R/(k − 1)⌋, qui vaut R dès k ≥ R + 2 ; pour k = 2, 2R. Dans le tourniquet, deux positions à distance < k vont à des entrées distinctes, et ⌈me/k⌉ ≤ R quand me ≤ kR.

**Chute de rang, cas 2 × 2.** Un polynôme est la liste de ses coefficients entiers. `eval` est l'évaluation de Horner ; `add`, `neg`, `mul` sont la somme, l'opposé et le produit ; `det2 n11 n12 n21 n22` = N₁₁N₂₂ − N₁₂N₂₁ ; `quot p t` est le quotient de Horner par (T − t).

```lean
theorem eval_mul (p q : P) (t : Int) : eval (mul p q) t = eval p t * eval q t
theorem det2_nul (n11 n12 n21 n22 : P) (t α β : Int) (hαβ : α ≠ 0 ∨ β ≠ 0)
    (h1 : α * eval n11 t + β * eval n21 t = 0) (h2 : α * eval n12 t + β * eval n22 t = 0) :
    eval (det2 n11 n12 n21 n22) t = 0
theorem division_lineaire (p : P) (t x : Int) :
    eval p x = (x - t) * eval (quot p t) x + eval p t
theorem det2_divisible (…mêmes hypothèses que det2_nul…) :
    ∀ x, eval (det2 n11 n12 n21 n22) x = (x - t) * eval (quot (det2 n11 n12 n21 n22) t) x
theorem det2_divisible_carre (n11 n12 n21 n22 : P) (t : Int)
    (h11 : eval n11 t = 0) (h12 : eval n12 t = 0) (h21 : eval n21 t = 0) (h22 : eval n22 t = 0) :
    ∀ x, eval (det2 n11 n12 n21 n22) x = (x - t) * (x - t) *
      (eval (quot n11 t) x * eval (quot n22 t) x - eval (quot n12 t) x * eval (quot n21 t) x)
```

L'évaluation respecte le produit. Si les deux lignes de N(t) sont liées (rang ≤ 1), det N s'annule en t, et det N(x) = (x − t)·Q(x) pour tout x. Si N(t) = 0 (rang 0), det N(x) = (x − t)²·Q′(x). C'est le lemme 1 pour k = 2 : (T − t)^{2 − rang N(t)} divise det N. Deux exemples par `decide` : N(T) = [[1, T], [T, 1]], det = 1 − T², nul en 1, égal à 1 en 0.

## Écarts entre l'énoncé Lean et l'énoncé de la démonstration

1. **Lemme 3 : seule l'arithmétique.** Lean prouve l'identité entre les sommes et la conclusion « rang ≤ Σ min ⟹ chute ≥ ch ». L'inégalité rang N_F(t) ≤ Σ_h min(m_h, d_h + b_h) (rang par blocs de colonnes, projection de 𝓡_{t,h}) est une hypothèse : Lean ne définit pas le rang.
2. **Double comptage : un tirage fixé.** Le tirage est une liste d'occurrences avec leurs deux groupes ; les variables distinctes et la loi du tirage ne sont pas modélisées. Le passage à l'espérance (Σ_h E Z_h = −ρ_t) est la linéarité de l'espérance, non écrite. Le résultat vaut pour toute liste, même avec répétitions.
3. **Tiroirs : sans fraction.** D_t et π sont rationnels, écrits d_t/c et a/b ; les deux hypothèses sont celles du fait 6 et de l'étape 1, pas leurs preuves. b > 0 n'est pas demandé (b ≥ 0 suffit au sens ; Lean ne s'en sert pas).
4. **Partie positive en espérance : loi uniforme finie, valeurs entières.** La démonstration l'emploie pour une variable intégrable quelconque. La forme Lean couvre toute loi à probabilités rationnelles et valeurs entières ; Z_h est bien à valeurs entières dans la démonstration, mais ses probabilités sont des polynômes en π, rationnelles si π l'est. La forme générale (Jensen, espérance réelle) n'est pas écrite.
5. **Étapes 6 à 8 sur ℚ, pas sur ℝ.** θ = 1 − λ₀/3 est irrationnel pour λ₀ = 2√2 + 0,01, et √λ n'existe pas dans ℚ. Lean remplace max(1, √λ) par une variable M ≥ 1, et, au cas 2, √λ = x par la variable x elle-même (λ = x²) : les preuves n'emploient que les opérations d'un corps ordonné, elles valent donc sur ℝ, mais ce transfert n'est pas écrit. Les racines cubiques n^{2/3} et 8192^{1/3} n'apparaissent pas : les conclusions sont laissées sous forme cubée (8192·(E + 1)³ > θ³n², 24576·E³ > θ³n²), et les arrondis sont contrôlés séparément sur `Nat`.
6. **Étape 6 : seulement l'identité et l'inégalité finales.** Le compte des groupes lourds (moins de n/K groupes ont plus de K clauses), E X_h ≤ πS̄, Σ_h E X_h = (π/3)Φ_t et E Y_h ≤ π|C_h| ne sont pas écrits.
7. **Fait 0.** E ≥ s_t, E ≥ ρ_t, E ≥ min(q_t, ⌊n/2⌋) sont des hypothèses (S̄ ≤ E, ρ̄ ≤ E, q_t + 1 ≤ E + 1) ; C(n, k) ≥ 2^k n'est pas formalisé.
8. **Chute de rang 2 × 2 : forme fonctionnelle et coefficients entiers.** La divisibilité est prouvée comme identité d'évaluation pour tout x entier, pas comme égalité de listes de coefficients (les listes n'ont pas de forme normale : zéros de tête). Sur ℤ, une identité vraie en tout entier est une identité de polynômes, mais ce pas n'est pas écrit. La démonstration travaille sur ℚ ; ℤ suffit pour le cas concret.

## Ce qui n'est pas formalisé

1. **Le lemme 1 sous sa forme générale** : déterminant k × k, noyau de N(t), changement de base constant, divisibilité par (T − t)^{k − rang N(t)}. Sans Mathlib, ni le déterminant k × k, ni le rang, ni la divisibilité de polynômes ne sont définis. Seul le cas k = 2 est écrit.
2. **Le lemme 2** (N_F(0) = I, degré de det N_F ≤ kR), **le lemme 4** (somme des ordres ≤ degré, facteurs premiers entre eux), **le lemme 5** (récupération par Λ), **le fait 6** (comptage des conditions de Hermite).
3. **Le rang par blocs lui-même** : rang ≤ somme des rangs des blocs de colonnes, et dimension de la projection de 𝓡_{t,h} (point 1 des écarts).
4. **Toutes les probabilités** : la famille aléatoire F_π, l'indépendance des indicatrices ξ_v, η_v (étape 3), la linéarité de l'espérance (étapes 1, 2, 4, 6), Jensen.
5. **L'étape 5** : le moment d'ordre 4 d'une somme indépendante (E W⁴ ≤ σ² + 3σ⁴), l'inégalité de Hölder (exposants 3/2 et 3), E|W| ≥ σ²/√(1 + 3σ²) ≥ ½ min(σ², σ), σ_h² ≥ (1 − π)E X_h.
6. **Le lemme C** (lemme de mélange, trou spectral, Cauchy–Schwarz), **le lemme 12** (sac séparateur, expansion), **le corollaire 12′** (théorème 8.1 cité de Dias 2026).
7. **Le modèle lui-même** (définition 5.1 de Dias 2026), le coût κ(t), E_DL, et la famille 𝓕(λ₀) ; donc ni le théorème 11 ni le théorème 13 ne sont énoncés en Lean de bout en bout.
8. **La proposition 10** au-delà de l'arithmétique (diagonale non nulle, choix de U entier, interpolation de Hermite), **la remarque 9**, **les propositions 15 et 16**.
9. **Les seuils en flottant** (n > 1,26·10⁴, croisement à 1,15·10^{12}, 1,2·10⁹, 4,9·10⁹) : recalculés en Python hors de Lean (12 559 ; 1,152·10^{12} ; 1,218·10⁹ ; 4,858·10⁹), conformes à la démonstration.

## Erreurs ou imprécisions trouvées dans la démonstration en formalisant

1. **Théorème 13, cas 3 : la constante 29,07 est un arrondi par défaut.** 24576^{1/3} = 29,0739… (`arrondi_29_07` : 2907³ < 24576·10⁶ < 2908³). Le cas 3 donne E³ > θ³n²/24576, donc E > θn^{2/3}/29,0739…, qui n'entraîne pas E > θn^{2/3}/29,07 (`temoin_29_07`). Il faut écrire 29,08, ou garder 24576^{1/3}, dans l'énoncé du théorème 13 et dans le cas 3. **Sans effet sur la borne finale** θn^{2/3}/29,1 − 1, car 29,1³ > 24576 (`arrondi_29_1`). La constante 20,16 du cas 2 est un arrondi par excès correct (`arrondi_20_16`).
2. Aucune autre erreur dans les parties formalisées. Les constantes 3/64, 192, 8192, 24576 se vérifient exactement ; les trois cas de l'étape 8 et le passage de l'étape 7 à l'étape 8 tiennent sous les hypothèses écrites (π ∈ ]0, ½], S̄ ≤ θn/4, S̄ > 0, θ > 0).
3. Remarques, sans erreur :
   - Le double comptage n'emploie pas « variables distinctes » : Σ_h X_h = Σ_h Y_h vaut pour toute liste d'occurrences.
   - L'étape 2 n'emploie que π > 0 et la positivité du dénominateur commun des D_t ; elle ne demande pas D_t ≥ 0.
   - `etape7_vers_8` emploie π > 0 comme hypothèse séparée ; elle découle de π·3S̄ = λθ avec λ, θ, S̄ > 0, ce que la démonstration dit implicitement (π ∈ ]0, ½]).
   - Au cas 1, π = θ/(3S̄) ≤ ⅓ demande θ ≤ S̄, vrai car S̄ ≥ 1 ≥ θ ; c'est dans la démonstration (étape 0).

## Condition de réexamen

Rouvrir si l'énoncé du théorème 13 est corrigé (29,07 → 29,08 ou 24576^{1/3}) : `arrondi_29_07` et `temoin_29_07` documentent alors l'ancienne constante, et un contrôle `24576·10⁶ < 2908³` est déjà présent. Rouvrir aussi si un cycle vise le niveau 4 sur le lemme 1 ou le théorème 13 : il faudra figer une cible avec `labo.py figer-cible`, puis définir le déterminant k × k et le rang sur ℚ, ou passer à Mathlib.
