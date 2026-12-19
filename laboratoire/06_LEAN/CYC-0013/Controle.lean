namespace Tomographie

/-- Le test de réparation réussit exactement lorsque z est un mot du modèle
    et que le support observé est ce modèle privé de z. -/
theorem reparation_singleton {Mot : Type} [DecidableEq Mot]
    (R T : Mot → Prop) (z : Mot) :
    (¬ R z ∧ ∀ x, T x ↔ R x ∨ x = z) ↔
      (T z ∧ ∀ x, R x ↔ T x ∧ x ≠ z) := by
  constructor
  · rintro ⟨absent, repare⟩
    refine ⟨(repare z).mpr (Or.inr rfl), ?_⟩
    intro x
    constructor
    · intro hx
      exact ⟨(repare x).mpr (Or.inl hx), fun h => absent (h ▸ hx)⟩
    · rintro ⟨hx, distinct⟩
      exact ((repare x).mp hx).resolve_right distinct
  · rintro ⟨present, omission⟩
    refine ⟨fun hz => ((omission z).mp hz).2 rfl, ?_⟩
    intro x
    constructor
    · intro hx
      by_cases h : x = z
      · exact Or.inr h
      · exact Or.inl ((omission x).mpr ⟨hx, h⟩)
    · rintro (hx | rfl)
      · exact ((omission x).mp hx).1
      · exact present

end Tomographie

#print axioms Tomographie.reparation_singleton
