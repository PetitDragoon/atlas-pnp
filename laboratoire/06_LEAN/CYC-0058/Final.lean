import Std

namespace Cyc58Final

/- Pour p = q + 1, on remonte une étape de couverture en utilisant
   q R_avant ≥ (q+1) R_après. Le polynôme est la somme des quatre
   premiers termes de (1+1/q)^k, multipliée par 6 q³. -/
private def cubic (q : Nat) : Nat → Nat
  | 0 => 6*q^3
  | 1 => 6*q^3 + 6*q^2
  | 2 => 6*q^3 + 12*q^2 + 6*q
  | t+3 => 6*q^3 + 6*(t+3)*q^2 + 3*(t+3)*(t+2)*q + (t+3)*(t+2)*(t+1)

private theorem cubic_step (q k : Nat) : q * cubic q (k+1) ≤ (q+1) * cubic q k := by
  cases k with
  | zero => simp [cubic]; grind
  | succ k =>
    cases k with
    | zero => simp [cubic]; grind
    | succ k =>
      cases k with
      | zero => simp [cubic]; grind
      | succ t =>
        change q * cubic q ((t+1)+3) ≤ (q+1) * cubic q (t+3)
        simp only [cubic]
        have rem : 0 ≤ (t+3)*(t+2)*(t+1) := Nat.zero_le _
        grind

private theorem cubic_end (q : Nat) : 16*q^3 ≤ cubic q (q+1) := by
  cases q with
  | zero => decide
  | succ q =>
    cases q with
    | zero => decide
    | succ t =>
      change 16*(t+2)^3 ≤ cubic (t+2) (t+3)
      simp only [cubic]
      grind

/-- Trace des gains du choix glouton. À chaque étape le résidu avant le
    choix est au plus p fois le nombre d'affectations nouvellement touchées. -/
def GreedyTrace (p missed : Nat) : List Nat → Prop
  | [] => True
  | h :: tail => h + tail.sum + missed ≤ p * h ∧ GreedyTrace p missed tail

private theorem cubic_trace (q missed : Nat) (positive : 0 < q) (gains : List Nat)
    (trace : GreedyTrace (q+1) missed gains) :
    cubic q gains.length * missed ≤ 6*q^3 * (gains.sum + missed) := by
  induction gains with
  | nil => simp [cubic]
  | cons h tail ih =>
    obtain ⟨step, remain⟩ := trace
    have ratio : (q+1) * (tail.sum+missed) ≤ q * (h+tail.sum+missed) := by
      simp only [Nat.add_mul, Nat.one_mul, Nat.mul_add] at step ⊢
      omega
    apply Nat.le_of_mul_le_mul_left _ positive
    calc
      q * (cubic q (h :: tail).length * missed)
          = (q * cubic q (tail.length+1)) * missed := by simp [Nat.mul_assoc]
      _ ≤ ((q+1) * cubic q tail.length) * missed :=
        Nat.mul_le_mul_right missed (cubic_step q tail.length)
      _ = (q+1) * (cubic q tail.length * missed) := Nat.mul_assoc ..
      _ ≤ (q+1) * (6*q^3 * (tail.sum+missed)) := Nat.mul_le_mul_left _ (ih remain)
      _ = (6*q^3) * ((q+1) * (tail.sum+missed)) := by ac_rfl
      _ ≤ (6*q^3) * (q * (h+tail.sum+missed)) := Nat.mul_le_mul_left _ ratio
      _ = q * (6*q^3 * ((h :: tail).sum+missed)) := by rw [List.sum_cons]; ac_rfl

/-- Après exactement p choix de couverture, au plus 3/8 du résidu initial échappe. -/
theorem coverage_three_eighths (p missed : Nat) (gains : List Nat) (positive : 0 < p)
    (length_eq : gains.length = p) (trace : GreedyTrace p missed gains) :
    8 * missed ≤ 3 * (gains.sum + missed) := by
  cases p with
  | zero => omega
  | succ q =>
    cases q with
    | zero =>
      cases gains with
      | nil => simp at length_eq
      | cons h tail =>
        obtain ⟨step, _⟩ := trace
        omega
    | succ v =>
      have qpos : 0 < v+1 := by omega
      have bound := cubic_trace (v+1) missed qpos gains trace
      rw [length_eq] at bound
      have h := Nat.le_trans (Nat.mul_le_mul_right missed (cubic_end (v+1))) bound
      apply Nat.le_of_mul_le_mul_left (c := 2*(v+1)^3) _ (Nat.mul_pos (by decide) (Nat.pow_pos qpos))
      grind


