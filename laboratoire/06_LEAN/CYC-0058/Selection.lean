import Std

namespace Cyc58

variable {α : Type}

def extendParity (parity column : α → Bool) (bit : Bool) (x : α) : Bool :=
  if bit then xor (parity x) (column x) else parity x

def hasFree (columns : List (α → Bool)) (x : α) : Bool :=
  columns.any (fun c => c x)

/-- Deux fois le score moyen d'une affectation, les bits restants étant libres. -/
def weight (columns : List (α → Bool)) (parity : α → Bool) (x : α) : Nat :=
  if hasFree columns x then 1 else if parity x then 0 else 2

def potential (rows : List α) (columns : List (α → Bool)) (parity : α → Bool) : Nat :=
  (rows.map (weight columns parity)).sum

/-- Compte de la fibre où le suffixe des violations et la parité sont nuls. -/
def fixedEven (rows : List α) (columns : List (α → Bool)) (parity : α → Bool) : Nat :=
  (rows.map (fun x => if hasFree columns x || parity x then 0 else 1)).sum

def freeCount (rows : List α) (columns : List (α → Bool)) : Nat :=
  (rows.map (fun x => if hasFree columns x then 1 else 0)).sum

theorem potential_decomposition (rows : List α) (columns : List (α → Bool))
    (parity : α → Bool) :
    potential rows columns parity = freeCount rows columns + 2 * fixedEven rows columns parity := by
  induction rows with
  | nil => simp [potential, freeCount, fixedEven]
  | cons x xs ih =>
    simp only [potential, freeCount, fixedEven, List.map_cons, List.sum_cons] at ih ⊢
    cases h : hasFree columns x <;> cases hp : parity x <;>
      simp [weight, h, hp, Nat.mul_add] at ih ⊢ <;> omega

theorem potential_split (rows : List α) (column : α → Bool)
    (rest : List (α → Bool)) (parity : α → Bool) :
    2 * potential rows (column :: rest) parity =
      potential rows rest (extendParity parity column false) +
      potential rows rest (extendParity parity column true) := by
  induction rows with
  | nil => simp [potential]
  | cons x xs ih =>
    simp only [potential, List.map_cons, List.sum_cons, Nat.mul_add] at ih ⊢
    have localSplit : 2 * weight (column :: rest) parity x =
        weight rest (extendParity parity column false) x +
          weight rest (extendParity parity column true) x := by
      have consFree : hasFree (column :: rest) x = (column x || hasFree rest x) := by
        simp only [hasFree, List.any_cons]
      cases hc : column x <;> cases hf : hasFree rest x <;> cases hp : parity x <;>
        simp [weight, consFree, hc, hf, hp, extendParity]
    omega

/-- Le bit zéro gagne en cas d'égalité des comptes de la fibre. -/
def nextBit (rows : List α) (column : α → Bool) (rest : List (α → Bool))
    (parity : α → Bool) : Bool :=
  decide (fixedEven rows rest (extendParity parity column true) <
    fixedEven rows rest (extendParity parity column false))

theorem chosen_potential_le (rows : List α) (column : α → Bool)
    (rest : List (α → Bool)) (parity : α → Bool) :
    potential rows rest (extendParity parity column (nextBit rows column rest parity)) ≤
      potential rows (column :: rest) parity := by
  have h := potential_split rows column rest parity
  have h₀ := potential_decomposition rows rest (extendParity parity column false)
  have h₁ := potential_decomposition rows rest (extendParity parity column true)
  unfold nextBit
  by_cases hc : fixedEven rows rest (extendParity parity column true) <
      fixedEven rows rest (extendParity parity column false)
  · simp only [hc, decide_true]
    omega
  · simp only [hc, decide_false]
    omega

def chooseBits (rows : List α) : List (α → Bool) → (α → Bool) → List Bool
  | [], _ => []
  | column :: rest, parity =>
    let bit := nextBit rows column rest parity
    bit :: chooseBits rows rest (extendParity parity column bit)

def evalBits : List (α → Bool) → List Bool → (α → Bool) → (α → Bool)
  | column :: rest, bit :: tail, parity =>
    evalBits rest tail (extendParity parity column bit)
  | _, _, parity => parity

theorem chooseBits_length (rows : List α) (columns : List (α → Bool)) (parity : α → Bool) :
    (chooseBits rows columns parity).length = columns.length := by
  induction columns generalizing parity with
  | nil => rfl
  | cons c cs ih => simp [chooseBits, ih]

