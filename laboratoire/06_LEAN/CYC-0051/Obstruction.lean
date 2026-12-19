import Calcul51

namespace Circle51.LocalG

/-- Le résidu d'une garde : quatre axes 1–4, pivots 5–20 et relais 21.
La signature zéro porte la garde ; le signe positif vaut vrai. -/
private def makeAxioms (canon : Clause → Clause) : List Clause :=
  ((List.range 16).flatMap fun j =>
    [canon [(1, signAt j 3), (2, signAt j 2), (5+j,true)],
     canon [(3, signAt j 1), (if j = 0 then 21 else 4, signAt j 0), (5+j,false)]])
  ++ [canon [(21,false),(4,true)]]

def axioms : List Clause := makeAxioms qcanon

private theorem axpair {j : Nat} (hj : j < 16) :
    ∀ c ∈ [qcanon [(1, signAt j 3), (2, signAt j 2), (5+j,true)],
       qcanon [(3, signAt j 1), (if j = 0 then 21 else 4, signAt j 0), (5+j,false)]],
       c ∈ axioms := by
  intro c hc
  apply List.mem_append_left
  exact List.mem_flatMap.mpr ⟨j, List.mem_range.mpr hj, hc⟩

theorem left_mem {j : Nat} (hj : j < 16) :
    qcanon [(1,signAt j 3),(2,signAt j 2),(5+j,true)] ∈ axioms :=
  axpair hj _ (by simp)

theorem right_mem {j : Nat} (hj : j < 16) (hne : j ≠ 0) :
    qcanon [(3,signAt j 1),(4,signAt j 0),(5+j,false)] ∈ axioms := by
  apply axpair (j := j) hj
  simp [hne]

theorem guard_left_mem : qcanon [(1,true),(2,true),(5,true)] ∈ axioms :=
  left_mem (j := 0) (by decide)

theorem guard_right_mem : qcanon [(3,true),(21,true),(5,false)] ∈ axioms := by
  apply axpair (j := 0) (by decide)
  exact List.mem_cons.mpr (Or.inr List.mem_cons_self)

theorem guard_end_mem : qcanon [(21,false),(4,true)] ∈ axioms :=
  List.mem_append_right _ List.mem_cons_self

