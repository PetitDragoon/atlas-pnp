import Labo

-- L'énoncé cible utilise le comptage natif des listes.
example {α : Type u} (P Q : α → Prop) [DecidablePred P] [DecidablePred Q] (xs : List α) :
    xs.countP (fun a => decide (P a)) + xs.countP (fun a => decide (Q a)) =
      xs.countP (fun a => decide (P a ∨ Q a)) +
      xs.countP (fun a => decide (P a ∧ Q a)) :=
  Labo.inclusionExclusion P Q xs

#print axioms Labo.inclusionExclusion
