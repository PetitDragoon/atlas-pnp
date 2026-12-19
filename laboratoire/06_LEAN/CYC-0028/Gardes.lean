namespace ToreGarde

/-- W représente le type des valuations sur l'alphabet frais commun. -/
theorem projection (W : Type) (A B : W → Prop)
    (satA : ∃ w, A w) (satB : ∃ w, B w) (incompatibles : ∀ w, ¬(A w ∧ B w))
    (p q : Bool) :
    (∃ w, (p = false → A w) ∧ (q = false → B w)) ↔ (p || q) = true := by
  obtain ⟨a, ha⟩ := satA
  obtain ⟨b, hb⟩ := satB
  cases p <;> cases q
  · constructor
    · rintro ⟨w, hw, kw⟩
      exact False.elim (incompatibles w ⟨hw rfl, kw rfl⟩)
    · intro imp
      cases imp
  · exact ⟨fun _ => rfl, fun _ => ⟨a, fun _ => ha, (fun h => by cases h)⟩⟩
  · exact ⟨fun _ => rfl, fun _ => ⟨b, (fun h => by cases h), fun _ => hb⟩⟩
  · exact ⟨fun _ => rfl, fun _ => ⟨a, (fun h => by cases h), (fun h => by cases h)⟩⟩

/-- Si tous les indices de H ont les mêmes coordonnées sur K, un seul
    vecteur indicateur dans K sépare leur classe de tout indice extérieur. -/
theorem classe_exacte {I : Type} (K : (I → Bool) → Prop) (H : I → Prop)
    (origine : I) (ho : H origine)
    (egales : ∀ x, H x → ∀ d, K d → d x = d origine)
    (ind : I → Bool) (hi : K ind) (support : ∀ x, H x ↔ ind x = true)
    (x : I) : H x ↔ ∀ d, K d → d x = d origine := by
  constructor
  · exact egales x
  · intro hx
    apply (support x).mpr
    exact (hx ind hi).trans ((support origine).mp ho)

end ToreGarde

#print axioms ToreGarde.projection
#print axioms ToreGarde.classe_exacte
