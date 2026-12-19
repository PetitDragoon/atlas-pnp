/-
CYC-0095 · Formalisation, sans Mathlib (préambule `Init` seul, Lean 4.24.0).

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0095.md` contrôlées ici.
Ce sont les maillons combinatoires et arithmétiques du théorème 13
(plancher en n^{2/3}) et des lemmes 3 et 4 ; l'algèbre des polynômes
(lemme 1 sous sa forme générale) et les probabilités restent hors de Lean.

I.   Lemme 3, identité du rang par blocs : `rang_blocs`, `chute_blocs`.
II.  Étapes 3 et 4, double comptage : `somme_X_egale_somme_Y`,
     `m_moins_b`, `somme_Z`.
III. Étape 2, tiroirs pondérés : `tiroirs_ponderes`, `etape2`.
IV.  Étape 4, partie positive : `partie_positive`, `triangle_decale`,
     `partie_positive_moyenne` (forme en espérance pour une loi uniforme
     sur une liste finie de valeurs entières).
V.   Étapes 6 à 8 et théorème 11, sur ℚ : `etape6_masse`, `etape6_variance`,
     `etape7_vers_8`, `x_formule`, `cas1`, `cas2`, `cas2_pi`, `cas3`, `cas2_cube`,
     `cas3_cube`, `theoreme11_carre` ; constantes et arrondis sur `Nat`
     (`constantes`, `arrondi_20_16`, `arrondi_29_07`, `temoin_29_07`, `arrondi_29_1`,
     `seuil_n`, `seuil_n3`).
VI.  Corollaire 8 et proposition 10, arithmétique : `logement_points`, `d_egal_un`.
VII. Chute de rang dans un cas concret : polynômes à coefficients entiers en listes,
     déterminant 2 × 2 (`Poly.det2_nul`, `Poly.det2_divisible`,
     `Poly.det2_divisible_carre`).
-/

namespace Cyc95

/-! ## Outils : sommes sur des listes -/

/-- Σ_{x ∈ l} f(x), dans `Nat`. -/
def sommeN {α : Type} (l : List α) (f : α → Nat) : Nat :=
  l.foldr (fun x acc => f x + acc) 0

/-- Σ_{x ∈ l} f(x), dans `Int`. -/
def sommeZ {α : Type} (l : List α) (f : α → Int) : Int :=
  l.foldr (fun x acc => f x + acc) 0

@[simp] theorem sommeN_nil {α : Type} (f : α → Nat) : sommeN [] f = 0 := rfl
@[simp] theorem sommeN_cons {α : Type} (x : α) (l : List α) (f : α → Nat) :
    sommeN (x :: l) f = f x + sommeN l f := rfl
@[simp] theorem sommeZ_nil {α : Type} (f : α → Int) : sommeZ [] f = 0 := rfl
@[simp] theorem sommeZ_cons {α : Type} (x : α) (l : List α) (f : α → Int) :
    sommeZ (x :: l) f = f x + sommeZ l f := rfl

theorem sommeZ_add {α : Type} (l : List α) (f g : α → Int) :
    sommeZ l (fun x => f x + g x) = sommeZ l f + sommeZ l g := by
  induction l with
  | nil => rfl
  | cons x l ih => simp only [sommeZ_cons, ih]; omega

theorem sommeZ_sub {α : Type} (l : List α) (f g : α → Int) :
    sommeZ l (fun x => f x - g x) = sommeZ l f - sommeZ l g := by
  induction l with
  | nil => rfl
  | cons x l ih => simp only [sommeZ_cons, ih]; omega

theorem sommeZ_le {α : Type} (l : List α) (f g : α → Int) (h : ∀ x ∈ l, f x ≤ g x) :
    sommeZ l f ≤ sommeZ l g := by
  induction l with
  | nil => exact Int.le_refl 0
  | cons x l ih =>
    simp only [sommeZ_cons]
    have h1 := h x (List.mem_cons_self ..)
    have h2 := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    omega

theorem sommeZ_mul_const {α : Type} (l : List α) (f : α → Int) (c : Int) :
    sommeZ l (fun x => f x * c) = sommeZ l f * c := by
  induction l with
  | nil => simp
  | cons x l ih => simp only [sommeZ_cons, ih, Int.add_mul]

theorem sommeZ_const_mul {α : Type} (l : List α) (f : α → Int) (c : Int) :
    sommeZ l (fun x => c * f x) = c * sommeZ l f := by
  induction l with
  | nil => simp
  | cons x l ih => simp only [sommeZ_cons, ih, Int.mul_add]

theorem sommeZ_const {α : Type} (l : List α) (c : Int) :
    sommeZ l (fun _ => c) = (l.length : Int) * c := by
  induction l with
  | nil => simp
  | cons x l ih =>
    simp only [sommeZ_cons, ih, List.length_cons, Int.natCast_add, Int.add_mul]
    omega

/-- Échange de deux sommes finies. -/
theorem sommeZ_comm {α β : Type} (l : List α) (m : List β) (f : α → β → Int) :
    sommeZ l (fun x => sommeZ m (fun y => f x y)) =
      sommeZ m (fun y => sommeZ l (fun x => f x y)) := by
  induction l with
  | nil =>
    simp only [sommeZ_nil]
    induction m with
    | nil => rfl
    | cons y m ih => simp only [sommeZ_cons, ← ih]; omega
  | cons x l ih =>
    simp only [sommeZ_cons, ih]
    rw [← sommeZ_add]

/-! ## I. Lemme 3 : identité du rang par blocs

Chaque groupe h est un triplet (m_h, d_h, b_h) d'entiers naturels. On note
k = Σ_h m_h. La soustraction de `Nat` est la soustraction tronquée : (m − d − b)₊. -/

/-- Σ_h min(m_h, d_h + b_h) + Σ_h (m_h − d_h − b_h)₊ = Σ_h m_h. -/
theorem rang_blocs_somme (G : List (Nat × Nat × Nat)) :
    sommeN G (fun g => min g.1 (g.2.1 + g.2.2)) + sommeN G (fun g => g.1 - g.2.1 - g.2.2)
      = sommeN G (fun g => g.1) := by
  induction G with
  | nil => rfl
  | cons g G ih =>
    simp only [sommeN_cons]
    have : min g.1 (g.2.1 + g.2.2) + (g.1 - g.2.1 - g.2.2) = g.1 := by
      rcases Nat.le_total g.1 (g.2.1 + g.2.2) with h | h
      · rw [Nat.min_eq_left h]; omega
      · rw [Nat.min_eq_right h]; omega
    omega

/-- **Lemme 3, dernière égalité.** k − Σ_h min(m_h, d_h + b_h) = Σ_h (m_h − d_h − b_h)₊. -/
theorem rang_blocs (G : List (Nat × Nat × Nat)) :
    sommeN G (fun g => g.1) - sommeN G (fun g => min g.1 (g.2.1 + g.2.2))
      = sommeN G (fun g => g.1 - g.2.1 - g.2.2) := by
  have := rang_blocs_somme G
  omega

/-- **Lemme 3, conclusion.** Si rang ≤ Σ_h min(m_h, d_h + b_h) et k = Σ_h m_h,
alors k − rang ≥ ch = Σ_h (m_h − d_h − b_h)₊. -/
theorem chute_blocs (G : List (Nat × Nat × Nat)) (k rang : Nat)
    (hk : k = sommeN G (fun g => g.1))
    (hrang : rang ≤ sommeN G (fun g => min g.1 (g.2.1 + g.2.2))) :
    sommeN G (fun g => g.1 - g.2.1 - g.2.2) ≤ k - rang := by
  have := rang_blocs_somme G
  omega

/-- Comparaison avec la carte (L3) : Σ_h min(m_h, d_h + b_h) ≤ Σ_{h touché} (d_h + b_h),
un groupe étant touché quand m_h ≠ 0. -/
theorem forme_fine_meilleure (G : List (Nat × Nat × Nat)) :
    sommeN G (fun g => min g.1 (g.2.1 + g.2.2))
      ≤ sommeN G (fun g => if g.1 = 0 then 0 else g.2.1 + g.2.2) := by
  induction G with
  | nil => exact Nat.le_refl 0
  | cons g G ih =>
    simp only [sommeN_cons]
    have : min g.1 (g.2.1 + g.2.2) ≤ (if g.1 = 0 then 0 else g.2.1 + g.2.2) := by
      split
      · rename_i h; rw [h, Nat.zero_min]; exact Nat.le_refl 0
      · exact Nat.min_le_right _ _
    omega

/-! ## II. Étapes 3 et 4 : double comptage

Les occurrences tirées forment une liste `L` d'éléments d'un type `O`. Chaque occurrence a
le groupe de sa variable `gv o` et le groupe de sa clause `gc o`, dans un type de groupes `α`.
La liste `G` énumère les groupes, sans répétition, et contient tous les `gv o` et `gc o`.

* m_h = #{o : gv o = h}, b_h = #{o : gc o = h} ;
* X_h = #{o : gv o = h, gc o ≠ h} (occurrences étrangères comptées au groupe de leur variable) ;
* Y_h = #{o : gc o = h, gv o ≠ h} (occurrences étrangères comptées au groupe de leur clause). -/

section DoubleComptage

variable {α O : Type} [DecidableEq α]

/-- Indicatrice dans `Int`. -/
def ind (p : Prop) [Decidable p] : Int := if p then 1 else 0

def compteM (L : List O) (gv : O → α) (h : α) : Int := sommeZ L (fun o => ind (gv o = h))
def compteB (L : List O) (gc : O → α) (h : α) : Int := sommeZ L (fun o => ind (gc o = h))
def compteX (L : List O) (gv gc : O → α) (h : α) : Int :=
  sommeZ L (fun o => ind (gv o = h ∧ gc o ≠ h))
def compteY (L : List O) (gv gc : O → α) (h : α) : Int :=
  sommeZ L (fun o => ind (gc o = h ∧ gv o ≠ h))

theorem somme_hors (G : List α) (x : α) (hx : x ∉ G) (f : α → Int) :
    sommeZ G (fun h => if x = h then f h else 0) = 0 := by
  induction G with
  | nil => rfl
  | cons y G ih =>
    simp only [sommeZ_cons]
    have hxy : x ≠ y := fun e => hx (e ▸ List.mem_cons_self ..)
    rw [if_neg hxy, ih (fun hm => hx (List.mem_cons_of_mem _ hm))]
    omega

/-- Sélection : sur une liste sans répétition qui contient x, Σ_h [x = h] f(h) = f(x). -/
theorem somme_selection (G : List α) (hG : G.Nodup) (x : α) (hx : x ∈ G) (f : α → Int) :
    sommeZ G (fun h => if x = h then f h else 0) = f x := by
  induction G with
  | nil => cases hx
  | cons y G ih =>
    simp only [sommeZ_cons]
    have hyG : y ∉ G := (List.nodup_cons.mp hG).1
    have hnd : G.Nodup := (List.nodup_cons.mp hG).2
    by_cases hxy : x = y
    · subst hxy
      rw [if_pos rfl, somme_hors G x hyG f]
      omega
    · rw [if_neg hxy]
      have hxG : x ∈ G := by
        cases List.mem_cons.mp hx with
        | inl e => exact absurd e hxy
        | inr h => exact h
      rw [ih hnd hxG]
      omega

theorem somme_X_par_occurrence (G : List α) (hG : G.Nodup) (gv gc : O → α) (o : O)
    (hv : gv o ∈ G) :
    sommeZ G (fun h => ind (gv o = h ∧ gc o ≠ h)) = ind (gc o ≠ gv o) := by
  have : (fun h => ind (gv o = h ∧ gc o ≠ h)) =
      (fun h => if gv o = h then ind (gc o ≠ h) else 0) := by
    funext h
    unfold ind
    by_cases e : gv o = h <;> simp [e]
  rw [this, somme_selection G hG (gv o) hv]

theorem somme_Y_par_occurrence (G : List α) (hG : G.Nodup) (gv gc : O → α) (o : O)
    (hc : gc o ∈ G) :
    sommeZ G (fun h => ind (gc o = h ∧ gv o ≠ h)) = ind (gc o ≠ gv o) := by
  have : (fun h => ind (gc o = h ∧ gv o ≠ h)) =
      (fun h => if gc o = h then ind (gv o ≠ h) else 0) := by
    funext h
    unfold ind
    by_cases e : gc o = h <;> simp [e]
  rw [this, somme_selection G hG (gc o) hc]
  unfold ind
  by_cases e : gc o = gv o <;> simp [e, Ne.symm]

/-- **Étape 4, double comptage.** Σ_h X_h = Σ_h Y_h : chaque occurrence étrangère compte une fois
dans X, au groupe de sa variable, et une fois dans Y, au groupe de sa clause. -/
theorem somme_X_egale_somme_Y (L : List O) (G : List α) (hG : G.Nodup) (gv gc : O → α)
    (hv : ∀ o ∈ L, gv o ∈ G) (hc : ∀ o ∈ L, gc o ∈ G) :
    sommeZ G (compteX L gv gc) = sommeZ G (compteY L gv gc) := by
  unfold compteX compteY
  rw [← sommeZ_comm L G (fun o h => ind (gv o = h ∧ gc o ≠ h)),
      ← sommeZ_comm L G (fun o h => ind (gc o = h ∧ gv o ≠ h))]
  have e1 : ∀ o ∈ L, sommeZ G (fun h => ind (gv o = h ∧ gc o ≠ h)) = ind (gc o ≠ gv o) :=
    fun o ho => somme_X_par_occurrence G hG gv gc o (hv o ho)
  have e2 : ∀ o ∈ L, sommeZ G (fun h => ind (gc o = h ∧ gv o ≠ h)) = ind (gc o ≠ gv o) :=
    fun o ho => somme_Y_par_occurrence G hG gv gc o (hc o ho)
  have l1 := sommeZ_le L _ _ (fun o ho => Int.le_of_eq (e1 o ho))
  have l2 := sommeZ_le L _ _ (fun o ho => Int.le_of_eq (e1 o ho).symm)
  have l3 := sommeZ_le L _ _ (fun o ho => Int.le_of_eq (e2 o ho))
  have l4 := sommeZ_le L _ _ (fun o ho => Int.le_of_eq (e2 o ho).symm)
  omega

/-- **Étape 3.** m_h − b_h = X_h − Y_h : une occurrence non étrangère compte dans m_h et b_h. -/
theorem m_moins_b (L : List O) (gv gc : O → α) (h : α) :
    compteM L gv h - compteB L gc h = compteX L gv gc h - compteY L gv gc h := by
  unfold compteM compteB compteX compteY
  rw [← sommeZ_sub, ← sommeZ_sub]
  apply Int.le_antisymm <;> apply sommeZ_le <;> intro o _ <;> unfold ind <;>
    by_cases e1 : gv o = h <;> by_cases e2 : gc o = h <;> simp [e1, e2]

/-- **Étape 4.** Σ_h (X_h − Y_h − d_h) = −Σ_h d_h (dans ℤ) : avec Z_h = X_h − Y_h − d_{t,h},
Σ_h Z_h = −ρ_t pour chaque tirage, donc aussi en espérance. -/
theorem somme_Z (L : List O) (G : List α) (hG : G.Nodup) (gv gc : O → α)
    (hv : ∀ o ∈ L, gv o ∈ G) (hc : ∀ o ∈ L, gc o ∈ G) (d : α → Int) :
    sommeZ G (fun h => compteX L gv gc h - compteY L gv gc h - d h) = - sommeZ G d := by
  rw [sommeZ_sub, sommeZ_sub, somme_X_egale_somme_Y L G hG gv gc hv hc]
  omega

end DoubleComptage

/-! ## III. Étape 2 : principe des tiroirs pondéré -/

/-- Si Σ_t y_t < (Σ_t w_t)·p, il existe t avec y_t < w_t·p. -/
theorem tiroirs_ponderes {β : Type} (l : List β) (w y : β → Int) (p : Int)
    (h : sommeZ l y < sommeZ l w * p) : ∃ t ∈ l, y t < w t * p := by
  induction l with
  | nil => simp at h
  | cons x l ih =>
    simp only [sommeZ_cons, Int.add_mul] at h
    by_cases hx : y x < w x * p
    · exact ⟨x, List.mem_cons_self .., hx⟩
    · have : sommeZ l y < sommeZ l w * p := by omega
      obtain ⟨t, ht, hyt⟩ := ih this
      exact ⟨t, List.mem_cons_of_mem _ ht, hyt⟩

/-- **Étape 2 du théorème 13.** Points t de la liste `X`, ordres q_t, chutes moyennes
D_t = d_t / c (c > 0), probabilité π = a / b (a, b > 0). Si Σ_t (q_t + 1) ≥ 3nR + 1 (fait 6,
M = 3n) et Σ_t D_t ≤ π·n·R (étape 1), alors il existe t avec (q_t + 1)·π > 3·D_t,
écrit sans fraction : 3·b·d_t < (q_t + 1)·(a·c). -/
theorem etape2 {β : Type} (X : List β) (q : β → Nat) (d : β → Int) (a b c n R : Int)
    (ha : 0 < a) (hc : 0 < c)
    (hHermite : 3 * n * R + 1 ≤ sommeZ X (fun t => (q t : Int) + 1))
    (hD : b * sommeZ X d ≤ a * c * n * R) :
    ∃ t ∈ X, 3 * b * d t < ((q t : Int) + 1) * (a * c) := by
  apply tiroirs_ponderes X (fun t => (q t : Int) + 1) (fun t => 3 * b * d t) (a * c)
  have hac : 0 < a * c := Int.mul_pos ha hc
  have h1 : sommeZ X (fun t => 3 * b * d t) = 3 * (b * sommeZ X d) := by
    rw [sommeZ_const_mul X d (3 * b), Int.mul_assoc]
  have h2 : (3 * n * R + 1) * (a * c) ≤ sommeZ X (fun t => (q t : Int) + 1) * (a * c) :=
    Int.mul_le_mul_of_nonneg_right hHermite (Int.le_of_lt hac)
  have h3 : (3 * n * R + 1) * (a * c) = 3 * (a * c * n * R) + a * c := by grind
  rw [h1]
  omega

/-! ## IV. Étape 4 : partie positive -/

/-- Valeur absolue dans `Int`. -/
def absZ (z : Int) : Int := if 0 ≤ z then z else -z
/-- Partie positive z₊ dans `Int`. -/
def posZ (z : Int) : Int := if 0 ≤ z then z else 0

/-- z₊ = (z + |z|)/2, écrit 2·z₊ = z + |z|. -/
theorem partie_positive (z : Int) : 2 * posZ z = z + absZ z := by
  unfold posZ absZ; split <;> omega

/-- |z| ≥ |z − m| − |m|. -/
theorem triangle_decale (z m : Int) : absZ (z - m) - absZ m ≤ absZ z := by
  unfold absZ; split <;> split <;> split <;> omega

theorem abs_sub_le (a b : Int) : absZ (a - b) ≤ absZ a + absZ b := by
  unfold absZ; split <;> split <;> split <;> omega

theorem abs_mul_nonneg (N z : Int) (hN : 0 ≤ N) : absZ (N * z) = N * absZ z := by
  unfold absZ
  by_cases hz : 0 ≤ z
  · rw [if_pos (Int.mul_nonneg hN hz), if_pos hz]
  · rw [if_neg hz]
    by_cases hNz : 0 ≤ N * z
    · rw [if_pos hNz]
      have : N * z ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hN (by omega)
      have : N * z = 0 := by omega
      rw [this, Int.mul_neg]; omega
    · rw [if_neg hNz, Int.mul_neg]

theorem abs_somme (l : List Int) : absZ (sommeZ l id) ≤ sommeZ l absZ := by
  induction l with
  | nil => simp [absZ]
  | cons z l ih =>
    simp only [sommeZ_cons, id]
    have : absZ (z + sommeZ l id) ≤ absZ z + absZ (sommeZ l id) := by
      unfold absZ; split <;> split <;> split <;> omega
    omega

/-- **Étape 4, forme en espérance pour une loi uniforme sur une liste finie.**
Les valeurs de Z sont les éléments de `l` (répétitions permises : toute loi à probabilités
rationnelles s'écrit ainsi). Avec N = |l| et S = Σ z, donc EZ = S/N, l'inégalité
E Z₊ ≥ ½·EZ + ¼·E|Z − EZ| s'écrit, multipliée par 4N² :
4N·Σ z₊ ≥ 2N·S + Σ |N·z − S|. -/
theorem partie_positive_moyenne (l : List Int) :
    2 * (l.length : Int) * sommeZ l id + sommeZ l (fun z => absZ ((l.length : Int) * z - sommeZ l id))
      ≤ 4 * (l.length : Int) * sommeZ l posZ := by
  generalize hN : (l.length : Int) = N
  generalize hS : sommeZ l id = S
  have hN0 : 0 ≤ N := by rw [← hN]; exact Int.natCast_nonneg _
  -- Σ |N z − S| ≤ N·Σ|z| + N·|S|
  have h1 : sommeZ l (fun z => absZ (N * z - S)) ≤ sommeZ l (fun z => N * absZ z + absZ S) :=
    sommeZ_le l _ _ (fun z _ => by
      have := abs_sub_le (N * z) S
      rw [abs_mul_nonneg N z hN0] at this
      exact this)
  have h2 : sommeZ l (fun z => N * absZ z + absZ S) = N * sommeZ l absZ + N * absZ S := by
    rw [sommeZ_add, sommeZ_const_mul, sommeZ_const, hN]
  -- |S| ≤ Σ |z|
  have h3 : absZ S ≤ sommeZ l absZ := by rw [← hS]; exact abs_somme l
  have h4 : N * absZ S ≤ N * sommeZ l absZ := Int.mul_le_mul_of_nonneg_left h3 hN0
  -- 2 Σ z₊ = S + Σ |z|
  have h5 : 2 * sommeZ l posZ = S + sommeZ l absZ := by
    rw [← sommeZ_const_mul, ← hS]
    have : (fun z => 2 * posZ z) = (fun z => id z + absZ z) := by
      funext z; exact partie_positive z
    rw [this, sommeZ_add]
  have h6 : 4 * N * sommeZ l posZ = 2 * N * S + 2 * (N * sommeZ l absZ) := by
    have : 4 * N * sommeZ l posZ = 2 * N * (2 * sommeZ l posZ) := by grind
    rw [this, h5]; grind
  omega

/-! ## V. Étape 8 et théorème 11 : l'arithmétique finale, sur ℚ

Notations de l'étape 8 : A = 3θn/64, B = 9S̄ρ̄/(2θ), x = 2B/A. Les définitions sont données
sans division : A·64 = 3θn, B·(2θ) = 9S̄ρ̄, x·A = 2B. `q1` désigne q_t + 1. -/

section Etape8

variable (θ n S ρ A B x : Rat)

/-- x = 192·S̄ρ̄/(θ²n), écrit x·θ²·n = 192·S̄·ρ̄. -/
theorem x_formule (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ) (hx : x * A = 2 * B) :
    x * θ * θ * n = 192 * S * ρ := by grind

/-- **Étape 7 → étape 8.** Hypothèses : π ∈ ]0, ½], π·3S̄ = λθ, 4S̄ ≤ θn, M ≥ 1 (M tient
lieu de max(1, √λ)), et la minoration de l'étape 7 multipliée par 16 :
16·D ≥ (1 − π)·π·(θn − 2S̄)/M − 8ρ̄. Conclusion : 3D/π ≥ A/M − B/λ. -/
theorem etape7_vers_8 (lam M π D : Rat) (hθ : 0 < θ) (hS : 0 < S) (hlam : 0 < lam)
    (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ)
    (hSn : 4 * S ≤ θ * n) (hM : 1 ≤ M) (hπ0 : 0 < π) (hπ2 : 2 * π ≤ 1)
    (hπ : π * (3 * S) = lam * θ)
    (hD : (1 - π) * π * (θ * n - 2 * S) * M⁻¹ - 8 * ρ ≤ 16 * D) :
    A * M⁻¹ - B * lam⁻¹ ≤ 3 * D * π⁻¹ := by
  have hM0 : 0 < M := by grind
  have hMi : 0 < M⁻¹ := Rat.inv_pos.mpr hM0
  have hπi : 0 < π⁻¹ := Rat.inv_pos.mpr hπ0
  have hu : θ * n ≤ 2 * (θ * n - 2 * S) := by grind
  have hu0 : 0 ≤ θ * n - 2 * S := by grind
  have hP1 : 1 * (θ * n - 2 * S) ≤ (2 * (1 - π)) * (θ * n - 2 * S) :=
    Rat.mul_le_mul_of_nonneg_right (by grind) hu0
  have hP3 : 16 * A ≤ 3 * ((1 - π) * (θ * n - 2 * S)) := by grind
  have hP4 : 16 * A * M⁻¹ ≤ 3 * ((1 - π) * (θ * n - 2 * S)) * M⁻¹ :=
    Rat.mul_le_mul_of_nonneg_right hP3 (Rat.le_of_lt hMi)
  have hD3 : 3 * π⁻¹ * ((1 - π) * π * (θ * n - 2 * S) * M⁻¹ - 8 * ρ) ≤ 3 * π⁻¹ * (16 * D) :=
    Rat.mul_le_mul_of_nonneg_left hD (Rat.le_of_lt (by grind))
  have hθ0 : θ ≠ 0 := by grind
  have hπ00 : π ≠ 0 := by grind
  have hlam0 : lam ≠ 0 := by grind
  have hS0 : S ≠ 0 := by grind
  have e1 : 3 * π⁻¹ * ((1 - π) * π * (θ * n - 2 * S) * M⁻¹ - 8 * ρ)
      = 3 * ((1 - π) * (θ * n - 2 * S)) * M⁻¹ - 24 * ρ * π⁻¹ := by grind
  have e2 : 24 * ρ * π⁻¹ = 16 * B * lam⁻¹ := by grind
  rw [e1, e2] at hD3
  grind

/-- **Étape 8, cas 1** (x < 1, λ = 1) : q_t + 1 > A − B entraîne q_t + 1 > 3θn/128. -/
theorem cas1 (q1 : Rat) (hθ : 0 < θ) (hn : 0 < n)
    (hA : A * 64 = 3 * θ * n) (hx : x * A = 2 * B) (hx1 : x < 1) (h : A - B < q1) :
    3 * θ * n < 128 * q1 := by
  have hA0 : 0 < A := by
    have : 0 < θ * n := Rat.mul_pos hθ hn
    grind
  have : A * x < A * 1 := Rat.mul_lt_mul_of_pos_left hx1 hA0
  grind

/-- **Étape 8, cas 2** (1 ≤ x, λ = x²) : q_t + 1 > A/x − B/x² entraîne
θ³n² < 8192·S̄ρ̄·(q_t + 1), c'est-à-dire q_t + 1 > θ³n²/(8192·S̄ρ̄). -/
theorem cas2 (q1 : Rat) (hθ : 0 < θ) (hn : 0 < n)
    (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ) (hx : x * A = 2 * B)
    (hx1 : 1 ≤ x) (h : A * x⁻¹ - B * (x * x)⁻¹ < q1) :
    θ * θ * θ * n * n < 8192 * S * ρ * q1 := by
  have hx0 : 0 < x := by grind
  have hxx : 0 < x * x := Rat.mul_pos hx0 hx0
  have h1 := Rat.mul_lt_mul_of_pos_left h hxx
  have hx00 : x ≠ 0 := by grind
  have e1 : x * x * (A * x⁻¹ - B * (x * x)⁻¹) = A * x - B := by grind
  rw [e1] at h1
  have h2 : x * A < x * (2 * q1 * x) := by grind
  have h3 : A < 2 * q1 * x := Rat.lt_of_mul_lt_mul_left h2 (Rat.le_of_lt hx0)
  have hc : 0 < θ * θ * n := Rat.mul_pos (Rat.mul_pos hθ hθ) hn
  have h4 : θ * θ * n * A < θ * θ * n * (2 * q1 * x) := Rat.mul_lt_mul_of_pos_left h3 hc
  have hxf := x_formule θ n S ρ A B x hA hB hx
  have e2 : θ * θ * n * A * 64 = 3 * (θ * θ * θ * n * n) := by
    rw [Rat.mul_assoc (θ * θ * n) A 64, hA]; grind
  have e3 : θ * θ * n * (2 * q1 * x) = 2 * q1 * (x * θ * θ * n) := by grind
  rw [e3, hxf] at h4
  have h5 : θ * θ * n * A * 64 < 2 * q1 * (192 * S * ρ) * 64 :=
    Rat.mul_lt_mul_of_pos_right h4 (by decide)
  rw [e2] at h5
  have e4 : 2 * q1 * (192 * S * ρ) * 64 = 3 * (8192 * S * ρ * q1) := by grind
  rw [e4] at h5
  exact Rat.lt_of_mul_lt_mul_left h5 (by decide)

/-- **Étape 8, cas 2 : π ≤ ½.** Si x²·2θ ≤ 3S̄, alors π = x²θ/(3S̄) vérifie 2π ≤ 1. -/
theorem cas2_pi (hS : 0 < S) (hx2 : x * x * (2 * θ) ≤ 3 * S) : 2 * (x * x * θ * (3 * S)⁻¹) ≤ 1 := by
  have hSi : 0 < (3 * S)⁻¹ := Rat.inv_pos.mpr (by grind)
  have := Rat.mul_le_mul_of_nonneg_right hx2 (Rat.le_of_lt hSi)
  have hS0 : S ≠ 0 := by grind
  grind

/-- **Étape 8, cas 3** (x² > 3S̄/(2θ)) : S̄·ρ̄² > θ³n²/24576, écrit θ³n² < 24576·S̄ρ̄². -/
theorem cas3 (hθ : 0 < θ) (hn : 0 < n) (hS : 0 < S)
    (hA : A * 64 = 3 * θ * n) (hB : B * (2 * θ) = 9 * S * ρ) (hx : x * A = 2 * B)
    (hx3 : 3 * S < x * x * (2 * θ)) :
    θ * θ * θ * n * n < 24576 * (S * ρ * ρ) := by
  have hc : 0 < θ * θ * θ * n * n :=
    Rat.mul_pos (Rat.mul_pos (Rat.mul_pos (Rat.mul_pos hθ hθ) hθ) hn) hn
  have h1 := Rat.mul_lt_mul_of_pos_left hx3 hc
  have hxf := x_formule θ n S ρ A B x hA hB hx
  have e : θ * θ * θ * n * n * (x * x * (2 * θ)) = 2 * ((x * θ * θ * n) * (x * θ * θ * n)) := by
    grind
  rw [e, hxf] at h1
  have h2 : 3 * S * (θ * θ * θ * n * n) < 3 * S * (24576 * (S * ρ * ρ)) := by grind
  exact Rat.lt_of_mul_lt_mul_left h2 (by grind)

end Etape8

/-- **Cas 2 → plancher.** Si Y < 8192·S̄ρ̄·(q_t + 1), avec 0 ≤ S̄, ρ̄ ≤ E et q_t + 1 ≤ E + 1
(fait 0 : S̄ ≤ E, ρ̄ ≤ E, q_t ≤ E hors du cas E ≥ ⌊n/2⌋), alors Y < 8192·(E + 1)³. -/
theorem cas2_cube (Y S ρ q1 E : Rat) (hS0 : 0 ≤ S) (hρ0 : 0 ≤ ρ) (hq0 : 0 ≤ q1)
    (hS : S ≤ E) (hρ : ρ ≤ E) (hq : q1 ≤ E + 1) (h : Y < 8192 * S * ρ * q1) :
    Y < 8192 * ((E + 1) * (E + 1) * (E + 1)) := by
  have hE : 0 ≤ E := by grind
  have a1 : S * ρ ≤ E * ρ := Rat.mul_le_mul_of_nonneg_right hS hρ0
  have a2 : E * ρ ≤ E * E := Rat.mul_le_mul_of_nonneg_left hρ hE
  have a3 : S * ρ * q1 ≤ E * E * q1 := Rat.mul_le_mul_of_nonneg_right (by grind) hq0
  have a4 : E * E * q1 ≤ E * E * (E + 1) := Rat.mul_le_mul_of_nonneg_left hq (Rat.mul_nonneg hE hE)
  have b1 : E * E ≤ E * (E + 1) := Rat.mul_le_mul_of_nonneg_left (by grind) hE
  have b2 : E * (E + 1) ≤ (E + 1) * (E + 1) := Rat.mul_le_mul_of_nonneg_right (by grind) (by grind)
  have a6 : E * E * (E + 1) ≤ (E + 1) * (E + 1) * (E + 1) :=
    Rat.mul_le_mul_of_nonneg_right (by grind) (by grind)
  grind

/-- **Cas 3 → plancher.** Si Y < 24576·S̄ρ̄², avec 0 ≤ S̄, ρ̄ ≤ E, alors Y < 24576·E³. -/
theorem cas3_cube (Y S ρ E : Rat) (hS0 : 0 ≤ S) (hρ0 : 0 ≤ ρ) (hS : S ≤ E) (hρ : ρ ≤ E)
    (h : Y < 24576 * (S * ρ * ρ)) : Y < 24576 * (E * E * E) := by
  have hE : 0 ≤ E := by grind
  have a1 : S * ρ ≤ E * ρ := Rat.mul_le_mul_of_nonneg_right hS hρ0
  have a2 : E * ρ ≤ E * E := Rat.mul_le_mul_of_nonneg_left hρ hE
  have a3 : S * ρ * ρ ≤ E * E * ρ := Rat.mul_le_mul_of_nonneg_right (by grind) hρ0
  have a4 : E * E * ρ ≤ E * E * E := Rat.mul_le_mul_of_nonneg_left hρ (Rat.mul_nonneg hE hE)
  grind

/-- **Théorème 11, dernière ligne.** Si 3·s(1 + ρ) > 2θn avec 0 ≤ s, ρ ≤ E, alors
3·(E + 1)² > 2θn, c'est-à-dire (E + 1)² > 2θn/3. -/
theorem theoreme11_carre (θn s ρ E : Rat) (hs0 : 0 ≤ s) (hρ0 : 0 ≤ ρ) (hs : s ≤ E) (hρ : ρ ≤ E)
    (h : 2 * θn < 3 * (s * (1 + ρ))) : 2 * θn < 3 * ((E + 1) * (E + 1)) := by
  have hE : 0 ≤ E := by grind
  have a1 : s * (1 + ρ) ≤ E * (1 + ρ) := Rat.mul_le_mul_of_nonneg_right hs (by grind)
  have a2 : E * (1 + ρ) ≤ E * (E + 1) := Rat.mul_le_mul_of_nonneg_left (by grind) hE
  have a3 : E * (E + 1) ≤ (E + 1) * (E + 1) := Rat.mul_le_mul_of_nonneg_right (by grind) (by grind)
  grind

/-- **Étape 6, masse des groupes légers.** Avec K = 2S̄/θ :
π(θn − S̄) − (n/K)·πS̄ = π(θn/2 − S̄), écrit en doublant les deux membres. -/
theorem etape6_masse (θ n S π : Rat) (hθ : θ ≠ 0) (hS : S ≠ 0) :
    2 * (π * (θ * n - S) - n * (2 * S * θ⁻¹)⁻¹ * π * S) = π * (θ * n - 2 * S) := by grind

/-- **Étape 6, variance.** π(S̄ + K) ≤ 3πS̄/θ avec K = 2S̄/θ, quand 0 < θ ≤ 1 et π, S̄ ≥ 0. -/
theorem etape6_variance (θ S π : Rat) (hθ : 0 < θ) (hθ1 : θ ≤ 1) (hS : 0 ≤ S) (hπ : 0 ≤ π) :
    π * (S + 2 * S * θ⁻¹) ≤ 3 * π * S * θ⁻¹ := by
  have hθi : 0 < θ⁻¹ := Rat.inv_pos.mpr hθ
  have h1 : S * θ ≤ S * 1 := Rat.mul_le_mul_of_nonneg_left hθ1 hS
  have h2 : S * θ * θ⁻¹ ≤ S * 1 * θ⁻¹ := Rat.mul_le_mul_of_nonneg_right h1 (Rat.le_of_lt hθi)
  have hθ0 : θ ≠ 0 := by grind
  have e : S * θ * θ⁻¹ = S := by
    rw [Rat.mul_assoc, Rat.mul_inv_cancel θ hθ0, Rat.mul_one]
  have h3 : S ≤ S * θ⁻¹ := by rw [e, Rat.mul_one] at h2; exact h2
  have h4 : π * S ≤ π * (S * θ⁻¹) := Rat.mul_le_mul_of_nonneg_left h3 hπ
  grind

/-! ### Constantes et arrondis (calculs exacts sur `Nat`, par `decide`) -/

/-- A = (3/8)·(1/2)·(1/4)·θn = 3θn/64 ; x = 2B/A = 192·S̄ρ̄/(θ²n) (9·64 = 192·3) ;
A²/(4B) = θ³n²/(8192·S̄ρ̄) (9·8192 = 4096·18) ; cas 3 : 192² = 36864 et 2·36864 = 3·24576. -/
theorem constantes :
    3 * 64 = 3 * (8 * 2 * 4) ∧ 9 * 64 = 192 * 3 ∧ 9 * 8192 = 4096 * 18 ∧
    192 * 192 = 36864 ∧ 2 * 36864 = 3 * 24576 := by decide

/-- 8192^{1/3} ∈ ]20,15 ; 20,16] : l'arrondi 20,16 est un arrondi par excès, correct
pour E > θn^{2/3}/20,16 − 1. -/
theorem arrondi_20_16 : 2015 ^ 3 < 8192 * 10 ^ 6 ∧ 8192 * 10 ^ 6 ≤ 2016 ^ 3 := by decide

/-- 24576^{1/3} ∈ ]29,07 ; 29,08[ : 29,07 est un arrondi par **défaut**. Le cas 3 donne
E > θn^{2/3}/24576^{1/3}, qui n'entraîne pas E > θn^{2/3}/29,07. -/
theorem arrondi_29_07 : 2907 ^ 3 < 24576 * 10 ^ 6 ∧ 24576 * 10 ^ 6 < 2908 ^ 3 := by decide

/-- Témoin : E = 1 et θ³n² = 24575 vérifient 24576·E³ > θ³n², mais 29,07³·E³ ≤ θ³n²,
c'est-à-dire E ≤ θn^{2/3}/29,07. -/
theorem temoin_29_07 : 24575 < 24576 * 1 ^ 3 ∧ 2907 ^ 3 * 1 ^ 3 ≤ 24575 * 10 ^ 6 := by decide

/-- 29,1 est un arrondi par excès de 24576^{1/3} : 29,1³ > 24576. -/
theorem arrondi_29_1 : 24576 * 10 ^ 3 < 291 ^ 3 := by decide

/-- Pour n ≥ 4 : 3θn/128 ≥ θn^{2/3}/29,1, car (3·29,1)³·n ≥ 128³ ; écrit en entiers
1280³ ≤ 873³·n. -/
theorem seuil_n (n : Nat) (hn : 4 ≤ n) : 1280 ^ 3 ≤ 873 ^ 3 * n := by
  have : 1280 ^ 3 ≤ 873 ^ 3 * 4 := by decide
  have : 873 ^ 3 * 4 ≤ 873 ^ 3 * n := Nat.mul_le_mul_left _ hn
  omega

/-- Pour n = 3, l'inégalité précédente tombe ; le plancher y est négatif. -/
theorem seuil_n3 : 873 ^ 3 * 3 < 1280 ^ 3 := by decide

/-! ## VI. Corollaire 8 et proposition 10 : arithmétique -/

/-- **Corollaire 8.** Si (k − d)·p ≤ kR avec d < k, alors p ≤ ⌊kR/(k − d)⌋. -/
theorem logement_points (k d R p : Nat) (hd : d < k) (h : (k - d) * p ≤ k * R) :
    p ≤ k * R / (k - d) :=
  (Nat.le_div_iff_mul_le (by omega)).mpr (by rw [Nat.mul_comm]; exact h)

/-- **Proposition 10.** m = ⌊kR/(k − d)⌋ vérifie m·(k − d) ≤ kR. -/
theorem m_admissible (k d R : Nat) : k * R / (k - d) * (k - d) ≤ k * R :=
  Nat.div_mul_le_self _ _

/-- **Corollaire 8, d = 1.** ⌊kR/(k − 1)⌋ = R + ⌊R/(k − 1)⌋ pour k ≥ 2. -/
theorem d_egal_un (k R : Nat) (hk : 2 ≤ k) : k * R / (k - 1) = R + R / (k - 1) := by
  have e : k * R = R + (k - 1) * R := by
    have : k = (k - 1) + 1 := by omega
    conv => lhs; rw [this]
    rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]
  rw [e, Nat.add_mul_div_left _ _ (by omega), Nat.add_comm]

/-- … et = R dès k ≥ R + 2. -/
theorem d_egal_un_grand (k R : Nat) (hk : R + 2 ≤ k) : k * R / (k - 1) = R := by
  rw [d_egal_un k R (by omega), Nat.div_eq_of_lt (by omega)]
  rfl

/-- k = 2, d = 1 : la borne vaut 2R (Dias et Lima). -/
theorem k2_d1 (R : Nat) : 2 * R / (2 - 1) = 2 * R := by simp

/-- **Proposition 10, tourniquet.** Deux positions i < j < i + k ont des restes distincts
modulo k : les e ≤ k copies consécutives d'un même point vont à des entrées distinctes. -/
theorem tourniquet_distinct (k i j : Nat) (hij : i < j) (hjk : j < i + k) : i % k ≠ j % k := by
  intro h
  have hd : k ∣ j - i := Nat.sub_mod_eq_zero_of_mod_eq h.symm |> Nat.dvd_of_mod_eq_zero
  have := Nat.le_of_dvd (by omega) hd
  omega

/-- **Proposition 10, charge.** Si m·e ≤ kR, chaque entrée reçoit au plus ⌈me/k⌉ ≤ R points. -/
theorem tourniquet_charge (m e k R : Nat) (hk : 0 < k) (h : m * e ≤ k * R) :
    (m * e + k - 1) / k ≤ R := by
  have : (m * e + k - 1) / k < R + 1 := by
    rw [Nat.div_lt_iff_lt_mul hk]
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm R k]
    omega
  omega

/-! ## VII. Chute de rang dans un cas concret : matrices 2 × 2 de polynômes

Un polynôme à coefficients entiers est la liste de ses coefficients, du degré 0 vers le haut.
On définit l'évaluation (Horner), la somme, l'opposé et le produit, on montre que l'évaluation
les respecte, puis on applique au déterminant d'une matrice 2 × 2. -/

namespace Poly

abbrev P := List Int

def eval : P → Int → Int
  | [], _ => 0
  | a :: p, t => a + t * eval p t

def add : P → P → P
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: add p q

def neg (p : P) : P := p.map (fun a => -a)

def scale (c : Int) (p : P) : P := p.map (fun a => c * a)

def mul : P → P → P
  | [], _ => []
  | a :: p, q => add (scale a q) (0 :: mul p q)

theorem eval_add (p q : P) (t : Int) : eval (add p q) t = eval p t + eval q t := by
  induction p generalizing q with
  | nil => simp [add, eval]
  | cons a p ih =>
    cases q with
    | nil => simp [add, eval]
    | cons b q => simp only [add, eval, ih]; grind

theorem eval_neg (p : P) (t : Int) : eval (neg p) t = - eval p t := by
  induction p with
  | nil => simp [neg, eval]
  | cons a p ih =>
    simp only [neg, List.map_cons, eval] at ih ⊢
    rw [ih]; grind

theorem eval_scale (c : Int) (p : P) (t : Int) : eval (scale c p) t = c * eval p t := by
  induction p with
  | nil => simp [scale, eval]
  | cons a p ih =>
    simp only [scale, List.map_cons, eval] at ih ⊢
    rw [ih]; grind

theorem eval_mul (p q : P) (t : Int) : eval (mul p q) t = eval p t * eval q t := by
  induction p with
  | nil => simp [mul, eval]
  | cons a p ih =>
    simp only [mul, eval_add, eval_scale, eval, ih]; grind

/-- Déterminant d'une matrice 2 × 2 de polynômes : N₁₁N₂₂ − N₁₂N₂₁. -/
def det2 (n11 n12 n21 n22 : P) : P := add (mul n11 n22) (neg (mul n12 n21))

theorem eval_det2 (n11 n12 n21 n22 : P) (t : Int) :
    eval (det2 n11 n12 n21 n22) t = eval n11 t * eval n22 t - eval n12 t * eval n21 t := by
  simp only [det2, eval_add, eval_neg, eval_mul]; grind

/-- **Chute de rang, k = 2, rang ≤ 1 en t.** Si les deux lignes de N(t) sont liées
(α·ligne₁ + β·ligne₂ = 0 avec (α, β) ≠ (0, 0)), le déterminant s'annule en t. -/
theorem det2_nul (n11 n12 n21 n22 : P) (t α β : Int) (hαβ : α ≠ 0 ∨ β ≠ 0)
    (h1 : α * eval n11 t + β * eval n21 t = 0) (h2 : α * eval n12 t + β * eval n22 t = 0) :
    eval (det2 n11 n12 n21 n22) t = 0 := by
  rw [eval_det2]
  generalize eval n11 t = a at *
  generalize eval n12 t = b at *
  generalize eval n21 t = c at *
  generalize eval n22 t = d at *
  have hα : α * (a * d - b * c) = 0 := by
    have : α * (a * d - b * c) = a * (α * d) - b * (α * c) := by grind
    rw [this]
    have e1 : α * a = - (β * c) := by omega
    have e2 : α * b = - (β * d) := by omega
    grind
  have hβ : β * (a * d - b * c) = 0 := by
    have e1 : β * c = - (α * a) := by omega
    have e2 : β * d = - (α * b) := by omega
    grind
  cases hαβ with
  | inl h => exact (Int.mul_eq_zero.mp hα).resolve_left h
  | inr h => exact (Int.mul_eq_zero.mp hβ).resolve_left h

/-- Quotient de Horner par (T − t). -/
def quot : P → Int → P
  | [], _ => []
  | _ :: p, t => eval p t :: quot p t

/-- **Facteur (T − t).** p(x) = (x − t)·Q(x) + p(t) pour tout x, avec Q = quot p t. -/
theorem division_lineaire (p : P) (t x : Int) :
    eval p x = (x - t) * eval (quot p t) x + eval p t := by
  induction p with
  | nil => simp [eval, quot]
  | cons a p ih =>
    simp only [eval, quot]
    rw [ih]; grind

/-- **Lemme 1, k = 2, rang ≤ 1 en t, forme fonctionnelle.** Si les lignes de N(t) sont liées,
det N(x) = (x − t)·Q(x) pour tout x : (T − t) divise le déterminant. -/
theorem det2_divisible (n11 n12 n21 n22 : P) (t α β : Int) (hαβ : α ≠ 0 ∨ β ≠ 0)
    (h1 : α * eval n11 t + β * eval n21 t = 0) (h2 : α * eval n12 t + β * eval n22 t = 0) :
    ∀ x, eval (det2 n11 n12 n21 n22) x = (x - t) * eval (quot (det2 n11 n12 n21 n22) t) x := by
  intro x
  rw [division_lineaire (det2 n11 n12 n21 n22) t x, det2_nul n11 n12 n21 n22 t α β hαβ h1 h2]
  grind

/-- **Lemme 1, k = 2, rang 0 en t.** Si N(t) = 0, det N(x) = (x − t)²·Q(x) pour tout x. -/
theorem det2_divisible_carre (n11 n12 n21 n22 : P) (t : Int)
    (h11 : eval n11 t = 0) (h12 : eval n12 t = 0) (h21 : eval n21 t = 0) (h22 : eval n22 t = 0) :
    ∀ x, eval (det2 n11 n12 n21 n22) x = (x - t) * (x - t) *
      (eval (quot n11 t) x * eval (quot n22 t) x - eval (quot n12 t) x * eval (quot n21 t) x) := by
  intro x
  rw [eval_det2, division_lineaire n11 t x, division_lineaire n12 t x,
    division_lineaire n21 t x, division_lineaire n22 t x, h11, h12, h21, h22]
  grind

/-- Exemple : N(T) = [[1, T], [T, 1]], det = 1 − T², nul en t = 1, où les deux lignes
sont égales. -/
example : eval (det2 [1] [0, 1] [0, 1] [1]) 1 = 0 := by decide
example : eval (det2 [1] [0, 1] [0, 1] [1]) 0 = 1 := by decide

end Poly

end Cyc95

/-! ## Axiomes employés -/

#print axioms Cyc95.sommeZ_add
#print axioms Cyc95.sommeZ_sub
#print axioms Cyc95.sommeZ_le
#print axioms Cyc95.sommeZ_mul_const
#print axioms Cyc95.sommeZ_const_mul
#print axioms Cyc95.sommeZ_const
#print axioms Cyc95.sommeZ_comm
#print axioms Cyc95.rang_blocs_somme
#print axioms Cyc95.rang_blocs
#print axioms Cyc95.chute_blocs
#print axioms Cyc95.forme_fine_meilleure
#print axioms Cyc95.somme_hors
#print axioms Cyc95.somme_selection
#print axioms Cyc95.somme_X_par_occurrence
#print axioms Cyc95.somme_Y_par_occurrence
#print axioms Cyc95.somme_X_egale_somme_Y
#print axioms Cyc95.m_moins_b
#print axioms Cyc95.somme_Z
#print axioms Cyc95.tiroirs_ponderes
#print axioms Cyc95.etape2
#print axioms Cyc95.partie_positive
#print axioms Cyc95.triangle_decale
#print axioms Cyc95.abs_sub_le
#print axioms Cyc95.abs_mul_nonneg
#print axioms Cyc95.abs_somme
#print axioms Cyc95.partie_positive_moyenne
#print axioms Cyc95.x_formule
#print axioms Cyc95.etape7_vers_8
#print axioms Cyc95.cas1
#print axioms Cyc95.cas2
#print axioms Cyc95.cas2_pi
#print axioms Cyc95.cas3
#print axioms Cyc95.cas2_cube
#print axioms Cyc95.cas3_cube
#print axioms Cyc95.theoreme11_carre
#print axioms Cyc95.etape6_masse
#print axioms Cyc95.etape6_variance
#print axioms Cyc95.constantes
#print axioms Cyc95.arrondi_20_16
#print axioms Cyc95.arrondi_29_07
#print axioms Cyc95.temoin_29_07
#print axioms Cyc95.arrondi_29_1
#print axioms Cyc95.seuil_n
#print axioms Cyc95.seuil_n3
#print axioms Cyc95.logement_points
#print axioms Cyc95.m_admissible
#print axioms Cyc95.d_egal_un
#print axioms Cyc95.d_egal_un_grand
#print axioms Cyc95.k2_d1
#print axioms Cyc95.tourniquet_distinct
#print axioms Cyc95.tourniquet_charge
#print axioms Cyc95.Poly.eval_add
#print axioms Cyc95.Poly.eval_neg
#print axioms Cyc95.Poly.eval_scale
#print axioms Cyc95.Poly.eval_mul
#print axioms Cyc95.Poly.eval_det2
#print axioms Cyc95.Poly.det2_nul
#print axioms Cyc95.Poly.division_lineaire
#print axioms Cyc95.Poly.det2_divisible
#print axioms Cyc95.Poly.det2_divisible_carre