/-- Certificat explicite ; les étiquettes suivent l'ordre de qcanon. -/
def table : List Clause :=
  [[(1, false), (2, false), (17, true)],
   [(1, false), (2, false), (18, true)],
   [(1, false), (2, false), (19, true)],
   [(1, false), (2, false), (20, true)],
   [(1, false), (2, true), (13, true)],
   [(1, false), (2, true), (14, true)],
   [(1, false), (2, true), (15, true)],
   [(1, false), (2, true), (16, true)],
   [(1, false), (13, true), (17, true)],
   [(1, false), (13, true), (18, true)],
   [(1, false), (13, true), (19, true)],
   [(1, false), (13, true), (20, true)],
   [(1, false), (14, true), (17, true)],
   [(1, false), (14, true), (18, true)],
   [(1, false), (14, true), (19, true)],
   [(1, false), (14, true), (20, true)],
   [(1, false), (15, true), (17, true)],
   [(1, false), (15, true), (18, true)],
   [(1, false), (15, true), (19, true)],
   [(1, false), (15, true), (20, true)],
   [(1, false), (16, true), (17, true)],
   [(1, false), (16, true), (18, true)],
   [(1, false), (16, true), (19, true)],
   [(1, false), (16, true), (20, true)],
   [(1, true), (2, false), (9, true)],
   [(1, true), (2, false), (10, true)],
   [(1, true), (2, false), (11, true)],
   [(1, true), (2, false), (12, true)],
   [(1, true), (2, true), (5, true)],
   [(1, true), (2, true), (6, true)],
   [(1, true), (2, true), (7, true)],
   [(1, true), (2, true), (8, true)],
   [(1, true), (5, true), (9, true)],
   [(1, true), (5, true), (10, true)],
   [(1, true), (5, true), (11, true)],
   [(1, true), (5, true), (12, true)],
   [(1, true), (6, true), (9, true)],
   [(1, true), (6, true), (10, true)],
   [(1, true), (6, true), (11, true)],
   [(1, true), (6, true), (12, true)],
   [(1, true), (7, true), (9, true)],
   [(1, true), (7, true), (10, true)],
   [(1, true), (7, true), (11, true)],
   [(1, true), (7, true), (12, true)],
   [(1, true), (8, true), (9, true)],
   [(1, true), (8, true), (10, true)],
   [(1, true), (8, true), (11, true)],
   [(1, true), (8, true), (12, true)],
   [(2, false), (9, true), (17, true)],
   [(2, false), (9, true), (18, true)],
   [(2, false), (9, true), (19, true)],
   [(2, false), (9, true), (20, true)],
   [(2, false), (10, true), (17, true)],
   [(2, false), (10, true), (18, true)],
   [(2, false), (10, true), (19, true)],
   [(2, false), (10, true), (20, true)],
   [(2, false), (11, true), (17, true)],
   [(2, false), (11, true), (18, true)],
   [(2, false), (11, true), (19, true)],
   [(2, false), (11, true), (20, true)],
   [(2, false), (12, true), (17, true)],
   [(2, false), (12, true), (18, true)],
   [(2, false), (12, true), (19, true)],
   [(2, false), (12, true), (20, true)],
   [(2, true), (5, true), (13, true)],
   [(2, true), (5, true), (14, true)],
   [(2, true), (5, true), (15, true)],
   [(2, true), (5, true), (16, true)],
   [(2, true), (6, true), (13, true)],
   [(2, true), (6, true), (14, true)],
   [(2, true), (6, true), (15, true)],
   [(2, true), (6, true), (16, true)],
   [(2, true), (7, true), (13, true)],
   [(2, true), (7, true), (14, true)],
   [(2, true), (7, true), (15, true)],
   [(2, true), (7, true), (16, true)],
   [(2, true), (8, true), (13, true)],
   [(2, true), (8, true), (14, true)],
   [(2, true), (8, true), (15, true)],
   [(2, true), (8, true), (16, true)],
   [(3, false), (4, false), (8, false)],
   [(3, false), (4, false), (12, false)],
   [(3, false), (4, false), (16, false)],
   [(3, false), (4, false), (20, false)],
   [(3, false), (4, true), (7, false)],
   [(3, false), (4, true), (11, false)],
   [(3, false), (4, true), (15, false)],
   [(3, false), (4, true), (19, false)],
   [(3, false), (7, false), (8, false)],
   [(3, false), (7, false), (12, false)],
   [(3, false), (7, false), (16, false)],
   [(3, false), (7, false), (20, false)],
   [(3, false), (8, false), (11, false)],
   [(3, false), (8, false), (15, false)],
   [(3, false), (8, false), (19, false)],
   [(3, false), (8, false), (21, false)],
   [(3, false), (11, false), (12, false)],
   [(3, false), (11, false), (16, false)],
   [(3, false), (11, false), (20, false)],
   [(3, false), (12, false), (15, false)],
   [(3, false), (12, false), (19, false)],
   [(3, false), (12, false), (21, false)],
   [(3, false), (15, false), (16, false)],
   [(3, false), (15, false), (20, false)],
   [(3, false), (16, false), (19, false)],
   [(3, false), (16, false), (21, false)],
   [(3, false), (19, false), (20, false)],
   [(3, false), (20, false), (21, false)],
   [(3, true), (4, false), (6, false)],
   [(3, true), (4, false), (10, false)],
   [(3, true), (4, false), (14, false)],
   [(3, true), (4, false), (18, false)],
   [(3, true), (4, true), (5, false)],
   [(3, true), (4, true), (9, false)],
   [(3, true), (4, true), (13, false)],
   [(3, true), (4, true), (17, false)],
   [(3, true), (5, false), (6, false)],
   [(3, true), (5, false), (10, false)],
   [(3, true), (5, false), (14, false)],
   [(3, true), (5, false), (18, false)],
   [(3, true), (5, false), (21, true)],
   [(3, true), (6, false), (9, false)],
   [(3, true), (6, false), (13, false)],
   [(3, true), (6, false), (17, false)],
   [(3, true), (6, false), (21, false)],
   [(3, true), (9, false), (10, false)],
   [(3, true), (9, false), (14, false)],
   [(3, true), (9, false), (18, false)],
   [(3, true), (10, false), (13, false)],
   [(3, true), (10, false), (17, false)],
   [(3, true), (10, false), (21, false)],
   [(3, true), (13, false), (14, false)],
   [(3, true), (13, false), (18, false)],
   [(3, true), (14, false), (17, false)],
   [(3, true), (14, false), (21, false)],
   [(3, true), (17, false), (18, false)],
   [(3, true), (18, false), (21, false)],
   [(4, false), (6, false), (8, false)],
   [(4, false), (6, false), (12, false)],
   [(4, false), (6, false), (16, false)],
   [(4, false), (6, false), (20, false)],
   [(4, false), (8, false), (10, false)],
   [(4, false), (8, false), (14, false)],
   [(4, false), (8, false), (18, false)],
   [(4, false), (10, false), (12, false)],
   [(4, false), (10, false), (16, false)],
   [(4, false), (10, false), (20, false)],
   [(4, false), (12, false), (14, false)],
   [(4, false), (12, false), (18, false)],
   [(4, false), (14, false), (16, false)],
   [(4, false), (14, false), (20, false)],
   [(4, false), (16, false), (18, false)],
   [(4, false), (18, false), (20, false)],
   [(4, true), (5, false), (7, false)],
   [(4, true), (5, false), (11, false)],
   [(4, true), (5, false), (15, false)],
   [(4, true), (5, false), (19, false)],
   [(4, true), (7, false), (9, false)],
   [(4, true), (7, false), (13, false)],
   [(4, true), (7, false), (17, false)],
   [(4, true), (9, false), (11, false)],
   [(4, true), (9, false), (15, false)],
   [(4, true), (9, false), (19, false)],
   [(4, true), (11, false), (13, false)],
   [(4, true), (11, false), (17, false)],
   [(4, true), (13, false), (15, false)],
   [(4, true), (13, false), (19, false)],
   [(4, true), (15, false), (17, false)],
   [(4, true), (17, false), (19, false)],
   [(4, true), (21, false)],
   [(6, false), (8, false), (21, false)],
   [(6, false), (12, false), (21, false)],
   [(6, false), (16, false), (21, false)],
   [(6, false), (20, false), (21, false)],
   [(8, false), (10, false), (21, false)],
   [(8, false), (14, false), (21, false)],
   [(8, false), (18, false), (21, false)],
   [(10, false), (12, false), (21, false)],
   [(10, false), (16, false), (21, false)],
   [(10, false), (20, false), (21, false)],
   [(12, false), (14, false), (21, false)],
   [(12, false), (18, false), (21, false)],
   [(14, false), (16, false), (21, false)],
   [(14, false), (20, false), (21, false)],
   [(16, false), (18, false), (21, false)],
   [(18, false), (20, false), (21, false)]]


