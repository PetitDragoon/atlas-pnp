import Restriction
import Built51

namespace Circle51

/-- Une suite déjà construite, avec toutes ses lignes licites et l'invariant
    des étiquettes quaternaires, y compris celles hors du cône final. -/
private structure PartialDag (F : Clause → Prop) (W : List Clause) where
  size : Nat
  tag : Nat → Clause
  par : Parents
  valid : Valid F size tag par
  wide : ∀ j, j < size → (tag j).length = 4 → tag j ∈ W

private def addTag (n : Nat) (tag : Nat → Clause) (c : Clause) (i : Nat) : Clause :=
  if i < n then tag i else c

private def addPar (n : Nat) (par : Parents) (p : Option (Nat × Nat × Nat)) (i : Nat) :=
  if i < n then par i else p

private abbrev Justified {F : Clause → Prop} {W : List Clause} (d : PartialDag F W)
    (c : Clause) (p : Option (Nat × Nat × Nat)) : Prop :=
  match p with
  | none => F c
  | some (a,b,x) => a < d.size ∧ b < d.size ∧ Exact x (d.tag a) (d.tag b) c

private def appendLine {F : Clause → Prop} {W : List Clause} (d : PartialDag F W)
    (c : Clause) (p : Option (Nat × Nat × Nat)) (can : c = qcanon c)
    (clean : Clean c) (width : c.length ≤ 4) (wide : c.length = 4 → c ∈ W)
    (legal : Justified d c p) : PartialDag F W where
  size := d.size+1
  tag := addTag d.size d.tag c
  par := addPar d.size d.par p
  valid := by
    intro i hi
    by_cases old : i < d.size
    · obtain ⟨can0,clean0,width0,rule⟩ := d.valid i old
      simpa only [addTag, addPar, if_pos old] using (show
        d.tag i = qcanon (d.tag i) ∧ Clean (d.tag i) ∧ (d.tag i).length ≤ 4 ∧
        (match d.par i with
        | none => F (d.tag i)
        | some (a,b,x) => a < i ∧ b < i ∧
          Exact x (addTag d.size d.tag c a) (addTag d.size d.tag c b) (d.tag i)) from by
          refine ⟨can0,clean0,width0,?_⟩
          cases h : d.par i with
          | none => simpa only [h] using rule
          | some parents =>
            obtain ⟨a,b,x⟩ := parents
            rw [h] at rule
            obtain ⟨ea,eb,step⟩ := rule
            exact ⟨ea,eb,by simpa [addTag, Nat.lt_trans ea old, Nat.lt_trans eb old] using step⟩)
    · have same : i = d.size := by omega
      subst i
      simp only [addTag, addPar, Nat.lt_irrefl, ↓reduceIte]
      refine ⟨can,clean,width,?_⟩
      cases p with
      | none => exact legal
      | some parents =>
        obtain ⟨a,b,x⟩ := parents
        obtain ⟨ea,eb,step⟩ := legal
        exact ⟨ea,eb,by simpa [ea,eb] using step⟩
  wide := by
    intro i hi
    by_cases old : i < d.size
    · simpa [addTag, old] using d.wide i old
    · simpa [addTag, old] using wide

private def Extension {F : Clause → Prop} {W : List Clause} (d e : PartialDag F W) : Prop :=
  d.size ≤ e.size ∧ ∀ i, i < d.size → e.tag i = d.tag i

private theorem append_extension {F : Clause → Prop} {W : List Clause} (d : PartialDag F W)
    (c : Clause) (p : Option (Nat × Nat × Nat)) (can : c = qcanon c)
    (clean : Clean c) (width : c.length ≤ 4) (wide : c.length = 4 → c ∈ W)
    (legal : Justified d c p) :
    Extension d (appendLine d c p can clean width wide legal) ∧
    ∃ j, j < (appendLine d c p can clean width wide legal).size ∧
      (appendLine d c p can clean width wide legal).tag j = c := by
  refine ⟨⟨Nat.le_succ _,fun i hi => ?_⟩,d.size,Nat.lt_succ_self _,?_⟩
  · exact if_pos hi
  · exact if_neg (Nat.lt_irrefl _)

private theorem extend_built {F : Clause → Prop} {W : List Clause} {c : Clause}
    (proof : Built F W c) (d : PartialDag F W) :
    ∃ e : PartialDag F W, Extension d e ∧ ∃ j, j < e.size ∧ e.tag j = c := by
  induction proof generalizing d with
  | ax hf can clean width wide =>
    exact ⟨_,append_extension d _ none can clean width wide hf⟩
  | @res a b c x _ _ step width wide left right =>
    obtain ⟨e,de,i,ie,hi⟩ := left d
    obtain ⟨f,ef,j,jf,hj⟩ := right e
    have pos : i < f.size := Nat.lt_of_lt_of_le ie ef.1
    have legal : Justified f c (some (i,j,x)) :=
      ⟨pos,jf,by simpa [ef.2 _ ie, hi, hj] using step⟩
    have can : c = qcanon c := by
      rw [step.2.2.1]
      exact (qcanon_idem _).symm
    obtain ⟨fg,line⟩ := append_extension f _ _ can step.2.2.2 width wide legal
    refine ⟨_,⟨Nat.le_trans de.1 (Nat.le_trans ef.1 fg.1),?_⟩,line⟩
    intro t ht
    have te : t < e.size := Nat.lt_of_lt_of_le ht de.1
    have tf : t < f.size := Nat.lt_of_lt_of_le te ef.1
    exact (fg.2 t tf).trans ((ef.2 t te).trans (de.2 t ht))