theorem final_potential_le (rows : List α) (columns : List (α → Bool)) (parity : α → Bool) :
    potential rows [] (evalBits columns (chooseBits rows columns parity) parity) ≤
      potential rows columns parity := by
  induction columns generalizing parity with
  | nil => exact Nat.le_refl _
  | cons c cs ih =>
    exact Nat.le_trans (ih (extendParity parity c (nextBit rows c cs parity)))
      (chosen_potential_le rows c cs parity)

def zeroParity (_ : α) : Bool := false

theorem first_fixed_le (rows : List α) (c : α → Bool) (rest : List (α → Bool)) :
    fixedEven rows rest (extendParity zeroParity c true) ≤
      fixedEven rows rest (extendParity zeroParity c false) := by
  induction rows with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
    simp only [fixedEven, List.map_cons, List.sum_cons] at ih ⊢
    apply Nat.add_le_add _ ih
    cases hasFree rest x <;> cases hc : c x <;> simp [hc, extendParity, zeroParity]

theorem first_potential_le (rows : List α) (c : α → Bool) (rest : List (α → Bool)) :
    potential rows rest (extendParity zeroParity c true) ≤
      potential rows (c :: rest) zeroParity := by
  have h := potential_split rows c rest zeroParity
  have h₀ := potential_decomposition rows rest (extendParity zeroParity c false)
  have h₁ := potential_decomposition rows rest (extendParity zeroParity c true)
  have cmp := first_fixed_le rows c rest
  omega

/-- Le premier bit vaut un sans requête. Les bits suivants utilisent la comparaison. -/
def beginBits (rows : List α) : List (α → Bool) → List Bool
  | [] => []
  | c :: rest => true :: chooseBits rows rest (extendParity zeroParity c true)

theorem beginBits_length (rows : List α) (columns : List (α → Bool)) :
    (beginBits rows columns).length = columns.length := by
  cases columns <;> simp [beginBits, chooseBits_length]

theorem begin_potential_le (rows : List α) (columns : List (α → Bool)) :
    potential rows [] (evalBits columns (beginBits rows columns) zeroParity) ≤
      potential rows columns zeroParity := by
  cases columns with
  | nil => exact Nat.le_refl _
  | cons c cs =>
    exact Nat.le_trans (final_potential_le rows cs (extendParity zeroParity c true))
      (first_potential_le rows c cs)

def score (rows : List α) (columns : List (α → Bool)) : Nat :=
  fixedEven rows [] (evalBits columns (beginBits rows columns) zeroParity)

private theorem root_potential (rows : List α) (columns : List (α → Bool)) :
    potential rows columns zeroParity = rows.length + fixedEven rows columns zeroParity := by
  induction rows with
  | nil => simp [potential, fixedEven]
  | cons x xs ih =>
    simp only [potential, fixedEven, List.map_cons, List.sum_cons, List.length_cons] at ih ⊢
    cases h : hasFree columns x <;> simp [zeroParity, weight, h] at ih ⊢ <;> omega

theorem score_bound (rows : List α) (columns : List (α → Bool)) :
    2 * score rows columns ≤ rows.length + fixedEven rows columns zeroParity := by
  have h := begin_potential_le rows columns
  rw [root_potential, potential_decomposition] at h
  unfold score
  omega

def tally {β : Type} (xs : List β) (f : β → Nat) : Nat := (xs.map f).sum

private theorem tally_zero {β : Type} (xs : List β) : tally xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simpa [tally] using ih

private theorem tally_add {β : Type} (xs : List β) (f g : β → Nat) :
    tally xs (fun x => f x + g x) = tally xs f + tally xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change f x + g x + tally xs (fun y => f y + g y) =
      (f x + tally xs f) + (g x + tally xs g)
    omega

private theorem double_count {β : Type} (xs : List α) (ys : List β) (f : α → β → Nat) :
    tally xs (fun x => tally ys (f x)) = tally ys (fun y => tally xs (fun x => f x y)) := by
  induction xs with
  | nil => exact (tally_zero ys).symm
  | cons x xs ih =>
    change tally ys (f x) + tally xs (fun z => tally ys (f z)) =
      tally ys (fun y => f x y + tally xs (fun z => f z y))
    rw [tally_add, ih]