variable {α : Type}

def touched (cols : List (α → Bool)) (x : α) : Bool := cols.any (fun c => c x)

def extend (parity col : α → Bool) (b : Bool) (x : α) : Bool :=
  if b && col x then !(parity x) else parity x

/-- Compte interrogé quand les coordonnées du suffixe sont toutes nulles. -/
def zeroFiber (rows : List α) (cols : List (α → Bool)) (parity : α → Bool) : Nat :=
  rows.countP fun x => !(touched cols x || parity x)

/-- Deux fois l'espérance du nombre de lignes encore acceptées. -/
def potential (rows : List α) (cols : List (α → Bool)) (parity : α → Bool) : Nat :=
  rows.countP (touched cols) + 2 * zeroFiber rows cols parity

private theorem head_potential (x : α) (rows : List α) (cols : List (α → Bool))
    (parity : α → Bool) :
    potential (x :: rows) cols parity = potential rows cols parity +
      (if touched cols x then 1 else if parity x then 0 else 2) := by
  simp only [potential, zeroFiber, List.countP_cons]
  cases a : touched cols x <;> cases b : parity x <;> simp <;> omega

private theorem touched_cons (c : α → Bool) (cs : List (α → Bool)) (x : α) :
    touched (c :: cs) x = (c x || touched cs x) := List.any_cons

theorem conditional_mean (rows : List α) (c : α → Bool) (cs : List (α → Bool))
    (parity : α → Bool) :
    potential rows cs (extend parity c false) + potential rows cs (extend parity c true) =
      2 * potential rows (c :: cs) parity := by
  induction rows with
  | nil => simp [potential, zeroFiber]
  | cons x xs ih =>
    simp only [head_potential, touched_cons]
    cases hp : parity x <;> cases hc : c x <;> cases hs : touched cs x <;>
      simp [extend, hp, hc] at * <;> omega

def chooseBit (rows : List α) (c : α → Bool) (cs : List (α → Bool))
    (parity : α → Bool) : Bool :=
  decide (zeroFiber rows cs (extend parity c true) < zeroFiber rows cs (extend parity c false))

private theorem chooseBit_decreases (rows : List α) (c : α → Bool) (cs : List (α → Bool))
    (parity : α → Bool) :
    potential rows cs (extend parity c (chooseBit rows c cs parity)) ≤
      potential rows (c :: cs) parity := by
  have mean := conditional_mean rows c cs parity
  unfold chooseBit
  by_cases lt : zeroFiber rows cs (extend parity c true) < zeroFiber rows cs (extend parity c false)
  <;> simp only [lt, decide_true, decide_false]
  <;> unfold potential at mean ⊢ <;> omega

/-- Le premier bit à un minimise aussi le compte sur le suffixe nul en cas d'égalité. -/
theorem first_decreases (rows : List α) (c : α → Bool) (cs : List (α → Bool)) :
    potential rows cs (extend (fun _ => false) c true) ≤
      potential rows (c :: cs) (fun _ => false) := by
  induction rows with
  | nil => simp [potential, zeroFiber]
  | cons x xs ih =>
    simp only [head_potential, touched_cons]
    apply Nat.add_le_add ih
    cases hc : c x <;> cases hs : touched cs x <;> simp [extend, hc]

def complete (rows : List α) : List (α → Bool) → (α → Bool) → List Bool
  | [], _ => []
  | c :: cs, parity =>
    let bit := chooseBit rows c cs parity
    bit :: complete rows cs (extend parity c bit)

def coefficients (rows : List α) : List (α → Bool) → List Bool
  | [] => []
  | c :: cs => true :: complete rows cs (extend (fun _ => false) c true)

