import Base51

namespace Circle51

theorem dedup_mem {α : Type} [BEq α] [LawfulBEq α] (x : α) (l : List α) :
    x ∈ l.eraseDups ↔ x ∈ l := by
  cases l with
  | nil => simp
  | cons a t =>
    rw [List.eraseDups_cons, List.mem_cons, dedup_mem x (t.filter _)]
    simp only [List.mem_filter, Bool.not_eq_true', beq_eq_false_iff_ne, List.mem_cons]
    grind
termination_by l.length
decreasing_by exact Nat.lt_succ_of_le (List.length_filter_le _ _)

theorem dedup_nodup {α : Type} [BEq α] [LawfulBEq α] (l : List α) :
    l.eraseDups.Nodup := by
  cases l with
  | nil => simp
  | cons a t =>
    rw [List.eraseDups_cons, List.nodup_cons]
    exact ⟨by simp [dedup_mem], dedup_nodup (t.filter _)⟩
termination_by l.length
decreasing_by exact Nat.lt_succ_of_le (List.length_filter_le _ _)

theorem dedup_sublist {α : Type} [BEq α] [LawfulBEq α] (l : List α) :
    l.eraseDups.Sublist l := by
  cases l with
  | nil => simp
  | cons a t =>
    rw [List.eraseDups_cons]
    exact ((dedup_sublist (t.filter _)).trans List.filter_sublist).cons₂ a
termination_by l.length
decreasing_by exact Nat.lt_succ_of_le (List.length_filter_le _ _)

@[simp] theorem mem_qcanon {x : Lit} {l : Clause} : x ∈ qcanon l ↔ x ∈ l := by
  simp [qcanon, dedup_mem]

theorem qcanon_nodup (l : Clause) : (qcanon l).Nodup := dedup_nodup _

private def key (x : Lit) := 2*x.1+x.2.toNat

private theorem ordered (l : Clause) : (qcanon l).Pairwise (fun a b => key a ≤ key b) := by
  let cmp := fun a b => decide (key a ≤ key b)
  have order := List.sorted_mergeSort (le := cmp)
    (by intro a b c; simp [cmp]; omega)
    (by intro a b; simp [cmp]; omega) l
  have sub := dedup_sublist (l.mergeSort cmp)
  exact (order.sublist sub).imp (fun h => of_decide_eq_true h)

theorem qcanon_ext {a b : Clause} (h : ∀ l, l ∈ a ↔ l ∈ b) : qcanon a = qcanon b := by
  apply List.Perm.eq_of_sorted (le := fun x y => key x ≤ key y) _ (ordered a) (ordered b)
  · apply List.perm_iff_count.mpr
    intro x
    rw [(qcanon_nodup a).count, (qcanon_nodup b).count]
    simp [h]
  · intro x y _ _ h₁ h₂
    obtain ⟨i,s⟩ := x
    obtain ⟨j,t⟩ := y
    cases s <;> cases t <;> simp_all [key] <;> omega

@[simp] theorem qcanon_idem (a : Clause) : qcanon (qcanon a) = qcanon a :=
  qcanon_ext (fun _ => mem_qcanon)

end Circle51
