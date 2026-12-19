import Std

namespace Labo

/-- Nombre de positions de la liste pour lesquelles le prédicat est vrai. -/
def compte {α : Type u} (P : α → Prop) [DecidablePred P] (xs : List α) : Nat :=
  xs.countP (fun a => decide (P a))

/-- Inclusion-exclusion pour deux prédicats décidables. Les doublons de la liste
    sont comptés avec leur multiplicité. -/
theorem inclusionExclusion {α : Type u} (P Q : α → Prop)
    [DecidablePred P] [DecidablePred Q] (xs : List α) :
    compte P xs + compte Q xs =
      compte (fun a => P a ∨ Q a) xs + compte (fun a => P a ∧ Q a) xs := by
  unfold compte
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    by_cases hp : P a <;> by_cases hq : Q a <;>
      simp_all <;> omega

end Labo
