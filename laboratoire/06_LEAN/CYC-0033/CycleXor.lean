namespace CycleXor

/-- Inverser le bit initial inverse le bit obtenu après toute la liste. -/
private theorem inverse_depart (xs : List Bool) (s : Bool) :
    xs.foldl Bool.xor (!s) = !(xs.foldl Bool.xor s) := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih =>
    change xs.foldl Bool.xor ((!s).xor x) = !(xs.foldl Bool.xor (s.xor x))
    rw [show (!s).xor x = !(s.xor x) by cases s <;> cases x <;> rfl]
    exact ih (s.xor x)

theorem fermeture_iff_parite_nulle :
    ∀ xs : List Bool, (∃ s : Bool, xs.foldl Bool.xor s = s) ↔ xs.foldl Bool.xor false = false := by
  intro xs
  constructor
  · rintro ⟨s, ferme⟩
    cases s with
    | false => exact ferme
    | true =>
      have h : (!(xs.foldl Bool.xor false)) = true := (inverse_depart xs false).symm.trans ferme
      cases parite : xs.foldl Bool.xor false with
      | false => rfl
      | true => rw [parite] at h; contradiction
  · intro parite
    exact ⟨false, parite⟩

end CycleXor

#print axioms CycleXor.fermeture_iff_parite_nulle
