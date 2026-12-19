import Base51

namespace Circle51

private def orderKey (a : Lit) := 2*a.1 + a.2.toNat
private def before (a b : Lit) : Bool := decide (orderKey a ≤ orderKey b)

private theorem before_trans (a b c : Lit) (ab : before a b) (bc : before b c) :
    before a c := by
  simp only [before, decide_eq_true_eq] at *
  omega

private theorem before_total (a b : Lit) : before a b || before b a := by
  simp only [before, Bool.or_eq_true, decide_eq_true_eq]
  omega

private theorem before_antisymm (a b : Lit) (ab : before a b) (ba : before b a) : a = b := by
  rcases a with ⟨x,s⟩
  rcases b with ⟨y,t⟩
  cases s <;> cases t <;> simp [before, orderKey] at * <;> omega

private def insertLit (l : Lit) : Clause → Clause
  | [] => [l]
  | h :: t => if before l h then l :: h :: t else h :: insertLit l t

private def sortLits : Clause → Clause
  | [] => []
  | h :: t => insertLit h (sortLits t)

private theorem insert_perm (l : Lit) (c : Clause) : (insertLit l c).Perm (l :: c) := by
  induction c with
  | nil => exact .refl _
  | cons h t ih =>
    simp only [insertLit]
    split
    · exact .refl _
    · exact (ih.cons h).trans (.swap l h t)

private theorem insert_sorted (l : Lit) (c : Clause)
    (hs : c.Pairwise (fun a b => before a b = true)) :
    (insertLit l c).Pairwise (fun a b => before a b = true) := by
  induction c with
  | nil => simp [insertLit]
  | cons h t ih =>
    obtain ⟨hall, ht⟩ := List.pairwise_cons.mp hs
    simp only [insertLit]
    split
    next hle =>
      apply List.pairwise_cons.mpr
      refine ⟨?_, hs⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · exact hle
      · exact before_trans l h a hle (hall a ha)
    next hgt =>
      apply List.pairwise_cons.mpr
      refine ⟨?_, ih ht⟩
      intro a ha
      rcases List.mem_cons.mp ((insert_perm l t).subset ha) with rfl | ha
      · simpa [hgt] using before_total a h
      · exact hall a ha

private theorem sort_perm (c : Clause) : (sortLits c).Perm c := by
  induction c with
  | nil => exact .refl _
  | cons l t ih => exact (insert_perm l _).trans (ih.cons l)

private theorem sort_sorted (c : Clause) :
    (sortLits c).Pairwise (fun a b => before a b = true) := by
  induction c with
  | nil => simp [sortLits]
  | cons l t ih => exact insert_sorted l _ ih

/-- Version par récurrence structurelle de qcanon, calculable par le noyau. -/
def kernelCanon (c : Clause) : Clause := (sortLits c).eraseDups

theorem qcanon_eq_kernelCanon (c : Clause) : qcanon c = kernelCanon c := by
  apply congrArg (fun (v : Clause) => v.eraseDups)
  apply List.Perm.eq_of_sorted (le := fun a b => before a b = true)
  · intro a b _ _ hab hba
    exact before_antisymm a b hab hba
  · exact List.sorted_mergeSort before_trans before_total _
  · exact sort_sorted c
  · exact (List.mergeSort_perm _ _).trans (sort_perm c).symm

end Circle51
