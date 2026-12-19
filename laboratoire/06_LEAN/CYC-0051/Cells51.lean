import Names51
import Rename51
import Obstruction
import Restriction

namespace Circle51

theorem rename_canonical (f : Nat → Nat) (c : Clause) :
    rename f (qcanon c) = qcanon (c.map (renameLit f)) := by
  apply qcanon_ext
  simp [List.mem_map]

private theorem resting_signs : ∀ (s : Fin 16) (neu : Bool), s.val ≠ 0 →
    (signAt s 3 = false ∨ signAt s 2 = false ∨
      ((neu && s.val == 10) = false ∧ (s.val / 4 == 0) = true)) ∧
    (signAt s 1 = false ∨ signAt s 0 = false ∨
      ((neu && s.val == 10) = false ∧ (s.val / 4 == 0) = false)) := by decide

private theorem outside_left {k b i t s} {neu : Bool} (hs : s < 16) (nz : s ≠ 0)
    (other : t ≠ b) :
    ¬Survives (isolator neu k b i)
      (qcanon [(axis t 0,signAt s 3),(axis t 1,signAt s 2),(pivot neu t s,true)]) := by
  intro alive
  have A := alive _ (mem_qcanon.mpr (List.Mem.head _))
  have B := alive _ (mem_qcanon.mpr (List.Mem.tail _ (List.Mem.head _)))
  have Z := alive _ (mem_qcanon.mpr (List.Mem.tail _ (List.Mem.tail _ (List.Mem.head _))))
  simp only [iso_axis _ k b i t 0 (by decide), iso_axis _ k b i t 1 (by decide),
    if_neg other, iso_pivot _ k b i t s hs, beq_eq_false_iff_ne.mpr other, Bool.or_false] at A B Z
  rcases (resting_signs ⟨s,hs⟩ neu nz).1 with ha | hb | ⟨w,z⟩
  · exact A (congrArg some ha.symm)
  · exact B (congrArg some hb.symm)
  · simp_all

private theorem outside_right {k b i t s} {neu : Bool} (hs : s < 16) (nz : s ≠ 0)
    (other : t ≠ b) :
    ¬Survives (isolator neu k b i)
      (qcanon [(axis t 2,signAt s 1),(axis t 3,signAt s 0),(pivot neu t s,false)]) := by
  intro alive
  have A := alive _ (mem_qcanon.mpr (List.Mem.head _))
  have B := alive _ (mem_qcanon.mpr (List.Mem.tail _ (List.Mem.head _)))
  have Z := alive _ (mem_qcanon.mpr (List.Mem.tail _ (List.Mem.tail _ (List.Mem.head _))))
  simp only [iso_axis _ k b i t 2 (by decide), iso_axis _ k b i t 3 (by decide),
    if_neg other, iso_pivot _ k b i t s hs, beq_eq_false_iff_ne.mpr other, Bool.or_false] at A B Z
  rcases (resting_signs ⟨s,hs⟩ neu nz).2 with ha | hb | ⟨w,z⟩
  · exact A (congrArg some ha.symm)
  · exact B (congrArg some hb.symm)
  · simp_all

theorem cell_covered {k b i t : Nat} {neu : Bool} {c : Clause} (hc : c ∈ cells neu t)
    (alive : Survives (isolator neu k b i) c) :
    ∃ a, a ∈ LocalG.axioms ∧ residual (isolator neu k b i) c = rename (localName neu b i) a := by
  obtain ⟨s,hs,hc⟩ := List.mem_flatMap.mp hc
  have hs' : s ∈ [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] := hs
  have small : s < 16 := by simp at hs'; omega
  have pos : s ≠ 0 := by simp at hs'; omega
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hc
  by_cases same : t = b
  · subst t
    have loc : localName neu b i (5+s) = pivot neu b s := by
      simp [localName, show ¬(5+s ≤ 4) by omega, pos,
        show 6 ≤ 5+s by omega, show 5+s ≤ 20 by omega]
    have axisFree : ∀ j, j < 4 → isolator neu k b i (axis b j) = none := by
      intro j hj; simp [hj]
    have pivotFree : isolator neu k b i (pivot neu b s) = none := by simp [small]
    rcases hc with rfl | rfl
    · refine ⟨_, LocalG.left_mem small, ?_⟩
      rw [rename_canonical]
      simp only [List.map_cons,List.map_nil,renameLit]
      change residual _ _ = qcanon [(axis b 0,signAt s 3),(axis b 1,signAt s 2),(_,true)]
      rw [loc]
      apply List.filter_eq_self.mpr
      intro l hl
      simp only [mem_qcanon, List.mem_cons, List.not_mem_nil, or_false] at hl
      rcases hl with rfl | rfl | rfl <;> simp [axisFree, pivotFree]
    · refine ⟨_, LocalG.right_mem small pos, ?_⟩
      rw [rename_canonical]
      simp only [List.map_cons,List.map_nil,renameLit]
      change residual _ _ = qcanon [(axis b 2,signAt s 1),(axis b 3,signAt s 0),(_,false)]
      rw [loc]
      apply List.filter_eq_self.mpr
      intro l hl
      simp only [mem_qcanon, List.mem_cons, List.not_mem_nil, or_false] at hl
      rcases hl with rfl | rfl | rfl <;> simp [axisFree, pivotFree]
  · rcases hc with rfl | rfl
    · exact False.elim (outside_left small pos same alive)
    · exact False.elim (outside_right small pos same alive)

end Circle51
