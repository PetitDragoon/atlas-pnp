/-
CYC-0086 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).

Trois pièces autonomes de la démonstration `05_PROOFS/DRAFTS/CYC-0086.md`.

I. Lemme 0 (identités de Λ), cœur abstrait de la concentration.
   E est une liste finie (l'uniforme ν charge chaque position), r : α → ℕ un poids,
   N = |E|, R = Σ_E r, r̄ = R/N, ρ(F) = r(F)/R. On travaille à l'échelle entière N·R :
   * ν(F)·N·R = R, ρ(F)·N·R = N·r(F) ;
   * 2·Λ·N·R = Σ_F |R − N·r(F)|  (`dist`), et E_ν[(1 − r/r̄)₊]·N·R = Σ_F (R − N·r(F))₊
     (soustraction tronquée de ℕ).
   Énoncés : `tv_formule` (point 1), `tv_min` (Λ = 1 − E_ν min(1, r/r̄)), `test_le` et
   `test_atteint` (l'événement {r < r̄} réalise la distance), `cauchy_schwarz_tv` (point 2),
   `markov_bas`, `markov_haut` (point 3, ε = a/b rationnel), `transfert`
   (ν(A) ≤ ν(r < t·r̄) + ρ(A)/t, t = a/b), `tv_echelle` (Λ ne voit pas un facteur
   commun des poids, d'où « Λ ne dépend que de s » du théorème 2, point 3), `tv_constante`.

II. Théorème 15 (modèle jouet, issue (d−)).
   𝔽₂^q est codé par les entiers < 2^q avec le xor. `noyau_symetrique` : le noyau de
   recâblage avec rejet est symétrique sur A ; `noyau_un` : depuis y, chaque y' ≠ y de A
   est proposé par exactement un δ ≠ 0 ; `image_omega` : l'image de l'uniforme sur
   Ω = A × [R] par π(y, i) = y charge chaque y ∈ A de R ; `jouet_tv` :
   TV(unif A, U) = 1 − |A|/|G| pour tout univers fini G ⊇ A.

III. Λ₂ = 96/475 (théorème 8, point 1), calcul fini à n = 3 sur les tables de vérité.
   On définit les dix types non dégénérés, les ensembles S_k des fonctions
   φ(ψ(x_i, x_j), x_k) (coupure de tête isolant x_k), RO₃ = S₁ ∪ S₂ ∪ S₃ et
   s(F) = nombre de coupures de tête de F. Le noyau vérifie par `decide` :
   |RO₃| = 114, s ∈ {1, 3}, 96 fonctions de s = 1 et 18 de s = 3, Σ s = 150, et
   Λ = 96/475 pour la pondération par s comme par r = 2s.
   NON formalisé ici : que RO₃ soit E⁼₂ (modèle de circuits), que s soit le nombre de
   classes normalisées de circuits minimaux (lemme 4, proposition 3), et r = 2^(k−1)·s
   (théorème 2).
-/

namespace Cyc86

/-! ## Sommes finies sur une liste -/

/-- Somme d'entiers naturels sur une liste. -/
def somme {α : Type} : List α → (α → Nat) → Nat
  | [], _ => 0
  | a :: l, f => f a + somme l f

/-- Distance |a − b| entre deux entiers naturels. -/
def dist (a b : Nat) : Nat := (a - b) + (b - a)

/-- Nombre de positions de la liste qui vérifient P. -/
def compte {α : Type} (l : List α) (P : α → Prop) [DecidablePred P] : Nat :=
  somme l (fun x => if P x then 1 else 0)

section Sommes

variable {α : Type}

theorem somme_nil (f : α → Nat) : somme [] f = 0 := rfl

theorem somme_cons (a : α) (l : List α) (f : α → Nat) :
    somme (a :: l) f = f a + somme l f := rfl

theorem somme_congr (l : List α) (f g : α → Nat) (h : ∀ x ∈ l, f x = g x) :
    somme l f = somme l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [somme_cons, somme_cons, h a (by simp), ih (fun x hx => h x (by simp [hx]))]

theorem somme_zero (l : List α) : somme l (fun _ => 0) = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [somme_cons, ih]

theorem somme_add (l : List α) (f g : α → Nat) :
    somme l (fun x => f x + g x) = somme l f + somme l g := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [somme_cons, somme_cons, somme_cons, ih]; omega

theorem somme_const (l : List α) (c : Nat) : somme l (fun _ => c) = l.length * c := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih =>
    rw [somme_cons, ih, List.length_cons, Nat.add_mul, Nat.one_mul]; omega

theorem somme_mul (l : List α) (c : Nat) (f : α → Nat) :
    somme l (fun x => c * f x) = c * somme l f := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih => rw [somme_cons, somme_cons, ih, Nat.mul_add]

theorem somme_mul_droite (l : List α) (c : Nat) (f : α → Nat) :
    somme l (fun x => f x * c) = somme l f * c := by
  rw [Nat.mul_comm, ← somme_mul]
  exact somme_congr l _ _ (fun x _ => Nat.mul_comm _ _)

theorem somme_le (l : List α) (f g : α → Nat) (h : ∀ x ∈ l, f x ≤ g x) :
    somme l f ≤ somme l g := by
  induction l with
  | nil => exact Nat.le_refl 0
  | cons a l ih =>
    rw [somme_cons, somme_cons]
    exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

theorem somme_append (l k : List α) (f : α → Nat) :
    somme (l ++ k) f = somme l f + somme k f := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih => rw [List.cons_append, somme_cons, somme_cons, ih]; omega

theorem somme_flatMap {β : Type} (l : List α) (h : α → List β) (f : β → Nat) :
    somme (l.flatMap h) f = somme l (fun x => somme (h x) f) := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [List.flatMap_cons, somme_append, ih, somme_cons]

theorem somme_map {β : Type} (l : List α) (h : α → β) (f : β → Nat) :
    somme (l.map h) f = somme l (fun x => f (h x)) := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [List.map_cons, somme_cons, somme_cons, ih]

/-- Somme d'une indicatrice à valeur constante : c fois le compte. -/
theorem somme_ite (l : List α) (P : α → Prop) [DecidablePred P] (c : Nat) :
    somme l (fun x => if P x then c else 0) = c * compte l P := by
  unfold compte
  rw [← somme_mul]
  apply somme_congr
  intro x _
  by_cases h : P x <;> simp [h]

theorem compte_le_length (l : List α) (P : α → Prop) [DecidablePred P] :
    compte l P ≤ l.length := by
  unfold compte
  rw [← Nat.mul_one l.length, ← somme_const]
  apply somme_le
  intro x _
  by_cases h : P x <;> simp [h]

theorem compte_add_compte_non (l : List α) (P : α → Prop) [DecidablePred P] :
    compte l P + compte l (fun x => ¬ P x) = l.length := by
  unfold compte
  rw [← somme_add, ← Nat.mul_one l.length, ← somme_const]
  apply somme_congr
  intro x _
  by_cases h : P x <;> simp [h]

variable [DecidableEq α]

theorem somme_ite_eq (l : List α) (c : α) (f : α → Nat) (h : l.Nodup) :
    somme l (fun x => if x = c then f x else 0) = if c ∈ l then f c else 0 := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih =>
    rw [List.nodup_cons] at h
    rw [somme_cons, ih h.2]
    by_cases hac : a = c
    · subst hac
      simp [h.1]
    · have hca : c ≠ a := fun e => hac e.symm
      simp [hac, hca]

/-- Restreindre une somme sur `univ` à une liste E sans doublon. -/
theorem somme_restreinte (univ E : List α) (f : α → Nat) (hu : univ.Nodup)
    (hc : ∀ a ∈ E, a ∈ univ) (hE : E.Nodup) :
    somme univ (fun g => if g ∈ E then f g else 0) = somme E f := by
  induction E with
  | nil =>
    show _ = 0
    exact (somme_congr univ _ (fun _ => 0) (by intro x _; simp)).trans (somme_zero univ)
  | cons a E ih =>
    rw [List.nodup_cons] at hE
    have hpt : ∀ g ∈ univ, (if g ∈ a :: E then f g else 0)
        = (if g = a then f g else 0) + (if g ∈ E then f g else 0) := by
      intro g _
      by_cases hga : g = a
      · subst hga; simp [hE.1]
      · simp [hga]
    rw [somme_congr _ _ _ hpt, somme_add, somme_ite_eq univ a f hu,
      ih (fun x hx => hc x (by simp [hx])) hE.2, somme_cons]
    simp [hc a (by simp)]

end Sommes

/-! ## Inégalité arithmético-géométrique et Cauchy–Schwarz sur une liste -/

theorem amgm (a b : Nat) : 2 * (a * b) ≤ a * a + b * b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm c a]
    omega
  · obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm c b]
    omega

/-- (Σ f)² ≤ |l|·Σ f², par la double somme et 2ab ≤ a² + b². -/
theorem cauchy_schwarz {α : Type} (l : List α) (f : α → Nat) :
    somme l f * somme l f ≤ l.length * somme l (fun x => f x * f x) := by
  have carre : somme l f * somme l f
      = somme l (fun x => somme l (fun y => f x * f y)) := by
    rw [← somme_mul_droite]
    exact somme_congr l _ _ (fun x _ => (somme_mul l (f x) f).symm)
  have double : 2 * somme l (fun x => somme l (fun y => f x * f y))
      ≤ somme l (fun x => somme l (fun y => f x * f x + f y * f y)) := by
    rw [← somme_mul]
    apply somme_le
    intro x _
    rw [← somme_mul]
    apply somme_le
    intro y _
    exact amgm (f x) (f y)
  have dev : somme l (fun x => somme l (fun y => f x * f x + f y * f y))
      = l.length * somme l (fun x => f x * f x) + l.length * somme l (fun x => f x * f x) := by
    have h1 : ∀ x ∈ l, somme l (fun y => f x * f x + f y * f y)
        = l.length * (f x * f x) + somme l (fun y => f y * f y) := by
      intro x _
      rw [somme_add, somme_const]
    rw [somme_congr _ _ _ h1, somme_add, somme_mul, somme_const]
  omega

/-! ## I. Lemme 0 : identités de Λ -/

section Concentration

variable {α : Type} (E : List α) (r : α → Nat)

/-- Σ_F N·r(F) = Σ_F R : les deux lois ont la même masse totale N·R. -/
theorem masse_egale :
    somme E (fun F => E.length * r F) = somme E (fun _ => somme E r) := by
  rw [somme_mul, somme_const]

/-- Les parties positive et négative de R − N·r ont la même somme. -/
theorem parties_egales :
    somme E (fun F => somme E r - E.length * r F)
      = somme E (fun F => E.length * r F - somme E r) := by
  have h1 : somme E (fun F => (somme E r - E.length * r F) + E.length * r F)
      = somme E (fun F => (E.length * r F - somme E r) + somme E r) :=
    somme_congr E _ _ (fun F _ => by omega)
  rw [somme_add, somme_add, masse_egale] at h1
  omega

/-- Lemme 0, point 1 : 2·Λ·N·R = 2·Σ_F (R − N·r(F))₊, soit Λ = E_ν[(1 − r/r̄)₊]. -/
theorem tv_formule :
    somme E (fun F => dist (somme E r) (E.length * r F))
      = 2 * somme E (fun F => somme E r - E.length * r F) := by
  unfold dist
  rw [somme_add, ← parties_egales]
  omega

/-- Lemme 0, point 1 : Λ = 1 − E_ν[min(1, r/r̄)] (à l'échelle N·R). -/
theorem tv_min :
    somme E (fun F => somme E r - E.length * r F)
      + somme E (fun F => min (somme E r) (E.length * r F))
      = E.length * somme E r := by
  rw [← somme_add, ← somme_const]
  exact somme_congr E _ _ (fun F _ => by omega)

/-- Pour tout événement A : ν(A) ≤ ρ(A) + Λ (à l'échelle N·R). -/
theorem test_le (A : α → Prop) [DecidablePred A] :
    somme E (fun F => if A F then somme E r else 0)
      ≤ somme E (fun F => if A F then E.length * r F else 0)
        + somme E (fun F => somme E r - E.length * r F) := by
  rw [← somme_add]
  apply somme_le
  intro F _
  by_cases h : A F <;> simp [h] <;> omega

/-- L'événement {r < r̄} = {N·r < R} réalise la distance : ν(A) − ρ(A) = Λ. -/
theorem test_atteint :
    somme E (fun F => if E.length * r F < somme E r then somme E r else 0)
      = somme E (fun F => if E.length * r F < somme E r then E.length * r F else 0)
        + somme E (fun F => somme E r - E.length * r F) := by
  rw [← somme_add]
  apply somme_congr
  intro F _
  by_cases h : E.length * r F < somme E r <;> simp [h] <;> omega

/-- Lemme 0, point 2 : (2·Λ·N·R)² ≤ N·Σ_F (N·r(F) − R)², soit Λ ≤ ½·√Var(r)/r̄. -/
theorem cauchy_schwarz_tv :
    somme E (fun F => dist (somme E r) (E.length * r F))
        * somme E (fun F => dist (somme E r) (E.length * r F))
      ≤ E.length * somme E (fun F => dist (somme E r) (E.length * r F)
                                      * dist (somme E r) (E.length * r F)) :=
  cauchy_schwarz E _

/-- Lemme 0, point 3, minoration : ε·ν(r ≥ ε·r̄) ≤ 1 − Λ, pour ε = a/b ≤ 1.
    (r ≥ ε·r̄ ⟺ a·R ≤ b·N·r ; échelle N·R·b.) -/
theorem markov_bas (a b : Nat) (hab : a ≤ b) :
    a * somme E r * compte E (fun F => a * somme E r ≤ b * (E.length * r F))
      ≤ b * somme E (fun F => min (somme E r) (E.length * r F)) := by
  rw [← somme_ite E (fun F => a * somme E r ≤ b * (E.length * r F)) (a * somme E r),
    ← somme_mul E b (fun F => min (somme E r) (E.length * r F))]
  apply somme_le
  intro F _
  by_cases h : a * somme E r ≤ b * (E.length * r F)
  · simp only [h, if_true]
    rcases Nat.le_total (somme E r) (E.length * r F) with h2 | h2
    · rw [Nat.min_eq_left h2]; exact Nat.mul_le_mul_right _ hab
    · rw [Nat.min_eq_right h2]; exact h
  · simp [h]

/-- Lemme 0, point 3, majoration : 1 − Λ ≤ ε + ν(r ≥ ε·r̄), pour ε = a/b. -/
theorem markov_haut (a b : Nat) :
    b * somme E (fun F => min (somme E r) (E.length * r F))
      ≤ a * E.length * somme E r
        + b * somme E r * compte E (fun F => a * somme E r ≤ b * (E.length * r F)) := by
  have hc : a * E.length * somme E r = somme E (fun _ => a * somme E r) := by
    rw [somme_const, Nat.mul_left_comm, Nat.mul_assoc]
  rw [← somme_ite E (fun F => a * somme E r ≤ b * (E.length * r F)) (b * somme E r),
    ← somme_mul E b (fun F => min (somme E r) (E.length * r F)),
    hc, ← somme_add]
  apply somme_le
  intro F _
  by_cases h : a * somme E r ≤ b * (E.length * r F)
  · simp only [h, if_true]
    have : b * min (somme E r) (E.length * r F) ≤ b * somme E r :=
      Nat.mul_le_mul_left _ (Nat.min_le_left _ _)
    omega
  · simp only [h, if_false]
    have : b * min (somme E r) (E.length * r F) ≤ b * (E.length * r F) :=
      Nat.mul_le_mul_left _ (Nat.min_le_right _ _)
    omega

/-- Lemme de transfert (Markov) : pour t = a/b et tout événement A,
    ν(A) ≤ ν(r < t·r̄) + ρ(A)/t. (r < t·r̄ ⟺ b·N·r < a·R ; échelle N·R·a.) -/
theorem transfert (A : α → Prop) [DecidablePred A] (a b : Nat) :
    a * somme E r * compte E A
      ≤ a * somme E r * compte E (fun F => b * (E.length * r F) < a * somme E r)
        + b * E.length * somme E (fun F => if A F then r F else 0) := by
  rw [← somme_ite E A (a * somme E r),
    ← somme_ite E (fun F => b * (E.length * r F) < a * somme E r) (a * somme E r),
    ← somme_mul E (b * E.length) (fun F => if A F then r F else 0), ← somme_add]
  apply somme_le
  intro F _
  by_cases hA : A F
  · by_cases h : b * (E.length * r F) < a * somme E r
    · simp [hA, h]
    · simp only [hA, h, if_true, if_false]
      rw [Nat.mul_assoc]
      omega
  · simp [hA]

/-- Λ ne voit pas un facteur commun c des poids (théorème 2, point 3 : r = 2^(k−1)·s). -/
theorem tv_echelle (c : Nat) :
    somme E (fun F => somme E (fun G => c * r G) - E.length * (c * r F))
      = c * somme E (fun F => somme E r - E.length * r F) := by
  have hR : somme E (fun G => c * r G) = c * somme E r := somme_mul E c r
  rw [hR, ← somme_mul E c (fun F => somme E r - E.length * r F)]
  apply somme_congr
  intro F _
  rw [Nat.mul_sub, Nat.mul_left_comm E.length c (r F)]

/-- Poids constants : Λ = 0. -/
theorem tv_constante (c : Nat) (h : ∀ F ∈ E, r F = c) :
    somme E (fun F => somme E r - E.length * r F) = 0 := by
  have hR : somme E r = E.length * c := by
    rw [somme_congr E r (fun _ => c) h, somme_const]
  have h0 : ∀ F ∈ E, somme E r - E.length * r F = 0 := by
    intro F hF; rw [h F hF, hR]; omega
  rw [somme_congr E _ (fun _ => 0) h0, somme_zero]

end Concentration

/-! ## II. Théorème 15 : modèle jouet du recâblage avec rejet -/

section Jouet

/-- Nombre de déplacements δ ∈ 𝔽₂^q ∖ {0} (entiers < 2^q, addition = xor) qui mènent
    de y à y' et sont acceptés (y' ∈ A). La probabilité de transition y → y' (y' ≠ y)
    vaut `noyau q A y y'` / (2^q − 1). -/
def noyau (q : Nat) (A : List Nat) (y y' : Nat) : Nat :=
  compte (List.range (2 ^ q)) (fun δ => δ ≠ 0 ∧ y ^^^ δ = y' ∧ y' ∈ A)

theorem xor_inv (y δ y' : Nat) : y ^^^ δ = y' ↔ y' ^^^ δ = y := by
  constructor
  · intro h; rw [← h, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
  · intro h; rw [← h, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]

/-- Le noyau est symétrique sur A : la chaîne est réversible pour l'uniforme sur A × [R]. -/
theorem noyau_symetrique (q : Nat) (A : List Nat) (y y' : Nat) (hy : y ∈ A) (hy' : y' ∈ A) :
    noyau q A y y' = noyau q A y' y := by
  unfold noyau compte
  apply somme_congr
  intro δ _
  have e := xor_inv y δ y'
  by_cases h : y ^^^ δ = y'
  · have h' : y' ^^^ δ = y := e.mp h
    simp [h, h', hy, hy']
  · have h' : ¬ y' ^^^ δ = y := fun k => h (e.mpr k)
    simp [h, h']

/-- Dimension pleine et P(δ ≠ 0) = 1 : depuis y, tout y' ≠ y de A (dans 𝔽₂^q) est proposé
    par exactement un δ ≠ 0. -/
theorem noyau_un (q : Nat) (A : List Nat) (y y' : Nat) (hy : y < 2 ^ q) (hy' : y' < 2 ^ q)
    (hne : y ≠ y') (hA : y' ∈ A) : noyau q A y y' = 1 := by
  unfold noyau compte
  have hpt : ∀ δ ∈ List.range (2 ^ q),
      (if δ ≠ 0 ∧ y ^^^ δ = y' ∧ y' ∈ A then 1 else 0)
        = (if δ = y ^^^ y' then (fun _ => 1) δ else 0) := by
    intro δ _
    have cle : (δ ≠ 0 ∧ y ^^^ δ = y' ∧ y' ∈ A) ↔ δ = y ^^^ y' := by
      constructor
      · intro ⟨_, h, _⟩
        rw [← h, ← Nat.xor_assoc, Nat.xor_self, Nat.xor_comm, Nat.xor_zero]
      · intro h
        subst h
        refine ⟨?_, ?_, hA⟩
        · intro h0
          apply hne
          have := congrArg (fun z => y ^^^ z) h0
          simp only [← Nat.xor_assoc, Nat.xor_self, Nat.xor_comm 0, Nat.xor_zero] at this
          exact this.symm
        · rw [← Nat.xor_assoc, Nat.xor_self, Nat.xor_comm, Nat.xor_zero]
    by_cases h : δ = y ^^^ y'
    · rw [if_pos (cle.mpr h), if_pos h]
    · have : ¬ (δ ≠ 0 ∧ y ^^^ δ = y' ∧ y' ∈ A) := fun k => h (cle.mp k)
      rw [if_neg this, if_neg h]
  rw [somme_congr _ _ _ hpt, somme_ite_eq _ _ _ List.nodup_range]
  rw [if_pos (List.mem_range.mpr (Nat.xor_lt_two_pow hy hy'))]

/-- Ω = A × [R] et π(y, i) = y : chaque « fonction » y ∈ A a exactement R « circuits »,
    et l'image de l'uniforme sur Ω est l'uniforme sur A. -/
def omega (A : List Nat) (R : Nat) : List (Nat × Nat) :=
  A.flatMap (fun y => (List.range R).map (fun i => (y, i)))

theorem image_omega (A : List Nat) (R : Nat) (hA : A.Nodup) (g : Nat) :
    compte (omega A R) (fun w => w.1 = g) = R * (if g ∈ A then 1 else 0) := by
  unfold compte omega
  rw [somme_flatMap]
  have h1 : ∀ y ∈ A, somme ((List.range R).map (fun i => (y, i)))
      (fun w => if w.1 = g then 1 else 0) = if y = g then (fun _ => R) y else 0 := by
    intro y _
    rw [somme_map]
    by_cases h : y = g
    · simp only [h, if_true]; rw [somme_const, List.length_range, Nat.mul_one]
    · simp only [h, if_false]; exact somme_zero _
  rw [somme_congr _ _ _ h1, somme_ite_eq _ _ _ hA]
  by_cases h : g ∈ A <;> simp [h]

/-- Multiplicité constante : Λ = 0 dans le modèle jouet (par `tv_constante`). -/
theorem jouet_lambda_nul (A : List Nat) (R : Nat) :
    somme A (fun _ => somme A (fun _ => R) - A.length * R) = 0 :=
  tv_constante A (fun _ => R) R (fun _ _ => rfl)

/-- TV(unif A, unif G) = 1 − |A|/|G| : à l'échelle |A|·|G|,
    Σ_g | |G|·[g ∈ A] − |A| | = 2·|A|·(|G| − |A|). -/
theorem jouet_tv {β : Type} [DecidableEq β] (univ A : List β) (hu : univ.Nodup)
    (hA : A.Nodup) (hsub : ∀ a ∈ A, a ∈ univ) :
    somme univ (fun g => dist (if g ∈ A then univ.length else 0) A.length)
      = 2 * (A.length * (univ.length - A.length)) := by
  have hcard : compte univ (fun g => g ∈ A) = A.length := by
    unfold compte
    rw [somme_restreinte univ A (fun _ => 1) hu hsub hA, somme_const, Nat.mul_one]
  have hle : A.length ≤ univ.length := hcard ▸ compte_le_length univ _
  have hnon : compte univ (fun g => ¬ g ∈ A) = univ.length - A.length := by
    have := compte_add_compte_non univ (fun g => g ∈ A)
    omega
  have hpt : ∀ g ∈ univ, dist (if g ∈ A then univ.length else 0) A.length
      = (if g ∈ A then univ.length - A.length else 0) + (if ¬ g ∈ A then A.length else 0) := by
    intro g _
    unfold dist
    by_cases h : g ∈ A
    · rw [if_pos h, if_pos h, if_neg (fun k => k h)]; omega
    · rw [if_neg h, if_neg h, if_pos h]; omega
  rw [somme_congr _ _ _ hpt, somme_add, somme_ite, somme_ite, hcard, hnon, Nat.mul_comm]
  omega

end Jouet

/-! ## III. Λ₂ = 96/475 : calcul fini à n = 3 -/

section Lambda2

/-- Table de vérité d'une fonction de 3 variables : entier < 256 dont le bit x
    (x = x₁ + 2x₂ + 4x₃) est la valeur au point x. -/
def X1 : Nat := 170   -- 0b10101010
def X2 : Nat := 204   -- 0b11001100
def X3 : Nat := 240   -- 0b11110000

def non8 (a : Nat) : Nat := a ^^^ 255

/-- Porte de type φ ∈ {0, …, 15} : le bit (y + 2z) de φ est φ(y, z). -/
def porte (φ a b : Nat) : Nat :=
  (if φ.testBit 0 then non8 a &&& non8 b else 0) |||
  (if φ.testBit 1 then a &&& non8 b else 0) |||
  (if φ.testBit 2 then non8 a &&& b else 0) |||
  (if φ.testBit 3 then a &&& b else 0)

/-- φ dépend de ses deux entrées. -/
def nonDegenere (φ : Nat) : Bool :=
  (φ.testBit 0 != φ.testBit 1 || φ.testBit 2 != φ.testBit 3) &&
  (φ.testBit 0 != φ.testBit 2 || φ.testBit 1 != φ.testBit 3)

def types : List Nat := (List.range 16).filter nonDegenere

/-- Ensemble (masque de 256 bits) d'une liste de tables. -/
def masque (l : List Nat) : Nat := l.foldl (fun m t => m ||| (1 <<< t)) 0

/-- Les fonctions φ(ψ(a, b), c), φ et ψ non dégénérées : coupure de tête isolant c. -/
def coupe (a b c : Nat) : Nat :=
  masque (types.flatMap (fun ψ => types.map (fun φ => porte φ (porte ψ a b) c)))

def S1 : Nat := coupe X2 X3 X1
def S2 : Nat := coupe X1 X3 X2
def S3 : Nat := coupe X1 X2 X3

/-- RO₃ : fonctions de lecture unique sur {x₁, x₂, x₃}. -/
def RO3 : List Nat := (List.range 256).filter (fun F => (S1 ||| S2 ||| S3).testBit F)

/-- s(F) : nombre de coupures de tête de F (lemme 4 : c'est s(F) quand N = 3). -/
def s (F : Nat) : Nat :=
  (if S1.testBit F then 1 else 0) + (if S2.testBit F then 1 else 0)
    + (if S3.testBit F then 1 else 0)

/-- x_i est essentielle pour F (bit de masque m = 2^(i−1)). -/
def essentielle (F : Nat) (m : Nat) (masqueBas : Nat) : Bool :=
  ((F &&& (255 ^^^ masqueBas)) >>> m) != (F &&& masqueBas)

theorem types_card : types.length = 10 := by decide

theorem RO3_card : RO3.length = 114 := by decide

/-- Toutes les fonctions de RO₃ ont leurs trois variables essentielles. -/
theorem RO3_essentielles :
    RO3.all (fun F => essentielle F 1 85 && essentielle F 2 51 && essentielle F 4 15) = true := by
  decide

theorem s_valeurs : RO3.all (fun F => s F == 1 || s F == 3) = true := by decide

theorem s_un : compte RO3 (fun F => s F = 1) = 96 := by decide

theorem s_trois : compte RO3 (fun F => s F = 3) = 18 := by decide

theorem somme_s : somme RO3 s = 150 := by decide

set_option maxRecDepth 100000 in
/-- L'événement {s = 1} est {N·s < R} = {r < r̄} : ν(s = 1) = 96/114 = 16/19,
    ρ(s = 1) = 96/150 = 16/25. -/
theorem evenement :
    RO3.all (fun F => decide (RO3.length * s F < somme RO3 s) == (s F == 1)) = true := by
  decide

set_option maxRecDepth 100000 in
/-- Λ₂ = 96/475 pour la pondération par s : 2·Λ·N·R = Σ |R − N·s|, et
    475·Σ |R − N·s| = 2·96·N·R. -/
theorem lambda2_s :
    475 * somme RO3 (fun F => dist (somme RO3 s) (RO3.length * s F))
      = 2 * 96 * (RO3.length * somme RO3 s) := by
  decide

/-- Même valeur pour la pondération par r = 2^(k−1)·s = 2·s (k = 2), par `tv_echelle`. -/
theorem lambda2_r :
    475 * somme RO3 (fun F => dist (somme RO3 (fun G => 2 * s G)) (RO3.length * (2 * s F)))
      = 2 * 96 * (RO3.length * somme RO3 (fun G => 2 * s G)) := by
  have h := lambda2_s
  rw [tv_formule] at h
  rw [tv_formule, tv_echelle, somme_mul, Nat.mul_left_comm RO3.length 2]
  omega

end Lambda2

end Cyc86

#print axioms Cyc86.tv_formule
#print axioms Cyc86.tv_min
#print axioms Cyc86.test_le
#print axioms Cyc86.test_atteint
#print axioms Cyc86.cauchy_schwarz_tv
#print axioms Cyc86.markov_bas
#print axioms Cyc86.markov_haut
#print axioms Cyc86.transfert
#print axioms Cyc86.tv_echelle
#print axioms Cyc86.tv_constante
#print axioms Cyc86.noyau_symetrique
#print axioms Cyc86.noyau_un
#print axioms Cyc86.image_omega
#print axioms Cyc86.jouet_lambda_nul
#print axioms Cyc86.jouet_tv
#print axioms Cyc86.types_card
#print axioms Cyc86.RO3_card
#print axioms Cyc86.RO3_essentielles
#print axioms Cyc86.s_valeurs
#print axioms Cyc86.s_un
#print axioms Cyc86.s_trois
#print axioms Cyc86.somme_s
#print axioms Cyc86.evenement
#print axioms Cyc86.lambda2_s
#print axioms Cyc86.lambda2_r