private theorem tally_upper {β : Type} (xs : List β) (f : β → Nat) (b : Nat)
    (h : ∀ x ∈ xs, f x ≤ b) : tally xs f ≤ xs.length * b := by
  induction xs with
  | nil => simp [tally]
  | cons x xs ih =>
    have head := h x (by simp)
    have tail := ih (fun y hy => h y (by simp [hy]))
    simpa [tally, Nat.succ_mul, Nat.add_comm] using Nat.add_le_add head tail

private theorem tally_lower {β : Type} (xs : List β) (f : β → Nat) (b p : Nat)
    (h : ∀ x ∈ xs, b ≤ p * f x) : xs.length * b ≤ p * tally xs f := by
  induction xs with
  | nil => simp [tally]
  | cons x xs ih =>
    have head := h x (by simp)
    have tail := ih (fun y hy => h y (by simp [hy]))
    simpa [tally, Nat.succ_mul, Nat.mul_add, Nat.add_comm] using Nat.add_le_add head tail

/-- Une colonne de gain maximal touche au moins un p-ième des faux encore découverts. -/
theorem greedy_step (rows : List α) (allColumns : List (α → Bool)) (best : α → Bool)
    (p : Nat) (nonempty : 0 < allColumns.length)
    (dense : ∀ x ∈ rows, allColumns.length ≤ p * tally allColumns (fun c => (c x).toNat))
    (maximal : ∀ c ∈ allColumns,
      tally rows (fun x => (c x).toNat) ≤ tally rows (fun x => (best x).toNat)) :
    rows.length ≤ p * tally rows (fun x => (best x).toNat) := by
  have lower := tally_lower rows _ _ _ dense
  rw [double_count rows allColumns (fun x c => (c x).toNat)] at lower
  have upper := tally_upper allColumns _ _ maximal
  have bound := Nat.le_trans lower (Nat.mul_le_mul_left p upper)
  apply Nat.le_of_mul_le_mul_left _ nonempty
  simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using bound

/-- Les gains successifs sont les nombres de faux vecteurs nouvellement touchés.
    Le faux résidu final est u. Avant le gain h, le résidu vaut h + somme(suite) + u. -/
def CoverageTrace (p u : Nat) : List Nat → Prop
  | [] => True
  | h :: hs => h + hs.sum + u ≤ p * h ∧ CoverageTrace p u hs

private theorem trace_sum (p u : Nat) (hits : List Nat) (ht : CoverageTrace p u hits) :
    hits.length * u ≤ p * hits.sum := by
  induction hits with
  | nil => simp
  | cons h hs ih =>
    obtain ⟨step, tail⟩ := ht
    have thisStep : u ≤ p * h := by omega
    simpa [Nat.add_mul, Nat.mul_add, Nat.add_comm, Nat.add_left_comm,
      Nat.add_assoc] using Nat.add_le_add thisStep (ih tail)

theorem half_covered (p u : Nat) (hits : List Nat) (hp : 0 < p)
    (size : hits.length = p) (ht : CoverageTrace p u hits) : u ≤ hits.sum := by
  apply Nat.le_of_mul_le_mul_left _ hp
  simpa [size] using trace_sum p u hits ht

/-- Le théorème relie les comptes du résidu de la couverture au score de
    la liste de bits effectivement choisie sur toutes les lignes survivantes. -/
theorem selection_contracts (rows : List α) (columns : List (α → Bool))
    (c u survivors : Nat) (hits : List Nat) (positive : 0 < columns.length)
    (steps : hits.length = columns.length)
    (cover : CoverageTrace columns.length u hits)
    (start : rows.length = c + hits.sum + u)
    (uncovered : fixedEven rows columns zeroParity = c + u)
    (finish : score rows columns = c + survivors) :
    4 * survivors ≤ 3 * (hits.sum + u) := by
  have root := score_bound rows columns
  have half := half_covered columns.length u hits positive steps cover
  omega

end Cyc58

#print axioms Cyc58.potential_decomposition
#print axioms Cyc58.potential_split
#print axioms Cyc58.chosen_potential_le
#print axioms Cyc58.chooseBits_length
#print axioms Cyc58.final_potential_le
#print axioms Cyc58.first_fixed_le
#print axioms Cyc58.first_potential_le
#print axioms Cyc58.beginBits_length
#print axioms Cyc58.begin_potential_le
#print axioms Cyc58.score_bound
#print axioms Cyc58.greedy_step
#print axioms Cyc58.half_covered
#print axioms Cyc58.selection_contracts
