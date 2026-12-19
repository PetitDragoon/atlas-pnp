namespace Lampes

def seconde (t u : Bool) : Bool := if t then u else !u

/-- Les quatre clauses finales, évaluées sur le fil résultat et les deux lampes. -/
def clausesFinales (t u v : Bool) : Bool :=
  (t || u || v) && (t || !u || !v) && (!t || u || !v) && (!t || !u || v)

theorem graphe_final (t u v : Bool) :
    clausesFinales t u v = true ↔ v = seconde t u := by
  cases t <;> cases u <;> cases v <;> decide

/-- Chaque occurrence d'une entrée contribue une case pour chacun des deux choix de U. -/
def sorties {α : Type} (f : α → Bool) : List α → List (Bool × Bool)
  | [] => []
  | x :: xs => (false, seconde (f x) false) :: (true, seconde (f x) true) :: sorties f xs

theorem quatre_effectifs {α : Type} (f : α → Bool) (xs : List α) :
    let s := xs.countP f
    let n := xs.length
    let ys := sorties f xs
    ys.count (false, false) = s ∧ ys.count (false, true) = n - s ∧
    ys.count (true, false) = n - s ∧ ys.count (true, true) = s := by
  dsimp only
  induction xs with
  | nil => exact ⟨rfl, rfl, rfl, rfl⟩
  | cons x xs ih =>
    obtain ⟨h₀₀, h₀₁, h₁₀, h₁₁⟩ := ih
    have borne := List.countP_le_length (p := f) (l := xs)
    cases h : f x <;>
      simp [sorties, seconde, h, h₀₀, h₀₁, h₁₀, h₁₁] <;>
      omega

theorem coincidence_iff {α : Type} (f : α → Bool) (xs : List α) :
    (true, true) ∈ sorties f xs ↔ ∃ x ∈ xs, f x = true := by
  induction xs with
  | nil => simp [sorties]
  | cons x xs ih => cases h : f x <;> simp [sorties, seconde, h, ih]

end Lampes

#print axioms Lampes.graphe_final
#print axioms Lampes.quatre_effectifs
#print axioms Lampes.coincidence_iff
