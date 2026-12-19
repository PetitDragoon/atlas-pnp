import Std

namespace Cyc57

abbrev Pair := Bool × Bool

/-- La première coordonnée est lue, la seconde reste libre. -/
def coordinates (s : Bool) (xy : Pair) : Pair :=
  if s then (xy.2, xy.1) else xy

theorem coordinates_involutive (s : Bool) (xy : Pair) :
    coordinates s (coordinates s xy) = xy := by
  cases s <;> rfl

/-- Valeurs de vérité des deux clauses originales avant tout filtrage. -/
def gadget (s : Bool) (xy : Pair) : Pair :=
  (s || xy.1, !s || xy.2)

def visible (s active : Bool) : Pair :=
  if s then (true, active) else (active, true)

theorem gadget_reads_active (s : Bool) (xy : Pair) :
    gadget s xy = visible s (coordinates s xy).1 := by
  cases s <;> rfl

/-- Somme du poids des valeurs de clauses sur toutes les affectations des paires (x,y). -/
def rawCount : List Bool → (List Pair → Nat) → Nat
  | [], weight => weight []
  | s :: ss, weight =>
    let branch := fun x y =>
      rawCount ss (fun tail => weight (gadget s (x, y) :: tail))
    branch false false + branch false true + branch true false + branch true true

/-- Somme du même poids sur les choix d'un bit actif par sélecteur. -/
def activeCount : List Bool → (List Pair → Nat) → Nat
  | [], weight => weight []
  | s :: ss, weight =>
    let branch := fun a => activeCount ss (fun tail => weight (visible s a :: tail))
    branch false + branch true

theorem rawCount_factor (ss : List Bool) (weight : List Pair → Nat) :
    rawCount ss weight = 2 ^ ss.length * activeCount ss weight := by
  induction ss generalizing weight with
  | nil => simp [rawCount, activeCount]
  | cons s ss ih =>
    cases s <;>
      simp only [rawCount, activeCount, ih, gadget, visible, List.length_cons,
        Nat.pow_succ, Nat.mul_add, Nat.add_mul, Nat.mul_two,
        Bool.false_or, Bool.true_or, Bool.not_false, Bool.not_true,
        Bool.false_eq_true, if_false, if_true] <;> omega

/-- Une ligne fixe toutes les autres variables, y compris les sélecteurs. -/
def total {α : Type} (rows : List α) (selectors : α → List Bool)
    (weight : α → List Pair → Nat) : Nat :=
  (rows.map (fun r => rawCount (selectors r) (weight r))).sum

theorem total_factor {α : Type} (rows : List α) (selectors : α → List Bool)
    (weight : α → List Pair → Nat) (t : Nat)
    (lengths : ∀ r ∈ rows, (selectors r).length = t) :
    total rows selectors weight =
      2 ^ t * (rows.map (fun r => activeCount (selectors r) (weight r))).sum := by
  induction rows with
  | nil => simp [total]
  | cons r rs ih =>
    have hr := lengths r (by simp)
    have hrs := ih (fun r' h => lengths r' (by simp [h]))
    simp only [total, List.map_cons, List.sum_cons] at hrs ⊢
    rw [rawCount_factor, hr, hrs, Nat.mul_add]

theorem total_mod_zero {α : Type} (rows : List α) (selectors : α → List Bool)
    (weight : α → List Pair → Nat) (t ell : Nat) (small : ell ≤ t)
    (lengths : ∀ r ∈ rows, (selectors r).length = t) :
    total rows selectors weight % 2 ^ ell = 0 := by
  obtain ⟨extra, rfl⟩ := Nat.exists_eq_add_of_le small
  rw [total_factor rows selectors weight _ lengths, Nat.pow_add, Nat.mul_assoc,
      Nat.mul_mod_right]

/-- Calcul déterministe ayant pour seule entrée l'oracle des résidus.
    Chaque requête peut choisir sa précision et son prédicat. -/
