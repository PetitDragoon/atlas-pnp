import Std

namespace Cyc69

inductive Variable where
  | x | a | b | c | d
  deriving DecidableEq

structure Assignment where
  x : Bool
  a : Bool
  b : Bool
  c : Bool
  d : Bool
  deriving DecidableEq

def Assignment.read (u : Assignment) : Variable → Bool
  | .x => u.x
  | .a => u.a
  | .b => u.b
  | .c => u.c
  | .d => u.d

structure Literal where
  var : Variable
  positive : Bool

structure Clause where
  first : Literal
  second : Literal
  third : Literal

def Literal.eval (u : Assignment) (l : Literal) : Bool :=
  u.read l.var == l.positive

def Clause.eval (u : Assignment) (c : Clause) : Bool :=
  c.first.eval u || c.second.eval u || c.third.eval u

def Clause.vars (c : Clause) : List Variable := [c.first.var, c.second.var, c.third.var]

def Clause.signs (c : Clause) : List Bool :=
  [c.first.positive, c.second.positive, c.third.positive]

def forBoth {α : Type} (f : Bool → List α) : List α := f true ++ f false

def block (v w : Variable) (headSign : Bool → Bool → Bool) : List Clause :=
  forBoth fun p => forBoth fun q => [⟨⟨.x, headSign p q⟩, ⟨v, p⟩, ⟨w, q⟩⟩]

def formula (flip : Bool) : List Clause :=
  block .a .b (fun _ _ => true) ++ block .c .d (fun p q => flip && p && q)

theorem same_incidence_one_sign :
    (formula false).length = 8 ∧
    (formula false).map Clause.vars = (formula true).map Clause.vars ∧
    (formula false).all (fun c => decide c.vars.Nodup) = true ∧
    (((formula false).flatMap Clause.signs).zipWith (· != ·)
      ((formula true).flatMap Clause.signs)).count true = 1 := by decide

theorem formula_value (flip : Bool) (u : Assignment) :
    (formula flip).all (Clause.eval u) = (flip && u.x && !u.c && !u.d) := by
  rcases u with ⟨x, a, b, c, d⟩
  cases flip <;> cases x <;> cases a <;> cases b <;> cases c <;> cases d <;> rfl

def assignments : List Assignment :=
  forBoth fun x => forBoth fun a => forBoth fun b =>
    forBoth fun c => forBoth fun d => [⟨x, a, b, c, d⟩]

theorem enumeration_exact (u : Assignment) : assignments.count u = 1 := by
  rcases u with ⟨x, a, b, c, d⟩
  cases x <;> cases a <;> cases b <;> cases c <;> cases d <;> decide

def modelCount (f : List Clause) : Nat :=
  (assignments.filter fun u => f.all (Clause.eval u)).length

theorem witness_counts : modelCount (formula false) = 0 ∧ modelCount (formula true) = 4 := by
  decide

/-- Les mots d'une table ne sont lus que sur la liste de ses ports. -/
structure Row (ι : Type) where
  ports : List ι
  words : List (ι → Bool)

/-- Chaque coordonnée représente la fraction numerator / D pour un même D positif. -/
structure Column (ι : Type) (D : Nat) where
  allowed : Bool
  numerator : ι → Fin (D + 1)

def product : List Nat → Nat
  | [] => 1
  | n :: ns => n * product ns

def wordWeight {ι D} (col : Column ι D) (ports : List ι) (word : ι → Bool) : Nat :=
  product (ports.map fun i => if word i then (col.numerator i).val else D - (col.numerator i).val)

def rowWeight {ι D} (col : Column ι D) (row : Row ι) : Nat :=
  (row.words.map (wordWeight col row.ports)).sum

def columnWeight {ι D} (rows : List (Row ι)) (col : Column ι D) : Nat :=
  if col.allowed then product (rows.map (rowWeight col)) else 0

def contractionNumerator {ι D} (rows : List (Row ι)) (cols : List (Column ι D)) : Nat :=
  (cols.map (columnWeight rows)).sum

private theorem product_positive {α : Type} (f : α → Nat) (xs : List α)
    (h : ∀ x ∈ xs, 0 < f x) : 0 < product (xs.map f) := by
  induction xs with
  | nil => exact Nat.zero_lt_one
  | cons x xs ih =>
    exact Nat.mul_pos (h x (by simp)) (ih fun y hy => h y (by simp [hy]))

private theorem sum_positive {α : Type} (f : α → Nat) (xs : List α) (x : α)
    (hx : x ∈ xs) (hp : 0 < f x) : 0 < (xs.map f).sum := by
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    simp only [List.mem_cons] at hx
    simp only [List.map_cons, List.sum_cons]
    rcases hx with rfl | hx
    · omega
    · have := ih hx
      omega

/-- Une seule colonne autorisée intérieure et un mot permis par ligne suffisent. -/
theorem contraction_positive_of_interior {ι D} (rows : List (Row ι)) (cols : List (Column ι D))
    (col : Column ι D) (present : col ∈ cols) (allowed : col.allowed = true)
    (nonempty : ∀ row ∈ rows, ∃ word, word ∈ row.words)
    (interior : ∀ row ∈ rows, ∀ i ∈ row.ports,
      0 < (col.numerator i).val ∧ (col.numerator i).val < D) :
    0 < contractionNumerator rows cols := by
  apply sum_positive _ _ col present
  simp only [columnWeight, allowed, ↓reduceIte]
  apply product_positive
  intro row hr
  obtain ⟨word, hw⟩ := nonempty row hr
  apply sum_positive _ _ word hw
  apply product_positive
  intro i hi
  obtain ⟨hpos, hlt⟩ := interior row hr i hi
  change 0 < (if word i then (col.numerator i).val else D - (col.numerator i).val)
  cases word i
  · exact Nat.sub_pos_of_lt hlt
  · exact hpos

#print axioms same_incidence_one_sign
#print axioms formula_value
#print axioms enumeration_exact
#print axioms witness_counts
#print axioms contraction_positive_of_interior

end Cyc69