def parityAfter : List (α → Bool) → List Bool → (α → Bool) → (α → Bool)
  | c :: cs, b :: bs, parity => parityAfter cs bs (extend parity c b)
  | _, _, parity => parity

private theorem complete_decreases (rows : List α) (cs : List (α → Bool)) (parity : α → Bool) :
    potential rows [] (parityAfter cs (complete rows cs parity) parity) ≤
      potential rows cs parity := by
  induction cs generalizing parity with
  | nil => exact Nat.le_refl _
  | cons c cs ih =>
    exact Nat.le_trans (ih (extend parity c (chooseBit rows c cs parity)))
      (chooseBit_decreases rows c cs parity)

private theorem no_toggle (cols : List (α → Bool)) (bits : List Bool) (parity : α → Bool)
    (x : α) (h : touched cols x = false) :
    parityAfter cols bits parity x = parity x := by
  induction cols generalizing parity bits with
  | nil => rfl
  | cons c cs ih =>
    rw [touched_cons, Bool.or_eq_false_iff] at h
    cases bits with
    | nil => rfl
    | cons b bs =>
      change parityAfter cs bs (extend parity c b) x = parity x
      rw [ih bs (extend parity c b) h.2]
      simp [extend, h.1]

private theorem initial (rows : List α) (cols : List (α → Bool)) :
    potential rows cols (fun _ => false) = rows.length + rows.countP (fun x => !(touched cols x)) := by
  induction rows with
  | nil => simp [potential, zeroFiber]
  | cons x xs ih =>
    rw [head_potential, ih, List.length_cons, List.countP_cons]
    cases touched cols x <;> simp <;> omega

def accepted (rows : List α) (cols : List (α → Bool)) (bits : List Bool) : Nat :=
  rows.countP (fun x => !(parityAfter cols bits (fun _ => false) x))

/-- La sélection utilise le total des survivants pour ses comparaisons.
    Les deux listes ci-dessous constituent seulement une partition pour la preuve. -/
theorem selected_score (good bad : List α) (cols : List (α → Bool))
    (good_zero : ∀ x ∈ good, touched cols x = false) :
    2 * accepted bad cols (coefficients (good ++ bad) cols) ≤
      bad.length + bad.countP (fun x => !(touched cols x)) := by
  let p := parityAfter cols (coefficients (good ++ bad) cols) (fun _ => false)
  have h : potential (good ++ bad) [] p ≤ potential (good ++ bad) cols (fun _ => false) := by
    cases cols with
    | nil => exact Nat.le_refl _
    | cons c cs =>
      exact Nat.le_trans (complete_decreases _ cs (extend (fun _ => false) c true)) (first_decreases _ c cs)
  have unhit : good.countP (fun x => !(touched cols x)) = good.length :=
    List.countP_eq_length.mpr (fun x hx => by simp [good_zero x hx])
  have passes : good.countP (fun x => !(p x)) = good.length := by
    apply List.countP_eq_length.mpr
    intro x hx
    simp [p, no_toggle cols _ _ x (good_zero x hx)]
  rw [initial, List.length_append, List.countP_append, unhit] at h
  have terminal : potential (good ++ bad) [] p = 2 * (good ++ bad).countP (fun x => !(p x)) := by
    change (good ++ bad).countP (fun _ => false) + 2 * _ = _
    simp [zeroFiber, touched]
  rw [terminal, List.countP_append, passes] at h
  change 2 * bad.countP (fun x => !(p x)) ≤ _
  omega

private theorem contraction_from_trace (good bad : List α) (cols : List (α → Bool)) (gains : List Nat)
    (good_zero : ∀ x ∈ good, touched cols x = false)
    (positive : 0 < cols.length) (steps : gains.length = cols.length)
    (accounting : gains.sum + bad.countP (fun x => !(touched cols x)) = bad.length)
    (trace : GreedyTrace cols.length (bad.countP (fun x => !(touched cols x))) gains) :
    16 * accepted bad cols (coefficients (good ++ bad) cols) ≤ 11 * bad.length := by
  have cov := coverage_three_eighths _ _ _ positive steps trace
  have score := selected_score good bad cols good_zero
  omega