/-- Le dédoublonnage du coût permet de réémettre des sous-dérivations
    communes dans des préfixes disjoints sans payer deux fois leur étiquette. -/
theorem compile_built {F : Clause → Prop} {W : List Clause} (proof : Built F W []) :
    ∃ n tag par r, Refutes F n tag par r ∧ cost n tag par r ≤ W.length := by
  classical
  let emptyDag : PartialDag F W :=
    ⟨0,fun _ => [],fun _ => none,fun _ hi => False.elim (Nat.not_lt_zero _ hi),
      fun _ hi => False.elim (Nat.not_lt_zero _ hi)⟩
  obtain ⟨d,_,r,bound,empty⟩ := extend_built proof emptyDag
  refine ⟨d.size,d.tag,d.par,r,⟨bound,empty,d.valid⟩,?_⟩
  unfold cost
  apply subset_length51 (dedup_nodup _)
  intro c hc
  obtain ⟨j,hj,rfl⟩ := List.mem_map.mp ((dedup_mem ..).mp hc)
  obtain ⟨range,filter⟩ := List.mem_filter.mp hj
  simp only [Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at filter
  exact d.wide j (List.mem_range.mp range) filter.2

end Circle51

#print axioms Circle51.compile_built

namespace Circle51

def TrueClause (σ : Nat → Bool) (c : Clause) : Prop := ∃ l ∈ c, σ l.1 = l.2

def Satisfies (σ : Nat → Bool) (F : Clause → Prop) : Prop := ∀ c, F c → TrueClause σ c

private theorem truth_from_parent {σ : Nat → Bool} {s : Bool} {x : Nat} {c : Clause}
    (clean : Clean c) (pivot : (x,s) ∈ c) (falsePivot : σ x ≠ s) (truth : TrueClause σ c) :
    ∃ l ∈ c, σ l.1 = l.2 ∧ l.1 ≠ x := by
  obtain ⟨⟨v,b⟩,hl,value⟩ := truth
  change σ v = b at value
  refine ⟨_,hl,value,?_⟩
  intro eq
  change v = x at eq
  subst v
  cases s <;> cases b <;> first | exact falsePivot value | exact clean _ pivot hl

/-- Chaque ligne d'un DAG valide est vraie dans tout modèle de ses axiomes. -/
theorem valid_sound {n : Nat} {tag : Nat → Clause} {par : Parents} {F : Clause → Prop}
    {σ : Nat → Bool} (valid : Valid F n tag par) (model : Satisfies σ F)
    (i : Nat) (hi : i < n) : TrueClause σ (tag i) := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    obtain ⟨_,_,_,rule⟩ := valid i hi
    cases hp : par i with
    | none => exact model _ (by simpa [hp] using rule)
    | some parents =>
      obtain ⟨a,b,x⟩ := parents
      rw [hp] at rule
      obtain ⟨ea,eb,pos,neg,out,_⟩ := rule
      rw [out]
      cases eq : σ x with
      | false =>
        obtain ⟨l,h,v,hx⟩ := truth_from_parent (valid a (Nat.lt_trans ea hi)).2.1
          pos (by simp [eq]) (ih a ea (Nat.lt_trans ea hi))
        exact ⟨l,mem_result51.mpr ⟨Or.inl h,hx⟩,v⟩
      | true =>
        obtain ⟨l,h,v,hx⟩ := truth_from_parent (valid b (Nat.lt_trans eb hi)).2.1
          neg (by simp [eq]) (ih b eb (Nat.lt_trans eb hi))
        exact ⟨l,mem_result51.mpr ⟨Or.inr h,hx⟩,v⟩

theorem refutes_unsatisfiable {n r : Nat} {tag : Nat → Clause} {par : Parents} {F : Clause → Prop}
    (refutes : Refutes F n tag par r) : ¬ ∃ σ, Satisfies σ F := by
  obtain ⟨hr,empty,valid⟩ := refutes
  rintro ⟨σ,hσ⟩
  obtain ⟨l,hl,_⟩ := valid_sound valid hσ r hr
  simp [empty] at hl

theorem minimum_unsatisfiable {m : Nat} {F : Clause → Prop} (h : Minimum F m) :
    ¬ ∃ σ, Satisfies σ F := by
  obtain ⟨n,tag,par,r,ref,_⟩ := h.2
  exact refutes_unsatisfiable ref

end Circle51

#print axioms Circle51.refutes_unsatisfiable
#print axioms Circle51.minimum_unsatisfiable
