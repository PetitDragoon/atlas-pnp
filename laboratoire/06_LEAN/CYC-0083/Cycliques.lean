/-
CYC-0083 · Absence de symétrie cyclique, pliée et idempotente de (A, OU₅)
à toute arité impaire n ≥ 9.

Plan, conforme à la démonstration (laboratoire/05_PROOFS/DRAFTS/CYC-0083.md) :
* faits 1 à 4 : `rotk`, `rotS`, `rotSc`, `comp_arc` ;
* lemme 1 (fermeture) : `ferm`, `ferm_arc`, corollaires `mult` ;
* lemme 2 (arcs) : `G1`, `G2`, `G3`, puis `arcs` par récurrence forte ;
* proposition 3 (n ≥ 13) : `M1`, `M2`, `M3`, `M4` ;
* arité 11 : `Ta`, `Tb`, `Tc`, `Td`, `K11` (proposition 4 avec m = 5) ;
* arité 9 : `N9a`, `N9b`, puis `M4` avec p = 0 (N9c) ;
* assemblage : `principal`, puis `Cyc83.absence`, de type exactement la cible.

Un ensemble X ⊆ ℤ_n est un mot `Fin n → Bool` ; `S n P` est l'ensemble des
positions v < n qui vérifient le prédicat linéaire P. Chaque ligne de matrice
est écrite comme réunion de ses plages, puis ramenée par rotation (et
complément) à un arc `arc n ℓ = [0, ℓ)` ou à un mot à deux arcs
`two n x y z = [0, x) ∪ [x + y, x + y + z)`. Toutes les égalités de lignes se
réduisent à de l'arithmétique linéaire, décidée par `omega`.
-/

namespace Cyc83

/-- Les colonnes de A, lues comme dans la cible : ligne r = bit 4 − r. -/
def col : Fin 6 → Fin 5 → Bool := fun c r => ([7, 11, 12, 13, 17, 18].getD c.val 0).testBit (4 - r.val)

/-- Les hypothèses de la cible, (Id1) en moins (elle ne sert pas). -/
structure Hyp (n : Nat) (f : (Fin n → Bool) → Bool) : Prop where
  pos : 0 < n
  sym : ∀ M : Fin n → Fin 6, ∃ r : Fin 5, f (fun i => col (M i) r) = true
  pli : ∀ x : Fin n → Bool, f (fun i => !x i) = !f x
  id0 : f (fun _ => false) = false
  rot : ∀ x : Fin n → Bool, f (fun i => x ⟨(i.val + 1) % n, Nat.mod_lt _ pos⟩) = f x

/-- L'ensemble des positions qui vérifient P. -/
def S (n : Nat) (P : Nat → Prop) [DecidablePred P] : Fin n → Bool := fun i => decide (P i.val)

/-- L'arc [0, ℓ). -/
def arc (n l : Nat) : Fin n → Bool := S n (fun v => v < l)

/-- Le mot à deux arcs 1^x 0^y 1^z 0^(n − x − y − z), lu depuis 0. -/
def two (n x y z : Nat) : Fin n → Bool := S n (fun v => v < x ∨ (x + y ≤ v ∧ v < x + y + z))

/-- Le quintuplet (R₁, …, R₅) d'une position est une colonne de A. -/
abbrev Col (b1 b2 b3 b4 b5 : Bool) : Prop :=
  ∃ k : Fin 6, col k 0 = b1 ∧ col k 1 = b2 ∧ col k 2 = b3 ∧ col k 3 = b4 ∧ col k 4 = b5

section Colonnes
variable {p1 p2 p3 p4 p5 : Prop} [Decidable p1] [Decidable p2] [Decidable p3] [Decidable p4]
  [Decidable p5]

/-- a₁ = 00111. -/
theorem a1 (h1 : ¬p1) (h2 : ¬p2) (h3 : p3) (h4 : p4) (h5 : p5) :
    Col (decide p1) (decide p2) (decide p3) (decide p4) (decide p5) := by
  rw [decide_eq_false h1, decide_eq_false h2, decide_eq_true h3, decide_eq_true h4,
    decide_eq_true h5]
  exact ⟨0, by decide⟩

/-- a₂ = 01011. -/
theorem a2 (h1 : ¬p1) (h2 : p2) (h3 : ¬p3) (h4 : p4) (h5 : p5) :
    Col (decide p1) (decide p2) (decide p3) (decide p4) (decide p5) := by
  rw [decide_eq_false h1, decide_eq_true h2, decide_eq_false h3, decide_eq_true h4,
    decide_eq_true h5]
  exact ⟨1, by decide⟩

/-- a₃ = 01100. -/
theorem a3 (h1 : ¬p1) (h2 : p2) (h3 : p3) (h4 : ¬p4) (h5 : ¬p5) :
    Col (decide p1) (decide p2) (decide p3) (decide p4) (decide p5) := by
  rw [decide_eq_false h1, decide_eq_true h2, decide_eq_true h3, decide_eq_false h4,
    decide_eq_false h5]
  exact ⟨2, by decide⟩

/-- a₄ = 01101. -/
theorem a4 (h1 : ¬p1) (h2 : p2) (h3 : p3) (h4 : ¬p4) (h5 : p5) :
    Col (decide p1) (decide p2) (decide p3) (decide p4) (decide p5) := by
  rw [decide_eq_false h1, decide_eq_true h2, decide_eq_true h3, decide_eq_false h4,
    decide_eq_true h5]
  exact ⟨3, by decide⟩

/-- a₅ = 10001. -/
theorem a5 (h1 : p1) (h2 : ¬p2) (h3 : ¬p3) (h4 : ¬p4) (h5 : p5) :
    Col (decide p1) (decide p2) (decide p3) (decide p4) (decide p5) := by
  rw [decide_eq_true h1, decide_eq_false h2, decide_eq_false h3, decide_eq_false h4,
    decide_eq_true h5]
  exact ⟨4, by decide⟩

