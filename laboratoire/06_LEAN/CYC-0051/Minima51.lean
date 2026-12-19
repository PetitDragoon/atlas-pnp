import Lower51
import Construction

namespace Circle51

theorem coeurs_partages (k g : Nat) (hk : 3 ≤ k) (h : Fin (2*k) → Fin g)
    (onto : ∀ b, ∃ i, h i = b) : Minimum (shared k g h) g := by
  refine ⟨shared_lower hk h onto, ?_⟩
  obtain ⟨n,tag,par,r,ref,upper⟩ := Construction.shared_upper hk h
  exact ⟨n,tag,par,r,ref,Nat.le_antisymm upper (shared_lower hk h onto n tag par r ref)⟩

theorem pivot_neutre (k : Nat) (hk : 3 ≤ k) : Minimum (neutral k) (2*k) := by
  refine ⟨neutral_lower hk, ?_⟩
  obtain ⟨n,tag,par,r,ref,upper⟩ := Construction.neutral_upper hk
  exact ⟨n,tag,par,r,ref,Nat.le_antisymm upper (neutral_lower hk n tag par r ref)⟩

theorem deuxMinima : Goal := ⟨coeurs_partages, pivot_neutre⟩

end Circle51

#print axioms Circle51.deuxMinima