theorem full_coverage_halves (good bad : List α) (cols : List (α → Bool))
    (good_zero : ∀ x ∈ good, touched cols x = false)
    (all_hit : ∀ x ∈ bad, touched cols x = true) :
    2 * accepted bad cols (coefficients (good ++ bad) cols) ≤ bad.length := by
  have none : bad.countP (fun x => !(touched cols x)) = 0 :=
    List.countP_eq_zero.mpr (fun x hx => by simp [all_hit x hx])
  simpa [none] using selected_score good bad cols good_zero

/-- Les indices déjà choisis sont nuls sur le résidu, on peut donc inclure
    toutes les colonnes dans la comparaison avec la colonne gagnante. -/
def MaxGain (allCols : List (α → Bool)) (bad : List α) : List (α → Bool) → Prop
  | [] => True
  | c :: cs => (∀ d ∈ allCols, bad.countP d ≤ bad.countP c) ∧
      MaxGain allCols (bad.filter (fun x => !(c x))) cs

private def incidences (bad : List α) (allCols : List (α → Bool)) : Nat :=
  (allCols.map (fun c => bad.countP c)).sum

private theorem incidence_cons (x : α) (xs : List α) (cols : List (α → Bool)) :
    incidences (x :: xs) cols = incidences xs cols + cols.countP (fun c => c x) := by
  induction cols with
  | nil => rfl
  | cons c cs ih =>
    simp only [incidences, List.map_cons, List.sum_cons, List.countP_cons] at ih ⊢
    omega

private theorem greedy_gain (bad : List α) (cols : List (α → Bool)) (p : Nat) (best : α → Bool)
    (nonempty : 0 < cols.length)
    (dense : ∀ x ∈ bad, cols.length ≤ p * cols.countP (fun c => c x))
    (maximal : ∀ c ∈ cols, bad.countP c ≤ bad.countP best) : bad.length ≤ p * bad.countP best := by
  have lower : cols.length * bad.length ≤ p * incidences bad cols := by
    clear maximal
    induction bad with
    | nil => simp [incidences]
    | cons x xs ih =>
      have head := dense x (by simp)
      have tail := ih (fun y hy => dense y (by simp [hy]))
      rw [incidence_cons, List.length_cons, Nat.mul_succ, Nat.mul_add]
      omega
  have upper : incidences bad cols ≤ cols.length * bad.countP best := by
    clear lower dense nonempty
    induction cols with
    | nil => simp [incidences]
    | cons c cs ih =>
      have head := maximal c (by simp)
      have tail := ih (fun d hd => maximal d (by simp [hd]))
      change bad.countP c + incidences bad cs ≤ (cs.length+1) * bad.countP best
      rw [Nat.succ_mul]
      omega
  apply Nat.le_of_mul_le_mul_left _ nonempty
  calc
    cols.length * bad.length ≤ p * incidences bad cols := lower
    _ ≤ p * (cols.length * bad.countP best) := Nat.mul_le_mul_left _ upper
    _ = cols.length * (p * bad.countP best) := by ac_rfl

private theorem split_hits (bad : List α) (c : α → Bool) :
    bad.countP c + (bad.filter (fun x => !(c x))).length = bad.length := by
  induction bad with
  | nil => rfl
  | cons x xs ih =>
    cases h : c x <;> simp [h] <;> omega