/-- a₆ = 10010. -/
theorem a6 (h1 : p1) (h2 : ¬p2) (h3 : ¬p3) (h4 : p4) (h5 : ¬p5) :
    Col (decide p1) (decide p2) (decide p3) (decide p4) (decide p5) := by
  rw [decide_eq_true h1, decide_eq_false h2, decide_eq_false h3, decide_eq_true h4,
    decide_eq_false h5]
  exact ⟨5, by decide⟩

end Colonnes

/-- Obligation de rotation : deux prédicats linéaires qui se correspondent. -/
macro "rt" : tactic => `(tactic| (intro v w hv hw hvw; omega))

/-- Colonne d'une position : toutes les hypothèses sont linéaires. -/
macro "c1" : tactic => `(tactic| exact a1 (by omega) (by omega) (by omega) (by omega) (by omega))
macro "c2" : tactic => `(tactic| exact a2 (by omega) (by omega) (by omega) (by omega) (by omega))
macro "c3" : tactic => `(tactic| exact a3 (by omega) (by omega) (by omega) (by omega) (by omega))
macro "c4" : tactic => `(tactic| exact a4 (by omega) (by omega) (by omega) (by omega) (by omega))
macro "c5" : tactic => `(tactic| exact a5 (by omega) (by omega) (by omega) (by omega) (by omega))
macro "c6" : tactic => `(tactic| exact a6 (by omega) (by omega) (by omega) (by omega) (by omega))

variable {n : Nat} {f : (Fin n → Bool) → Bool}

/-- (Sym) : si chaque position porte une colonne de A, l'une des cinq lignes est vraie. -/
theorem sym5 (H : Hyp n f) {R1 R2 R3 R4 R5 : Fin n → Bool}
    (hc : ∀ i, Col (R1 i) (R2 i) (R3 i) (R4 i) (R5 i)) :
    f R1 = true ∨ f R2 = true ∨ f R3 = true ∨ f R4 = true ∨ f R5 = true := by
  obtain ⟨r, hr⟩ := H.sym (fun i => Classical.choose (hc i))
  have hM := fun i => Classical.choose_spec (hc i)
  have cas : ∀ r : Fin 5, r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3 ∨ r = 4 := by decide
  rcases cas r with rfl | rfl | rfl | rfl | rfl
  · have e : (fun i => col (Classical.choose (hc i)) 0) = R1 := funext fun i => (hM i).1
    exact Or.inl ((congrArg f e).symm.trans hr)
  · have e : (fun i => col (Classical.choose (hc i)) 1) = R2 := funext fun i => (hM i).2.1
    exact Or.inr (Or.inl ((congrArg f e).symm.trans hr))
  · have e : (fun i => col (Classical.choose (hc i)) 2) = R3 := funext fun i => (hM i).2.2.1
    exact Or.inr (Or.inr (Or.inl ((congrArg f e).symm.trans hr)))
  · have e : (fun i => col (Classical.choose (hc i)) 3) = R4 :=
      funext fun i => (hM i).2.2.2.1
    exact Or.inr (Or.inr (Or.inr (Or.inl ((congrArg f e).symm.trans hr))))
  · have e : (fun i => col (Classical.choose (hc i)) 4) = R5 :=
      funext fun i => (hM i).2.2.2.2
    exact Or.inr (Or.inr (Or.inr (Or.inr ((congrArg f e).symm.trans hr))))

/-- Fait 1 : invariance par rotation de s crans. -/
theorem rotk (H : Hyp n f) (x : Fin n → Bool) :
    ∀ s : Nat, f (fun i => x ⟨(i.val + s) % n, Nat.mod_lt _ H.pos⟩) = f x
  | 0 => by
    congr 1; funext i
    congr 1; apply Fin.ext
    simp [Nat.mod_eq_of_lt i.isLt]
  | s + 1 => by
    have e := H.rot (fun i => x ⟨(i.val + s) % n, Nat.mod_lt _ H.pos⟩)
    rw [← rotk H x s, ← e]
    congr 1; funext i
    congr 1; apply Fin.ext
    show (i.val + (s + 1)) % n = ((i.val + 1) % n + s) % n
    rw [Nat.mod_add_mod]
    congr 1; omega

/-- Rotation transférée aux prédicats : P lu en v correspond à Q lu en v + s. -/
theorem rotS (H : Hyp n f) {P Q : Nat → Prop} [DecidablePred P] [DecidablePred Q]
    (s : Nat) (hs : s ≤ n)
    (h : ∀ v w, v < n → w < n → (w = v + s ∨ w + n = v + s) → (P v ↔ Q w)) :
    f (S n P) = f (S n Q) := by
  rw [← rotk H (S n Q) s]
  congr 1; funext i
  show decide (P i.val) = decide (Q ((i.val + s) % n))
  apply decide_eq_decide.mpr
  apply h _ _ i.isLt (Nat.mod_lt _ H.pos)
  by_cases hlt : i.val + s < n
  · left; exact Nat.mod_eq_of_lt hlt
  · right
    rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    omega

/-- Rotation et complément (pliage). -/
theorem rotSc (H : Hyp n f) {P Q : Nat → Prop} [DecidablePred P] [DecidablePred Q]
    (s : Nat) (hs : s ≤ n)
    (h : ∀ v w, v < n → w < n → (w = v + s ∨ w + n = v + s) → (P v ↔ ¬ Q w)) :
    f (S n Q) = !f (S n P) := by
  have e1 : f (S n P) = f (S n (fun v => ¬ Q v)) := rotS H s hs h
  have e2 : S n (fun v => ¬ Q v) = fun i => !(S n Q i) := by
    funext i; exact decide_not
  rw [e1, e2, H.pli, Bool.not_not]

/-- Fait 3 : le complément d'un arc. -/
theorem comp_arc (H : Hyp n f) {l : Nat} (hl : l ≤ n) : f (arc n (n - l)) = !f (arc n l) := by
  have e : f (arc n l) = !f (arc n (n - l)) := rotSc H l hl (by rt)
  rw [e, Bool.not_not]

theorem arc0 (H : Hyp n f) : f (arc n 0) = false := by
  have e : arc n 0 = fun _ => false := by
    funext i; simp [arc, S]
  rw [e]; exact H.id0

/-- Lemme 1 : fermeture par union disjointe (seul usage de (Id0)). -/
theorem ferm (H : Hyp n f) {X Y : Fin n → Bool} (hX : f X = true) (hY : f Y = true)
    (hd : ∀ i, (X i && Y i) = false) : f (fun i => X i || Y i) = true := by
  have t : ∀ a b : Bool, (a && b) = false → Col false (!a) (!b) (a || b) (a || b) := by decide
  rcases sym5 H (R1 := fun _ => false) (R2 := fun i => !X i) (R3 := fun i => !Y i)
    (R4 := fun i => X i || Y i) (R5 := fun i => X i || Y i) (fun i => t _ _ (hd i))
    with h | h | h | h | h
  · rw [H.id0] at h; contradiction
  · rw [H.pli, hX] at h; contradiction
  · rw [H.pli, hY] at h; contradiction
  · exact h
  · exact h

/-- Lemme 1 pour deux arcs consécutifs. -/
theorem ferm_arc (H : Hyp n f) {a b : Nat} (hab : a + b ≤ n)
    (hA : f (arc n a) = true) (hB : f (arc n b) = true) : f (arc n (a + b)) = true := by
  have e : f (arc n b) = f (S n fun v => a ≤ v ∧ v < a + b) := rotS H a (by omega) (by rt)
  have u := ferm H hA (e ▸ hB) (fun i => by
    show (decide (i.val < a) && decide (a ≤ i.val ∧ i.val < a + b)) = false
    by_cases h : i.val < a
    · rw [decide_eq_false (by omega : ¬ (a ≤ i.val ∧ i.val < a + b)), Bool.and_false]
    · rw [decide_eq_false h, Bool.false_and])
  have e2 : f (arc n (a + b)) = f (S n fun v => v < a ∨ (a ≤ v ∧ v < a + b)) :=
    rotS H 0 (by omega) (by rt)
  have e3 : (S n fun v => v < a ∨ (a ≤ v ∧ v < a + b)) =
      fun i => arc n a i || S n (fun v => a ≤ v ∧ v < a + b) i := by
    funext i; exact Bool.decide_or _ _
  rw [e2, e3]; exact u

/-- Corollaire 1b : h(ℓ) = 1 entraîne h(jℓ) = 1 pour jℓ < n. -/
theorem mult (H : Hyp n f) {l : Nat} (hl : 1 ≤ l) (hA : f (arc n l) = true) :
    ∀ j, 1 ≤ j → j * l < n → f (arc n (j * l)) = true
  | 0, h, _ => absurd h (by omega)
  | 1, _, _ => by rw [Nat.one_mul]; exact hA
  | j + 2, _, hj => by
    have hj' : (j + 2) * l = (j + 1) * l + l := Nat.succ_mul _ _
    have h1 : 1 * l ≤ (j + 1) * l := Nat.mul_le_mul_right _ (by omega)
    rw [hj'] at hj ⊢
    exact ferm_arc H (by omega) (mult H hl hA (j + 1) (by omega) (by omega)) hA

/-! ## Lemme 2 : les trois matrices G1, G2, G3 (n = 2ℓ + q, 1 ≤ b < ℓ) -/

/-- G1 = 1^(ℓ−b) 3^ℓ 2^q 5^b : la classe T = (ℓ − b, ℓ, q, b) est vraie. -/
theorem G1 (H : Hyp n f) (l b q : Nat) (hn : n = 2 * l + q) (hb : 1 ≤ b) (hbl : b < l)
    (hq : 1 ≤ q) (ib : f (arc n b) = false) (iL : f (arc n (2 * l - b)) = false)
    (iv : f (arc n (l + q)) = false) : f (two n (l - b) l q) = true := by
  have e1 : f (arc n b) = f (S n fun v => n - b ≤ v) := rotS H (n - b) (by omega) (by rt)
  have e2 : f (arc n (l + q)) = f (S n fun v => l - b ≤ v ∧ v < n - b) :=
    rotS H (l - b) (by omega) (by rt)
  have e3 : f (arc n (2 * l - b)) = f (S n fun v => v < 2 * l - b) := rotS H 0 (by omega) (by rt)
  have e5 : f (arc n (l + q)) = f (S n fun v => 2 * l - b ≤ v ∨ v < l - b) :=
    rotS H (2 * l - b) (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => n - b ≤ v) (R2 := S n fun v => l - b ≤ v ∧ v < n - b)
    (R3 := S n fun v => v < 2 * l - b) (R4 := two n (l - b) l q)
    (R5 := S n fun v => 2 * l - b ≤ v ∨ v < l - b) (by
      intro i; have hi := i.isLt
      simp only [S, two]
      rcases (by omega : i.val < l - b ∨ (l - b ≤ i.val ∧ i.val < 2 * l - b) ∨
        (2 * l - b ≤ i.val ∧ i.val < n - b) ∨ n - b ≤ i.val) with h | h | h | h
      · c1
      · c3
      · c2
      · c5)
  rw [← e1, ib, ← e2, iv, ← e3, iL, ← e5, iv] at hs
  simpa using hs

/-- G2 = 1^q 3^ℓ 2^(ℓ−b) 5^b : la classe T′ = (q, ℓ, ℓ − b, b) est vraie. -/
theorem G2 (H : Hyp n f) (l b q : Nat) (hn : n = 2 * l + q) (hb : 1 ≤ b) (hbl : b < l)
    (hq : 1 ≤ q) (ib : f (arc n b) = false) (iL : f (arc n (2 * l - b)) = false)
    (iv : f (arc n (l + q)) = false) : f (two n q l (l - b)) = true := by
  have e1 : f (arc n b) = f (S n fun v => n - b ≤ v) := rotS H (n - b) (by omega) (by rt)
  have e2 : f (arc n (2 * l - b)) = f (S n fun v => q ≤ v ∧ v < n - b) :=
    rotS H q (by omega) (by rt)
  have e3 : f (arc n (l + q)) = f (S n fun v => v < q + l) := rotS H 0 (by omega) (by rt)
  have e5 : f (arc n (l + q)) = f (S n fun v => q + l ≤ v ∨ v < q) :=
    rotS H (q + l) (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => n - b ≤ v) (R2 := S n fun v => q ≤ v ∧ v < n - b)
    (R3 := S n fun v => v < q + l) (R4 := two n q l (l - b))
    (R5 := S n fun v => q + l ≤ v ∨ v < q) (by
      intro i; have hi := i.isLt
      simp only [S, two]
      rcases (by omega : i.val < q ∨ (q ≤ i.val ∧ i.val < q + l) ∨
        (q + l ≤ i.val ∧ i.val < n - b) ∨ n - b ≤ i.val) with h | h | h | h
      · c1
      · c3
      · c2
      · c5)
  rw [← e1, ib, ← e2, iL, ← e3, iv, ← e5, iv] at hs
  simpa using hs

/-- G3 = 1^b 2^(ℓ−b) 3^(ℓ−b) 4^b 6^q : conflit. -/
theorem G3 (H : Hyp n f) (l b q : Nat) (hn : n = 2 * l + q) (hb : 1 ≤ b) (hbl : b < l)
    (hq : 1 ≤ q) (iq : f (arc n q) = false) (iL : f (arc n (2 * l - b)) = false)
    (iv : f (arc n (l + q)) = false) (tT : f (two n (l - b) l q) = true)
    (tT' : f (two n q l (l - b)) = true) : False := by
  have e1 : f (arc n q) = f (S n fun v => 2 * l ≤ v) := rotS H (2 * l) (by omega) (by rt)
  have e2 : f (arc n (2 * l - b)) = f (S n fun v => b ≤ v ∧ v < 2 * l) :=
    rotS H b (by omega) (by rt)
  have e3 : f (S n fun v => v < b ∨ (l ≤ v ∧ v < 2 * l)) = !f (two n (l - b) l q) :=
    rotSc H b (by omega) (by rt)
  have e4 : f (arc n (l + q)) = f (S n fun v => 2 * l ≤ v ∨ v < l) :=
    rotS H (2 * l) (by omega) (by rt)
  have e5 : f (S n fun v => v < l ∨ (2 * l - b ≤ v ∧ v < 2 * l)) = !f (two n q l (l - b)) :=
    rotSc H (2 * l) (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 2 * l ≤ v) (R2 := S n fun v => b ≤ v ∧ v < 2 * l)
    (R3 := S n fun v => v < b ∨ (l ≤ v ∧ v < 2 * l)) (R4 := S n fun v => 2 * l ≤ v ∨ v < l)
    (R5 := S n fun v => v < l ∨ (2 * l - b ≤ v ∧ v < 2 * l)) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < b ∨ (b ≤ i.val ∧ i.val < l) ∨
        (l ≤ i.val ∧ i.val < 2 * l - b) ∨ (2 * l - b ≤ i.val ∧ i.val < 2 * l) ∨
        2 * l ≤ i.val) with h | h | h | h | h
      · c1
      · c2
      · c3
      · c4
      · c6)
  rw [← e1, iq, ← e2, iL, e3, tT, ← e4, iv, e5, tT'] at hs
  simp at hs

/-- Lemme 2 : h(ℓ) = 0 pour 1 ≤ ℓ et 2ℓ < n (récurrence forte sur ℓ). -/
theorem arcs (H : Hyp n f) : ∀ N l, l ≤ N → 1 ≤ l → 2 * l < n → f (arc n l) = false := by
  intro N
  induction N with
  | zero => intro l h1 h2; omega
  | succ N ih =>
    intro l hlN hl h2l
    cases hA : f (arc n l) with
    | false => rfl
    | true =>
      exfalso
      have hdm : l * (n / l) + n % l = n := Nat.div_add_mod n l
      have hr : n % l < l := Nat.mod_lt _ (by omega)
      have hq2 : 2 ≤ n / l := by
        apply Nat.le_of_not_lt; intro hc
        have : l * (n / l) ≤ l * 1 := Nat.mul_le_mul_left l (by omega)
        omega
      have hA2 : l * 2 ≤ l * (n / l) := Nat.mul_le_mul_left l hq2
      have eK : (n / l - 1) * l = l * (n / l) - l := by
        rw [Nat.sub_mul, Nat.one_mul, Nat.mul_comm]
      have hK := mult H hl hA (n / l - 1) (by omega) (by rw [eK]; omega)
      rw [eK] at hK
      generalize l * (n / l) = A at hdm hA2 hK
      generalize n % l = r at hdm hr
      have iv : f (arc n (n - l)) = false := by rw [comp_arc H (by omega), hA]; rfl
      by_cases hr0 : r = 0
      · rw [show A - l = n - l by omega, iv] at hK
        contradiction
      · -- b = ℓ − r, L = ℓ + r = n − K, q = n − 2ℓ.
        have ib : f (arc n (l - r)) = false := ih (l - r) (by omega) (by omega) (by omega)
        have iL : f (arc n (2 * l - (l - r))) = false := by
          rw [show 2 * l - (l - r) = n - (A - l) by omega, comp_arc H (by omega), hK]; rfl
        have h2 : f (arc n (l + l)) = true := ferm_arc H (by omega) hA hA
        have iq : f (arc n (n - 2 * l)) = false := by
          rw [comp_arc H (by omega), show 2 * l = l + l by omega, h2]; rfl
        have iv' : f (arc n (l + (n - 2 * l))) = false := by
          rw [show l + (n - 2 * l) = n - l by omega]; exact iv
        have tT := G1 H l (l - r) (n - 2 * l) (by omega) (by omega) (by omega) (by omega) ib iL iv'
        have tT' := G2 H l (l - r) (n - 2 * l) (by omega) (by omega) (by omega) (by omega) ib iL iv'
        exact G3 H l (l - r) (n - 2 * l) (by omega) (by omega) (by omega) (by omega) iq iL iv' tT tT'

/-! ## Proposition 3 : n = 2p + 9 -/

/-- M1 = 1^p 3^3 2^p 5^3 6^3 : T₁ = (p + 3, 3, p, 3) est vraie. -/
theorem M1 (H : Hyp n f) (p : Nat) (hn : n = 2 * p + 9) (i6 : f (arc n 6) = false)
    (i3 : f (arc n (p + 3)) = false) : f (two n (p + 3) 3 p) = true := by
  have e1 : f (arc n 6) = f (S n fun v => 2 * p + 3 ≤ v) := rotS H (2 * p + 3) (by omega) (by rt)
  have e2 : f (arc n (p + 3)) = f (S n fun v => p ≤ v ∧ v < 2 * p + 3) :=
    rotS H p (by omega) (by rt)
  have e3 : f (arc n (p + 3)) = f (S n fun v => v < p + 3) := rotS H 0 (by omega) (by rt)
  have e4 : f (two n (p + 3) 3 p) =
      f (S n fun v => 2 * p + 6 ≤ v ∨ v < p ∨ (p + 3 ≤ v ∧ v < 2 * p + 3)) :=
    rotS H (2 * p + 6) (by omega) (by rt)
  have e5 : f (two n (p + 3) 3 p) = f (S n fun v => v < p ∨ (p + 3 ≤ v ∧ v < 2 * p + 6)) :=
    rotS H (p + 3) (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 2 * p + 3 ≤ v) (R2 := S n fun v => p ≤ v ∧ v < 2 * p + 3)
    (R3 := S n fun v => v < p + 3)
    (R4 := S n fun v => 2 * p + 6 ≤ v ∨ v < p ∨ (p + 3 ≤ v ∧ v < 2 * p + 3))
    (R5 := S n fun v => v < p ∨ (p + 3 ≤ v ∧ v < 2 * p + 6)) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < p ∨ (p ≤ i.val ∧ i.val < p + 3) ∨
        (p + 3 ≤ i.val ∧ i.val < 2 * p + 3) ∨ (2 * p + 3 ≤ i.val ∧ i.val < 2 * p + 6) ∨
        2 * p + 6 ≤ i.val) with h | h | h | h | h
      · c1
      · c3
      · c2
      · c5
      · c6)
  rw [← e1, i6, ← e2, i3, ← e3, i3, ← e4, ← e5] at hs
  simpa using hs

/-- M2 = 1^3 2^p 3^3 5^(p+2) 6^1 : T₂ = (p + 2, 1, p + 3, 3) est vraie. -/
theorem M2 (H : Hyp n f) (p : Nat) (hn : n = 2 * p + 9) (i3 : f (arc n (p + 3)) = false)
    (i4 : f (arc n (p + 4)) = false) (t1 : f (two n (p + 3) 3 p) = true) :
    f (two n (p + 2) 1 (p + 3)) = true := by
  have e1 : f (arc n (p + 3)) = f (S n fun v => p + 6 ≤ v) := rotS H (p + 6) (by omega) (by rt)
  have e2 : f (arc n (p + 3)) = f (S n fun v => 3 ≤ v ∧ v < p + 6) := rotS H 3 (by omega) (by rt)
  have e3 : f (S n fun v => v < 3 ∨ (p + 3 ≤ v ∧ v < p + 6)) = !f (two n (p + 3) 3 p) :=
    rotSc H (p + 6) (by omega) (by rt)
  have e4 : f (arc n (p + 4)) = f (S n fun v => 2 * p + 8 ≤ v ∨ v < p + 3) :=
    rotS H (2 * p + 8) (by omega) (by rt)
  have e5 : f (two n (p + 2) 1 (p + 3)) = f (S n fun v => v < p + 3 ∨ (p + 6 ≤ v ∧ v < 2 * p + 8)) :=
    rotS H (p + 6) (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => p + 6 ≤ v) (R2 := S n fun v => 3 ≤ v ∧ v < p + 6)
    (R3 := S n fun v => v < 3 ∨ (p + 3 ≤ v ∧ v < p + 6))
    (R4 := S n fun v => 2 * p + 8 ≤ v ∨ v < p + 3)
    (R5 := S n fun v => v < p + 3 ∨ (p + 6 ≤ v ∧ v < 2 * p + 8)) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 3 ∨ (3 ≤ i.val ∧ i.val < p + 3) ∨
        (p + 3 ≤ i.val ∧ i.val < p + 6) ∨ (p + 6 ≤ i.val ∧ i.val < 2 * p + 8) ∨
        2 * p + 8 ≤ i.val) with h | h | h | h | h
      · c1
      · c2
      · c3
      · c5
      · c6)
  rw [← e1, i3, ← e2, i3, e3, t1, ← e4, i4, ← e5] at hs
  simpa using hs

/-- M3 = 1^1 2^2 5^p 6^3 3^(p+3) : T₃ = (p + 3, 1, 2, p + 3) est vraie. -/
theorem M3 (H : Hyp n f) (p : Nat) (hn : n = 2 * p + 9) (i3 : f (arc n (p + 3)) = false)
    (i4 : f (arc n (p + 4)) = false) (t1 : f (two n (p + 3) 3 p) = true) :
    f (two n (p + 3) 1 2) = true := by
  have e1 : f (arc n (p + 3)) = f (S n fun v => 3 ≤ v ∧ v < p + 6) := rotS H 3 (by omega) (by rt)
  have e2 : f (two n (p + 3) 1 2) = f (S n fun v => (1 ≤ v ∧ v < 3) ∨ p + 6 ≤ v) :=
    rotS H (p + 6) (by omega) (by rt)
  have e3 : f (arc n (p + 4)) = f (S n fun v => v < 1 ∨ p + 6 ≤ v) :=
    rotS H (p + 6) (by omega) (by rt)
  have e4 : f (S n fun v => v < 3 ∨ (p + 3 ≤ v ∧ v < p + 6)) = !f (two n (p + 3) 3 p) :=
    rotSc H (p + 6) (by omega) (by rt)
  have e5 : f (arc n (p + 3)) = f (S n fun v => v < p + 3) := rotS H 0 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 3 ≤ v ∧ v < p + 6)
    (R2 := S n fun v => (1 ≤ v ∧ v < 3) ∨ p + 6 ≤ v) (R3 := S n fun v => v < 1 ∨ p + 6 ≤ v)
    (R4 := S n fun v => v < 3 ∨ (p + 3 ≤ v ∧ v < p + 6)) (R5 := S n fun v => v < p + 3) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 1 ∨ (1 ≤ i.val ∧ i.val < 3) ∨
        (3 ≤ i.val ∧ i.val < p + 3) ∨ (p + 3 ≤ i.val ∧ i.val < p + 6) ∨
        p + 6 ≤ i.val) with h | h | h | h | h
      · c1
      · c2
      · c5
      · c6
      · c3)
  rw [← e1, i3, ← e2, ← e3, i4, e4, t1, ← e5, i3] at hs
  simpa using hs

/-- M4 = 1^1 3^(p+3) 2^1 5^2 6^(p+2) : conflit. Avec p = 0, c'est N9c. -/
theorem M4 (H : Hyp n f) (p : Nat) (hn : n = 2 * p + 9) (i4 : f (arc n (p + 4)) = false)
    (t2 : f (two n (p + 2) 1 (p + 3)) = true) (t3 : f (two n (p + 3) 1 2) = true) : False := by
  have e1 : f (arc n (p + 4)) = f (S n fun v => p + 5 ≤ v) := rotS H (p + 5) (by omega) (by rt)
  have e2 : f (arc n (p + 4)) = f (S n fun v => 1 ≤ v ∧ v < p + 5) := rotS H 1 (by omega) (by rt)
  have e3 : f (arc n (p + 4)) = f (S n fun v => v < p + 4) := rotS H 0 (by omega) (by rt)
  have e4 : f (S n fun v => p + 7 ≤ v ∨ v < 1 ∨ v = p + 4) = !f (two n (p + 3) 1 2) :=
    rotSc H 1 (by omega) (by rt)
  have e5 : f (S n fun v => v < 1 ∨ (p + 4 ≤ v ∧ v < p + 7)) = !f (two n (p + 2) 1 (p + 3)) :=
    rotSc H (p + 7) (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => p + 5 ≤ v) (R2 := S n fun v => 1 ≤ v ∧ v < p + 5)
    (R3 := S n fun v => v < p + 4) (R4 := S n fun v => p + 7 ≤ v ∨ v < 1 ∨ v = p + 4)
    (R5 := S n fun v => v < 1 ∨ (p + 4 ≤ v ∧ v < p + 7)) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 1 ∨ (1 ≤ i.val ∧ i.val < p + 4) ∨ i.val = p + 4 ∨
        (p + 5 ≤ i.val ∧ i.val < p + 7) ∨ p + 7 ≤ i.val) with h | h | h | h | h
      · c1
      · c3
      · c2
      · c5
      · c6)
  rw [← e1, i4, ← e2, i4, ← e3, i4, e4, t3, e5, t2] at hs
  simp at hs

/-! ## Arité 9 -/

/-- N9a = 1^2 2^1 3^3 5^2 6^1 : U = (2, 1, 3, 3) est vraie. -/
theorem N9a (H : Hyp n f) (hn : n = 9) (i3 : f (arc n 3) = false) (i4 : f (arc n 4) = false) :
    f (two n 2 1 3) = true := by
  have e1 : f (arc n 3) = f (S n fun v => 6 ≤ v) := rotS H 6 (by omega) (by rt)
  have e2 : f (arc n 4) = f (S n fun v => 2 ≤ v ∧ v < 6) := rotS H 2 (by omega) (by rt)
  have e4 : f (arc n 4) = f (S n fun v => 8 ≤ v ∨ v < 3) := rotS H 8 (by omega) (by rt)
  have e5 : f (two n 2 1 3) = f (S n fun v => v < 3 ∨ (6 ≤ v ∧ v < 8)) :=
    rotS H 6 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 6 ≤ v) (R2 := S n fun v => 2 ≤ v ∧ v < 6)
    (R3 := two n 2 1 3) (R4 := S n fun v => 8 ≤ v ∨ v < 3)
    (R5 := S n fun v => v < 3 ∨ (6 ≤ v ∧ v < 8)) (by
      intro i; have hi := i.isLt
      simp only [S, two]
      rcases (by omega : i.val < 2 ∨ i.val = 2 ∨ (3 ≤ i.val ∧ i.val < 6) ∨
        (6 ≤ i.val ∧ i.val < 8) ∨ i.val = 8) with h | h | h | h | h
      · c1
      · c2
      · c3
      · c5
      · c6)
  rw [← e1, i3, ← e2, i4, ← e4, i4, ← e5] at hs
  simpa using hs

/-- N9b = 1^1 2^2 5^1 6^2 3^3 : V = (3, 1, 2, 3) est vraie. -/
theorem N9b (H : Hyp n f) (hn : n = 9) (i3 : f (arc n 3) = false) (i4 : f (arc n 4) = false) :
    f (two n 3 1 2) = true := by
  have e1 : f (arc n 3) = f (S n fun v => 3 ≤ v ∧ v < 6) := rotS H 3 (by omega) (by rt)
  have e2 : f (two n 3 1 2) = f (S n fun v => (1 ≤ v ∧ v < 3) ∨ 6 ≤ v) :=
    rotS H 6 (by omega) (by rt)
  have e3 : f (arc n 4) = f (S n fun v => v < 1 ∨ 6 ≤ v) := rotS H 6 (by omega) (by rt)
  have e5 : f (arc n 4) = f (S n fun v => v < 4) := rotS H 0 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 3 ≤ v ∧ v < 6)
    (R2 := S n fun v => (1 ≤ v ∧ v < 3) ∨ 6 ≤ v) (R3 := S n fun v => v < 1 ∨ 6 ≤ v)
    (R4 := two n 3 1 2) (R5 := S n fun v => v < 4) (by
      intro i; have hi := i.isLt
      simp only [S, two]
      rcases (by omega : i.val < 1 ∨ (1 ≤ i.val ∧ i.val < 3) ∨ i.val = 3 ∨
        (4 ≤ i.val ∧ i.val < 6) ∨ 6 ≤ i.val) with h | h | h | h | h
      · c1
      · c2
      · c5
      · c6
      · c3)
  rw [← e1, i3, ← e2, ← e3, i4, ← e5, i4] at hs
  simpa using hs

/-! ## Arité 11 : proposition 4 avec m = 5 -/

/-- Ta = 1^1 5^1 6^4 2^1 3^1 4^3 : Xa = (4, 1, 1, 5) est fausse. -/
theorem Ta (H : Hyp n f) (hn : n = 11) (i5 : f (arc n 5) = false) : f (two n 4 1 1) = false := by
  have e1 : f (arc n 5) = f (S n fun v => 1 ≤ v ∧ v < 6) := rotS H 1 (by omega) (by rt)
  have e2 : f (arc n 5) = f (S n fun v => 6 ≤ v) := rotS H 6 (by omega) (by rt)
  have e3 : f (arc n 5) = f (S n fun v => v < 1 ∨ 7 ≤ v) := rotS H 7 (by omega) (by rt)
  have e4 : f (S n fun v => v < 1 ∨ (2 ≤ v ∧ v < 7)) = !f (two n 4 1 1) :=
    rotSc H 7 (by omega) (by rt)
  have e5 : f (S n fun v => v < 2 ∨ v = 6 ∨ 8 ≤ v) = !f (two n 4 1 1) :=
    rotSc H 2 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 1 ≤ v ∧ v < 6) (R2 := S n fun v => 6 ≤ v)
    (R3 := S n fun v => v < 1 ∨ 7 ≤ v) (R4 := S n fun v => v < 1 ∨ (2 ≤ v ∧ v < 7))
    (R5 := S n fun v => v < 2 ∨ v = 6 ∨ 8 ≤ v) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 1 ∨ i.val = 1 ∨ (2 ≤ i.val ∧ i.val < 6) ∨ i.val = 6 ∨
        i.val = 7 ∨ 8 ≤ i.val) with h | h | h | h | h | h
      · c1
      · c5
      · c6
      · c2
      · c3
      · c4)
  rw [← e1, i5, ← e2, i5, ← e3, i5, e4, e5] at hs
  simpa using hs

/-- Tb = 1^2 6^3 5^1 2^2 4^2 3^1 : Xb = (3, 5, 1, 2) est fausse. -/
theorem Tb (H : Hyp n f) (hn : n = 11) (i4 : f (arc n 4) = false) (i5 : f (arc n 5) = false) :
    f (two n 3 5 1) = false := by
  have e1 : f (arc n 4) = f (S n fun v => 2 ≤ v ∧ v < 6) := rotS H 2 (by omega) (by rt)
  have e2 : f (arc n 5) = f (S n fun v => 6 ≤ v) := rotS H 6 (by omega) (by rt)
  have e3 : f (arc n 5) = f (S n fun v => v < 2 ∨ 8 ≤ v) := rotS H 8 (by omega) (by rt)
  have e4 : f (S n fun v => v < 5 ∨ (6 ≤ v ∧ v < 8)) = !f (two n 3 5 1) :=
    rotSc H 8 (by omega) (by rt)
  have e5 : f (S n fun v => v < 2 ∨ (5 ≤ v ∧ v < 10)) = !f (two n 3 5 1) :=
    rotSc H 2 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 2 ≤ v ∧ v < 6) (R2 := S n fun v => 6 ≤ v)
    (R3 := S n fun v => v < 2 ∨ 8 ≤ v) (R4 := S n fun v => v < 5 ∨ (6 ≤ v ∧ v < 8))
    (R5 := S n fun v => v < 2 ∨ (5 ≤ v ∧ v < 10)) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 2 ∨ (2 ≤ i.val ∧ i.val < 5) ∨ i.val = 5 ∨
        (6 ≤ i.val ∧ i.val < 8) ∨ (8 ≤ i.val ∧ i.val < 10) ∨ i.val = 10)
        with h | h | h | h | h | h
      · c1
      · c6
      · c5
      · c2
      · c4
      · c3)
  rw [← e1, i4, ← e2, i5, ← e3, i5, e4, e5] at hs
  simpa using hs

/-- Tc = 1^1 6^1 5^4 3^4 2^1 : Xc = (4, 2, 1, 4) est fausse. -/
theorem Tc (H : Hyp n f) (hn : n = 11) (i3 : f (arc n 3) = false) (i5 : f (arc n 5) = false)
    (xa : f (two n 4 1 1) = false) : f (two n 4 2 1) = false := by
  have e1 : f (arc n 5) = f (S n fun v => 1 ≤ v ∧ v < 6) := rotS H 1 (by omega) (by rt)
  have e2 : f (arc n 5) = f (S n fun v => 6 ≤ v) := rotS H 6 (by omega) (by rt)
  have e3 : f (two n 4 1 1) = f (S n fun v => v < 1 ∨ (6 ≤ v ∧ v < 10)) :=
    rotS H 6 (by omega) (by rt)
  have e4 : f (arc n 3) = f (S n fun v => v < 2 ∨ 10 ≤ v) := rotS H 10 (by omega) (by rt)
  have e5 : f (S n fun v => v < 1 ∨ (2 ≤ v ∧ v < 6) ∨ 10 ≤ v) = !f (two n 4 2 1) :=
    rotSc H 6 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 1 ≤ v ∧ v < 6) (R2 := S n fun v => 6 ≤ v)
    (R3 := S n fun v => v < 1 ∨ (6 ≤ v ∧ v < 10)) (R4 := S n fun v => v < 2 ∨ 10 ≤ v)
    (R5 := S n fun v => v < 1 ∨ (2 ≤ v ∧ v < 6) ∨ 10 ≤ v) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 1 ∨ i.val = 1 ∨ (2 ≤ i.val ∧ i.val < 6) ∨
        (6 ≤ i.val ∧ i.val < 10) ∨ i.val = 10) with h | h | h | h | h
      · c1
      · c6
      · c5
      · c3
      · c2)
  rw [← e1, i5, ← e2, i5, ← e3, xa, ← e4, i3, e5] at hs
  simpa using hs

/-- Td = 1^2 3^3 6^4 5^1 2^1 : Xd = (3, 4, 1, 3) est fausse. -/
theorem Td (H : Hyp n f) (hn : n = 11) (i4 : f (arc n 4) = false) (i5 : f (arc n 5) = false)
    (xb : f (two n 3 5 1) = false) : f (two n 3 4 1) = false := by
  have e1 : f (arc n 5) = f (S n fun v => 5 ≤ v ∧ v < 10) := rotS H 5 (by omega) (by rt)
  have e2 : f (two n 3 5 1) = f (S n fun v => (2 ≤ v ∧ v < 5) ∨ 10 ≤ v) :=
    rotS H 2 (by omega) (by rt)
  have e3 : f (arc n 5) = f (S n fun v => v < 5) := rotS H 0 (by omega) (by rt)
  have e4 : f (S n fun v => v < 2 ∨ (5 ≤ v ∧ v < 9) ∨ 10 ≤ v) = !f (two n 3 4 1) :=
    rotSc H 2 (by omega) (by rt)
  have e5 : f (arc n 4) = f (S n fun v => v < 2 ∨ 9 ≤ v) := rotS H 9 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 5 ≤ v ∧ v < 10)
    (R2 := S n fun v => (2 ≤ v ∧ v < 5) ∨ 10 ≤ v) (R3 := S n fun v => v < 5)
    (R4 := S n fun v => v < 2 ∨ (5 ≤ v ∧ v < 9) ∨ 10 ≤ v) (R5 := S n fun v => v < 2 ∨ 9 ≤ v) (by
      intro i; have hi := i.isLt
      simp only [S]
      rcases (by omega : i.val < 2 ∨ (2 ≤ i.val ∧ i.val < 5) ∨ (5 ≤ i.val ∧ i.val < 9) ∨
        i.val = 9 ∨ i.val = 10) with h | h | h | h | h
      · c1
      · c3
      · c6
      · c5
      · c2)
  rw [← e1, i5, ← e2, xb, ← e3, i5, e4, ← e5, i4] at hs
  simpa using hs

/-- K = 1^1 6^3 5^2 2^1 3^4 : conflit. -/
theorem K11 (H : Hyp n f) (hn : n = 11) (i5 : f (arc n 5) = false)
    (xc : f (two n 4 2 1) = false) (xd : f (two n 3 4 1) = false) : False := by
  have e1 : f (arc n 5) = f (S n fun v => 1 ≤ v ∧ v < 6) := rotS H 1 (by omega) (by rt)
  have e2 : f (arc n 5) = f (S n fun v => 6 ≤ v) := rotS H 6 (by omega) (by rt)
  have e3 : f (arc n 5) = f (S n fun v => v < 1 ∨ 7 ≤ v) := rotS H 7 (by omega) (by rt)
  have e5 : f (two n 3 4 1) = f (S n fun v => v < 1 ∨ (4 ≤ v ∧ v < 7)) :=
    rotS H 4 (by omega) (by rt)
  have hs := sym5 H (R1 := S n fun v => 1 ≤ v ∧ v < 6) (R2 := S n fun v => 6 ≤ v)
    (R3 := S n fun v => v < 1 ∨ 7 ≤ v) (R4 := two n 4 2 1)
    (R5 := S n fun v => v < 1 ∨ (4 ≤ v ∧ v < 7)) (by
      intro i; have hi := i.isLt
      simp only [S, two]
      rcases (by omega : i.val < 1 ∨ (1 ≤ i.val ∧ i.val < 4) ∨ (4 ≤ i.val ∧ i.val < 6) ∨
        i.val = 6 ∨ 7 ≤ i.val) with h | h | h | h | h
      · c1
      · c6
      · c5
      · c2
      · c3)
  rw [← e1, i5, ← e2, i5, ← e3, i5, xc, ← e5, xd] at hs
  simp at hs

/-! ## Assemblage -/

theorem principal (H : Hyp n f) (h9 : 9 ≤ n) (hodd : n % 2 = 1) : False := by
  have ar : ∀ l, 1 ≤ l → 2 * l < n → f (arc n l) = false :=
    fun l h1 h2 => arcs H l l (Nat.le_refl l) h1 h2
  by_cases hn9 : n = 9
  · have i3 := ar 3 (by omega) (by omega)
    have i4 := ar 4 (by omega) (by omega)
    exact M4 H 0 (by omega) i4 (N9a H hn9 i3 i4) (N9b H hn9 i3 i4)
  by_cases hn11 : n = 11
  · have i3 := ar 3 (by omega) (by omega)
    have i4 := ar 4 (by omega) (by omega)
    have i5 := ar 5 (by omega) (by omega)
    have xa := Ta H hn11 i5
    have xb := Tb H hn11 i4 i5
    exact K11 H hn11 i5 (Tc H hn11 i3 i5 xa) (Td H hn11 i4 i5 xb)
  · have hn : n = 2 * ((n - 9) / 2) + 9 := by omega
    generalize (n - 9) / 2 = p at hn
    have i6 := ar 6 (by omega) (by omega)
    have i3 := ar (p + 3) (by omega) (by omega)
    have i4 := ar (p + 4) (by omega) (by omega)
    have t1 := M1 H p hn i6 i3
    exact M4 H p hn i4 (M2 H p hn i3 i4 t1) (M3 H p hn i3 i4 t1)

end Cyc83

theorem Cyc83.absence :
(
let C : Fin 6 → Fin 5 → Bool := fun c r => ([7, 11, 12, 13, 17, 18].getD c.val 0).testBit (4 - r.val)
∀ (n : Nat) (hn : 9 ≤ n), n % 2 = 1 → ∀ f : (Fin n → Bool) → Bool,
  (∀ M : Fin n → Fin 6, ∃ r : Fin 5, f (fun i => C (M i) r) = true) →
  (∀ x : Fin n → Bool, f (fun i => !x i) = !f x) →
  f (fun _ => false) = false →
  f (fun _ => true) = true →
  (∀ x : Fin n → Bool, f (fun i => x ⟨(i.val + 1) % n, Nat.mod_lt _ (by omega)⟩) = f x) →
  False
)
:= by
  intro C n hn hodd f hsym hpli h0 _h1 hrot
  exact Cyc83.principal ⟨by omega, hsym, hpli, h0, hrot⟩ hn hodd