theorem adaptive_collision {Q Answer α β : Type} (run : (Q → Nat) → Answer)
    (left : List α) (right : List β) (ls : α → List Bool) (rs : β → List Bool)
    (lw : Q → α → List Pair → Nat) (rwgt : Q → β → List Pair → Nat)
    (t : Nat) (precision : Q → Nat) (bounded : ∀ q, precision q ≤ t)
    (hl : ∀ r ∈ left, (ls r).length = t) (hr : ∀ r ∈ right, (rs r).length = t) :
    run (fun q => total left ls (lw q) % 2 ^ precision q) =
      run (fun q => total right rs (rwgt q) % 2 ^ precision q) := by
  apply congrArg run
  funext q
  rw [total_mod_zero left ls (lw q) t _ (bounded q) hl,
      total_mod_zero right rs (rwgt q) t _ (bounded q) hr]

/-- Indicatrice de la satisfaction de toutes les paires de clauses. -/
def satisfied : List Pair → Nat
  | [] => 1
  | p :: ps => if p.1 && p.2 then satisfied ps else 0

private theorem active_zero (ss : List Bool) :
    activeCount ss (fun _ => 0) = 0 := by
  induction ss with
  | nil => rfl
  | cons s ss ih => simp [activeCount, ih]

theorem rawCount_satisfied (ss : List Bool) :
    rawCount ss satisfied = 2 ^ ss.length := by
  have uniqueActive : activeCount ss satisfied = 1 := by
    induction ss with
    | nil => rfl
    | cons s ss ih =>
      cases s <;> simp [activeCount, visible, satisfied, active_zero, ih]
  rw [rawCount_factor, uniqueActive, Nat.mul_one]

/-- Quatre clauses des deux cœurs avant bourrage. -/
def core (yes a b c : Bool) : Bool :=
  a && (!a || (if yes then !b else b)) && (!b || c) && !c

/-- Implications qui relient le bit a du cœur à la chaîne des sélecteurs. -/
def links (prev : Bool) : List Bool → Bool
  | [] => true
  | s :: ss => (!prev || s) && links s ss

theorem links_from_true (ss : List Bool) : links true ss = ss.all id := by
  induction ss with
  | nil => rfl
  | cons s ss ih => cases s <;> simp [links, ih]

/-- Compte exact à variables publiques fixées, pour chacune des deux formules témoins. -/
theorem witness_row (yes a b c : Bool) (ss : List Bool) :
    (if core yes a b c && links a ss then rawCount ss satisfied else 0) =
    (if yes && a && !b && !c && ss.all id then 2 ^ ss.length else 0) := by
  cases yes <;> cases a <;> cases b <;> cases c <;>
    simp [core, links_from_true, rawCount_satisfied]

def sumBit (f : Bool → Nat) : Nat := f false + f true

/-- Somme des poids de tous les mots de n sélecteurs. -/
def sumWords : Nat → (List Bool → Nat) → Nat
  | 0, f => f []
  | n + 1, f => sumBit (fun s => sumWords n (fun ss => f (s :: ss)))

private theorem sumWords_zero (n : Nat) : sumWords n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumWords, sumBit, ih]

private theorem sumWords_all_true (n : Nat) (f : List Bool → Nat) :
    sumWords n (fun ss => if ss.all id then f ss else 0) =
      f (List.replicate n true) := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    change sumWords n (fun _ => 0) +
      sumWords n (fun ss => if ss.all id then f (true :: ss) else 0) =
      f (true :: List.replicate n true)
    rw [sumWords_zero, Nat.zero_add, ih]

def witnessCount (yes : Bool) (t : Nat) : Nat :=
  sumBit fun a => sumBit fun b => sumBit fun c =>
    sumWords t fun ss =>
      if core yes a b c && links a ss then rawCount ss satisfied else 0

theorem witness_count (yes : Bool) (t : Nat) :
    witnessCount yes t = if yes then 2 ^ t else 0 := by
  simp only [witnessCount, witness_row]
  cases yes <;> simp only [sumBit, Bool.false_and, Bool.true_and, Bool.not_true,
    Bool.not_false, Bool.false_eq_true, if_false, if_true, sumWords_zero,
    Nat.zero_add, Nat.add_zero]
  simpa only [List.length_replicate] using sumWords_all_true t (fun ss => 2 ^ ss.length)

end Cyc57

#print axioms Cyc57.coordinates_involutive
#print axioms Cyc57.gadget_reads_active
#print axioms Cyc57.rawCount_factor
#print axioms Cyc57.total_factor
#print axioms Cyc57.total_mod_zero
#print axioms Cyc57.adaptive_collision
#print axioms Cyc57.rawCount_satisfied
#print axioms Cyc57.witness_row
#print axioms Cyc57.witness_count