private theorem gains_exist (allCols : List (α → Bool)) (p : Nat) (cs : List (α → Bool))
    (bad : List α) (nonempty : 0 < allCols.length)
    (dense : ∀ x ∈ bad, allCols.length ≤ p * allCols.countP (fun c => c x))
    (maximal : MaxGain allCols bad cs) :
    ∃ gains : List Nat, gains.length = cs.length ∧
      gains.sum + bad.countP (fun x => !(touched cs x)) = bad.length ∧
      GreedyTrace p (bad.countP (fun x => !(touched cs x))) gains := by
  induction cs generalizing bad with
  | nil => exact ⟨[], rfl, by simp [touched], trivial⟩
  | cons c cs ih =>
    let rest := bad.filter (fun x => !(c x))
    obtain ⟨best, more⟩ := maximal
    have dense_rest : ∀ x ∈ rest, allCols.length ≤ p * allCols.countP (fun d => d x) :=
      fun x hx => dense x (List.mem_filter.mp hx).1
    obtain ⟨gs, size, balance, trace⟩ := ih rest dense_rest more
    have miss : rest.countP (fun x => !(touched cs x)) =
        bad.countP (fun x => !(touched (c :: cs) x)) := by
      change List.countP _ (List.filter _ bad) = _
      rw [List.countP_filter]
      apply List.countP_congr
      intro x _
      rw [touched_cons]
      cases c x <;> cases touched cs x <;> decide
    rw [miss] at balance trace
    have split : bad.countP c + rest.length = bad.length := split_hits bad c
    have gain := greedy_gain bad allCols p c nonempty dense best
    refine ⟨bad.countP c :: gs, by simp [size], ?_, ?_⟩
    · rw [List.sum_cons]
      omega
    · exact ⟨by omega, trace⟩

/-- Après p choix gloutons (p est la longueur de selected), la ligne dont le
    premier bit vaut un conserve au plus 11/16 des fausses affectations. -/
theorem selection_contracts (good bad : List α) (allCols selected : List (α → Bool))
    (nonempty : 0 < allCols.length) (positive : 0 < selected.length)
    (good_zero : ∀ x ∈ good, touched selected x = false)
    (dense : ∀ x ∈ bad, allCols.length ≤ selected.length * allCols.countP (fun c => c x))
    (maximal : MaxGain allCols bad selected) :
    16 * accepted bad selected (coefficients (good ++ bad) selected) ≤ 11 * bad.length := by
  obtain ⟨gs, steps, balance, trace⟩ := gains_exist allCols selected.length selected bad nonempty dense maximal
  exact contraction_from_trace good bad selected gs good_zero positive steps balance trace

/-- Itération sur les préfixes effectivement produits, budget entier inclus. -/
theorem budget_bound (num den n : Nat) (falseCount : Nat → Nat)
    (positive : 0 < den) (start : falseCount 0 ≤ 2^n)
    (step : ∀ j, den * falseCount (j+1) ≤ num * falseCount j) (k : Nat) :
    falseCount k ≤ (2^n * num^k) / den^k := by
  have iter (j : Nat) : den^j * falseCount j ≤ num^j * falseCount 0 := by
    induction j with
    | zero => simp
    | succ j ih =>
      calc
        den^(j+1) * falseCount (j+1) = den^j * (den * falseCount (j+1)) := by
          rw [Nat.pow_succ, Nat.mul_assoc]
        _ ≤ den^j * (num * falseCount j) := Nat.mul_le_mul_left _ (step j)
        _ = num * (den^j * falseCount j) := by ac_rfl
        _ ≤ num * (num^j * falseCount 0) := Nat.mul_le_mul_left _ ih
        _ = num^(j+1) * falseCount 0 := by rw [Nat.pow_succ]; ac_rfl
  apply (Nat.le_div_iff_mul_le (Nat.pow_pos positive)).mpr
  calc
    falseCount k * den^k = den^k * falseCount k := Nat.mul_comm ..
    _ ≤ num^k * falseCount 0 := iter k
    _ ≤ num^k * 2^n := Nat.mul_le_mul_left _ start
    _ = 2^n * num^k := Nat.mul_comm ..

theorem decide_from_budget (score solutions falseCount budget : Nat)
    (count : score = solutions + falseCount) (within : falseCount ≤ budget) :
    (score = 0 → solutions = 0) ∧ (score > budget → 0 < solutions) ∧
      (budget = 0 → score = solutions) := by omega

end Cyc58Final

#print axioms Cyc58Final.selection_contracts
#print axioms Cyc58Final.full_coverage_halves
#print axioms Cyc58Final.budget_bound
#print axioms Cyc58Final.decide_from_budget
