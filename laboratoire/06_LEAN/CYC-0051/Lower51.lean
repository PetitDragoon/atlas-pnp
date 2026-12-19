import Cells51
import Isolation51
import Separate51

namespace Circle51

private def imageTable (neu : Bool) (b i : Nat) (c : Clause) : Prop :=
  ∃ a, a ∈ LocalG.table ∧ c = rename (localName neu b i) a

private theorem image_closed (neu : Bool) (b i : Nat) : ClosedThree (imageTable neu b i) :=
  fun _ _ _ _ => renamed_closed (localName_inj neu b i) LocalG.closed

private theorem image_no_empty (neu : Bool) (b i : Nat) : ¬imageTable neu b i [] := by
  rintro ⟨a,ha,eq⟩
  apply LocalG.empty_not_mem
  cases a with
  | nil => exact ha
  | cons l rest =>
    have mem : renameLit (localName neu b i) l ∈ rename (localName neu b i) (l :: rest) :=
      mem_rename.mpr ⟨l,List.mem_cons_self,rfl⟩
    rw [← eq] at mem
    contradiction

private theorem liftInput {neu b i c} (h : ∃ a, a ∈ LocalG.axioms ∧
    c = rename (localName neu b i) a) : imageTable neu b i c := by
  obtain ⟨a,ha,eq⟩ := h
  exact ⟨a, LocalG.axiom_mem ha, eq⟩

theorem shared_lower {k g : Nat} (hk : 3 ≤ k) (h : Fin (2*k) → Fin g)
    (onto : ∀ b, ∃ i, h i = b) :
    ∀ n tag par r, Refutes (shared k g h) n tag par r → g ≤ cost n tag par r := by
  apply shared_lower_of_local h onto (fun i => imageTable false (h i).val i.val)
    (fun _ => image_closed _ _ _) (fun _ => image_no_empty _ _ _)
  rintro i c (⟨b,hc⟩ | ⟨j,hc⟩) alive
  · exact liftInput (cell_covered hc alive)
  · apply liftInput
    exact guard_covered hk i.isLt j.isLt (fun eq => congrArg (fun n => (h n).val) (Fin.ext eq)) hc alive

theorem neutral_lower {k : Nat} (hk : 3 ≤ k) :
    ∀ n tag par r, Refutes (neutral k) n tag par r → 2*k ≤ cost n tag par r := by
  apply neutral_lower_of_local k (fun i => imageTable true i.val i.val)
    (fun _ => image_closed _ _ _) (fun _ => image_no_empty _ _ _)
  rintro i c ⟨j, hc | hc⟩ alive
  · exact liftInput (cell_covered hc alive)
  · exact liftInput (guard_covered hk i.isLt j.isLt (fun e => e) hc alive)

end Circle51
#print axioms Circle51.shared_lower
#print axioms Circle51.neutral_lower