/-- cleanB calcule le prédicat Clean de la cible. -/
private def cleanB (c : Clause) : Bool :=
  c.all fun l => !(c.contains (l.1, !l.2))

private theorem cleanB_true {c} (h : Clean c) : cleanB c = true := by
  apply List.all_eq_true.mpr
  intro l hl
  simpa using h l hl

private def pairOK (x : Nat) (a b : Clause) : Bool :=
  let c := kernelCanon ((a.filter (fun l => l.1 != x)) ++ (b.filter (fun l => l.1 != x)))
  if c.length ≤ 3 && cleanB c then table.contains c else true

private def pivotOK (x : Nat) : Bool :=
  let left := table.filter (fun a => a.contains (x,true))
  let right := table.filter (fun b => b.contains (x,false))
  left.all fun a => right.all fun b => pairOK x a b

set_option maxRecDepth 40000
set_option maxHeartbeats 0

theorem axioms_count : axioms.length = 33 := by decide
theorem table_count : table.length = 186 := by decide
theorem empty_not_mem : ([] : Clause) ∉ table := by decide

theorem table_nodup : table.Nodup := by decide
theorem axioms_nodup : axioms.Nodup := by
  have eqCanon : qcanon = kernelCanon := funext qcanon_eq_kernelCanon
  rw [axioms, eqCanon]
  decide

theorem table_profile :
    (table.filter (fun c => c.length == 2)).length = 1 ∧
    (table.filter (fun c => c.length == 3)).length = 185 := by decide

theorem variables :
    (axioms.flatMap (fun c => c.map Prod.fst)).eraseDups.mergeSort =
      (List.range 21).map (·+1) := by
  have eqCanon : qcanon = kernelCanon := funext qcanon_eq_kernelCanon
  rw [axioms, eqCanon]
  let names := ((makeAxioms kernelCanon).flatMap (fun c => c.map Prod.fst)).eraseDups
  change names.mergeSort _ = _
  apply List.Perm.eq_of_sorted (le := fun (x y : Nat) => x ≤ y)
  · intro _ _ _ _ h₁ h₂
    exact Nat.le_antisymm h₁ h₂
  · have := List.sorted_mergeSort (le := fun (x y : Nat) => decide (x ≤ y))
        (by simp; omega) (by simp; omega) names
    exact this.imp (fun h => of_decide_eq_true h)
  · decide
  · apply (List.mergeSort_perm _ _).trans
    decide

private theorem axioms_in_table :
    (axioms.all fun a => table.contains a) = true := by
  have eqCanon : qcanon = kernelCanon := funext qcanon_eq_kernelCanon
  rw [axioms, eqCanon]
  decide

theorem axiom_mem {c} (h : c ∈ axioms) : c ∈ table := by
  simpa using List.all_eq_true.mp axioms_in_table c h

private theorem bounds :
    (table.all fun a => a.all fun l => decide (l.1 < 22)) = true := by decide

private theorem name_bound {a : Clause} {l : Lit} (ha : a ∈ table) (hl : l ∈ a) :
    l.1 < 22 := by
  simpa using List.all_eq_true.mp (List.all_eq_true.mp bounds a ha) l hl

