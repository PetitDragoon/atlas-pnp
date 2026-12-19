import Names51
import Obstruction
import Rename51
import Restriction

namespace Circle51

/-- La restriction ne change pas l'ordre canonique des littéraux survivants. -/
theorem residual_qcanon (ρ : PartialAssignment) (c : Clause) :
    residual ρ (qcanon c) = qcanon (residual ρ c) := by
  let cmp := fun (a b : Lit) => decide (2*a.1+a.2.toNat ≤ 2*b.1+b.2.toNat)
  have hs := List.sorted_mergeSort (le := cmp)
    (by intro a b d; simp [cmp]; omega) (by intro a b; simp [cmp]; omega) c
  have sub : (residual ρ (qcanon c)).Sublist (c.mergeSort cmp) :=
    (List.filter_sublist).trans (dedup_sublist _)
  have hc : qcanon (residual ρ (qcanon c)) = residual ρ (qcanon c) := by
    change ((residual ρ (qcanon c)).mergeSort cmp).eraseDups = residual ρ (qcanon c)
    rw [List.mergeSort_of_sorted (hs.sublist sub)]
    exact dedup_eq_of_nodup ((qcanon_nodup c).sublist List.filter_sublist)
  rw [← hc]
  apply qcanon_ext
  simp

@[simp] theorem rename_qcanon (f : Nat → Nat) (c : Clause) :
    rename f (qcanon c) = rename f c := by
  apply qcanon_ext
  simp

private theorem edge_guard_dead {neu k b i j} (hk : 3 ≤ k) (hi : i < 2*k)
    (hj : j < 2*k) (ne : j ≠ i)
    (alive : Survives (isolator neu k b i)
      (qcanon [(edgeLits k j).1,(edgeLits k j).2,(8*j+6,false)])) : False := by
  have h₁ := alive (edgeLits k j).1 (by simp)
  have h₂ := alive (edgeLits k j).2 (by simp)
  change isolator _ _ _ _ (8*(j/2)) ≠ some (edgeLits k j).1.2 at h₁
  change isolator _ _ _ _ (8*((j/2+1)%k)) ≠ some (edgeLits k j).2.2 at h₂
  rw [iso_selector] at h₁ h₂
  have v₁ : selectorValue k i (j/2) ≠ (edgeLits k j).1.2 :=
    fun eq => h₁ (congrArg some eq)
  have v₂ : selectorValue k i ((j/2+1)%k) ≠ (edgeLits k j).2.2 :=
    fun eq => h₂ (congrArg some eq)
  simpa [v₁, v₂, ne] using isolatedObligation hk hi hj

/-- Toutes les gardes étrangères sont satisfaites ; les trois demi-clauses
restantes de la garde isolée sont les images de celles du résidu G. -/
theorem guard_covered {neu : Bool} {k b i j bj : Nat} {c : Clause}
    (hk : 3 ≤ k) (hi : i < 2*k) (hj : j < 2*k) (align : j = i → bj = b)
    (hc : c ∈ guards k bj j) (alive : Survives (isolator neu k b i) c) :
    ∃ a, a ∈ LocalG.axioms ∧ residual (isolator neu k b i) c = rename (localName neu b i) a := by
  by_cases same : j = i
  · subst j
    specialize align rfl
    subst bj
    simp only [guards, List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with rfl | rfl | rfl | rfl
    · refine ⟨_, LocalG.guard_left_mem, ?_⟩
      rw [residual_qcanon, rename_qcanon]
      simp [residual, rename, renameLit, localName]
    · refine ⟨_, LocalG.guard_right_mem, ?_⟩
      rw [residual_qcanon, rename_qcanon]
      simp [residual, rename, renameLit, localName]
    · refine ⟨_, LocalG.guard_end_mem, ?_⟩
      rw [residual_qcanon, rename_qcanon]
      simp [residual, rename, renameLit, localName]
    · exact False.elim ((alive (8*i+6,false) (by simp)) (by simp))
  · simp only [guards, List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with rfl | rfl | rfl | rfl
    · exact False.elim ((alive (8*j+4,true) (by simp)) (by simp [same]))
    · exact False.elim ((alive (8*j+5,true) (by simp)) (by simp [same]))
    · exact False.elim ((alive (8*j+6,true) (by simp)) (by simp [same]))
    · exact False.elim (edge_guard_dead hk hi hj same alive)

end Circle51