private theorem checked0 : pivotOK 0 = true := by decide
private theorem checked1 : pivotOK 1 = true := by decide
private theorem checked2 : pivotOK 2 = true := by decide
private theorem checked3 : pivotOK 3 = true := by decide
private theorem checked4 : pivotOK 4 = true := by decide
private theorem checked5 : pivotOK 5 = true := by decide
private theorem checked6 : pivotOK 6 = true := by decide
private theorem checked7 : pivotOK 7 = true := by decide
private theorem checked8 : pivotOK 8 = true := by decide
private theorem checked9 : pivotOK 9 = true := by decide
private theorem checked10 : pivotOK 10 = true := by decide
private theorem checked11 : pivotOK 11 = true := by decide
private theorem checked12 : pivotOK 12 = true := by decide
private theorem checked13 : pivotOK 13 = true := by decide
private theorem checked14 : pivotOK 14 = true := by decide
private theorem checked15 : pivotOK 15 = true := by decide
private theorem checked16 : pivotOK 16 = true := by decide
private theorem checked17 : pivotOK 17 = true := by decide
private theorem checked18 : pivotOK 18 = true := by decide
private theorem checked19 : pivotOK 19 = true := by decide
private theorem checked20 : pivotOK 20 = true := by decide
private theorem checked21 : pivotOK 21 = true := by decide

private theorem pivot_checked (x : Nat) (hx : x < 22) : pivotOK x = true := by
  have cases : x = 0 ∨ x = 1 ∨ x = 2 ∨ x = 3 ∨ x = 4 ∨ x = 5 ∨ x = 6 ∨ x = 7 ∨ x = 8 ∨ x = 9 ∨ x = 10 ∨ x = 11 ∨ x = 12 ∨ x = 13 ∨ x = 14 ∨ x = 15 ∨ x = 16 ∨ x = 17 ∨ x = 18 ∨ x = 19 ∨ x = 20 ∨ x = 21 := by omega
  rcases cases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact checked0
  · exact checked1
  · exact checked2
  · exact checked3
  · exact checked4
  · exact checked5
  · exact checked6
  · exact checked7
  · exact checked8
  · exact checked9
  · exact checked10
  · exact checked11
  · exact checked12
  · exact checked13
  · exact checked14
  · exact checked15
  · exact checked16
  · exact checked17
  · exact checked18
  · exact checked19
  · exact checked20
  · exact checked21

theorem closed {x : Nat} {a b c : Clause} (ha : a ∈ table) (hb : b ∈ table)
    (he : Exact x a b c) (hw : c.length ≤ 3) : c ∈ table := by
  rcases he with ⟨hp, hn, rfl, hc⟩
  have hx : x < 22 := name_bound ha hp
  have hpos : a ∈ table.filter (fun u => u.contains (x,true)) := by simp [ha, hp]
  have hneg : b ∈ table.filter (fun u => u.contains (x,false)) := by simp [hb, hn]
  have ok := List.all_eq_true.mp (List.all_eq_true.mp (pivot_checked x hx) a hpos) b hneg
  have eqr : result x a b = kernelCanon _ := qcanon_eq_kernelCanon _
  simpa only [pairOK, ← eqr, hw, decide_true, Bool.true_and, cleanB_true hc,
    if_true, List.contains_iff_mem] using ok

/-- Le cône de toute réfutation de G contient effectivement une quaternaire. -/
theorem needs_four {n tag par r} (ref : Refutes (fun c => c ∈ axioms) n tag par r) :
    ∃ i, i < n ∧ Reach par r i ∧ (tag i).length = 4 := by
  obtain ⟨hr, hempty, hv⟩ := ref
  apply Classical.byContradiction
  intro noFour
  have inv (i : Nat) : i < n → Reach par r i → tag i ∈ table := by
    induction i using Nat.strongRecOn with
    | ind i ih =>
      intro hi reach
      obtain ⟨_, _, hwidth, hstep⟩ := hv i hi
      have hw : (tag i).length ≤ 3 := by
        have ne : (tag i).length ≠ 4 := fun h => noFour ⟨i, hi, reach, h⟩
        omega
      cases ep : par i with
      | none =>
        rw [ep] at hstep
        exact axiom_mem hstep
      | some parents =>
        rcases parents with ⟨a,b,x⟩
        rw [ep] at hstep
        obtain ⟨hai, hbi, he⟩ := hstep
        have below : Reach par r a ∧ Reach par r b := by
          constructor
          · intro s sr cs
            exact (cs i a b x (reach s sr cs) ep).1
          · intro s sr cs
            exact (cs i a b x (reach s sr cs) ep).2
        exact closed (ih a hai (by omega) below.1) (ih b hbi (by omega) below.2) he hw
  have h := inv r hr (fun _ sr _ => sr)
  rw [hempty] at h
  exact empty_not_mem h

end Circle51.LocalG
