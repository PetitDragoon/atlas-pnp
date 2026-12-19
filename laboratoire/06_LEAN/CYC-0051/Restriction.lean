import Canon51

namespace Circle51

/-- Une affectation partielle garde libres les noms envoyés sur `none`. -/
abbrev PartialAssignment := Nat → Option Bool

def Survives (ρ : PartialAssignment) (c : Clause) : Prop :=
  ∀ l ∈ c, ρ l.1 ≠ some l.2

def residual (ρ : PartialAssignment) (c : Clause) : Clause :=
  c.filter fun l => (ρ l.1).isNone

/-- Fermeture par la résolution exacte de largeur au plus trois. -/
def ClosedThree (K : Clause → Prop) : Prop :=
  ∀ x a b c, K a → K b → Exact x a b c → c.length ≤ 3 → K c

theorem subset_length51 {α : Type} [BEq α] [LawfulBEq α] {a b : List α}
    (ha : a.Nodup) (h : a ⊆ b) : a.length ≤ b.length := by
  induction a generalizing b with
  | nil => simp
  | cons v tail ih =>
    obtain ⟨hv,ht⟩ := List.nodup_cons.mp ha
    have vb : v ∈ b := h List.mem_cons_self
    have inc : tail ⊆ b.erase v := by
      intro w hw
      have hne : w ≠ v := fun e => hv (e ▸ hw)
      exact (List.mem_erase_of_ne hne).mpr (h (List.mem_cons_of_mem _ hw))
    have hle := ih ht inc
    have hlen := List.length_erase_of_mem vb
    have hpos : 0 < b.length := List.length_pos_of_mem vb
    simp only [List.length_cons]
    omega

@[simp] theorem mem_residual51 {ρ : PartialAssignment} {l : Lit} {c : Clause} :
    l ∈ residual ρ c ↔ l ∈ c ∧ ρ l.1 = none := by
  simp [residual]

@[simp] theorem mem_result51 {x : Nat} {l : Lit} {a b : Clause} :
    l ∈ result x a b ↔ (l ∈ a ∨ l ∈ b) ∧ l.1 ≠ x := by
  simp only [result, mem_qcanon, List.mem_append, List.mem_filter, bne_iff_ne]
  grind

theorem reach_self51 (par : Parents) (r : Nat) : Reach par r r :=
  fun _ hr _ => hr

theorem reach_parents51 {par : Parents} {r i a b x : Nat}
    (hi : Reach par r i) (step : par i = some (a,b,x)) :
    Reach par r a ∧ Reach par r b := by
  constructor
  · intro s hs hstep
    exact (hstep i a b x (hi s hs hstep) step).1
  · intro s hs hstep
    exact (hstep i a b x (hi s hs hstep) step).2

private theorem eq_pivot51 {a : Clause} {x : Nat} {s : Bool} {l : Lit}
    (clean : Clean a) (hp : (x,s) ∈ a) (hl : l ∈ a) (hx : l.1 = x) :
    l = (x,s) := by
  obtain ⟨z,b⟩ := l
  change z = x at hx
  subst z
  cases s <;> cases b <;> first | rfl | exact False.elim (clean _ hp hl)

private theorem parent_survives51 {ρ : PartialAssignment} {a c : Clause} {x : Nat} {s : Bool}
    (clean : Clean a) (hp : (x,s) ∈ a) (keep : ∀ l ∈ a, l.1 ≠ x → l ∈ c)
    (alive : Survives ρ c) (falsePivot : ρ x ≠ some s) : Survives ρ a := by
  intro l hl
  by_cases hx : l.1 = x
  · rw [eq_pivot51 clean hp hl hx]
    exact falsePivot
  · exact alive l (keep l hl hx)

private theorem bypass51 {ρ : PartialAssignment} {a c u : Clause} {x : Nat} {s : Bool}
    (clean : Clean a) (hp : (x,s) ∈ a) (keep : ∀ l ∈ a, l.1 ≠ x → l ∈ c)
    (sub : u ⊆ residual ρ a) (missing : (x,s) ∉ u) : u ⊆ residual ρ c := by
  intro l hl
  obtain ⟨ha,free⟩ := mem_residual51.mp (sub hl)
  have hx : l.1 ≠ x := fun e => missing (eq_pivot51 clean hp ha e ▸ hl)
  exact mem_residual51.mpr ⟨keep l ha hx,free⟩

private theorem restricted_step51 {K : Clause → Prop} {ρ : PartialAssignment} {a b c : Clause}
    {x : Nat} (closed : ClosedThree K) (ha : Clean a) (hb : Clean b)
    (step : Exact x a b c) (alive : Survives ρ c) (small : (residual ρ c).length ≤ 3)
    (left : Survives ρ a → ∃ u, K u ∧ u ⊆ residual ρ a)
    (right : Survives ρ b → ∃ v, K v ∧ v ⊆ residual ρ b) :
    ∃ w, K w ∧ w ⊆ residual ρ c := by
  obtain ⟨pos,neg,rfl,clean⟩ := step
  have keepL : ∀ l ∈ a, l.1 ≠ x → l ∈ result x a b :=
    fun _ h hx => mem_result51.mpr ⟨Or.inl h,hx⟩
  have keepR : ∀ l ∈ b, l.1 ≠ x → l ∈ result x a b :=
    fun _ h hx => mem_result51.mpr ⟨Or.inr h,hx⟩
  cases eqx : ρ x with
  | some val =>
    cases val with
    | false =>
      obtain ⟨u,ku,sub⟩ := left (parent_survives51 ha pos keepL alive (by simp [eqx]))
      have miss : (x,true) ∉ u := fun h => by
        have := (mem_residual51.mp (sub h)).2
        simp [eqx] at this
      exact ⟨u,ku,bypass51 ha pos keepL sub miss⟩
    | true =>
      obtain ⟨v,kv,sub⟩ := right (parent_survives51 hb neg keepR alive (by simp [eqx]))
      have miss : (x,false) ∉ v := fun h => by
        have := (mem_residual51.mp (sub h)).2
        simp [eqx] at this
      exact ⟨v,kv,bypass51 hb neg keepR sub miss⟩
  | none =>
    obtain ⟨u,ku,su⟩ := left (parent_survives51 ha pos keepL alive (by simp [eqx]))
    obtain ⟨v,kv,sv⟩ := right (parent_survives51 hb neg keepR alive (by simp [eqx]))
    by_cases hu : (x,true) ∈ u
    · by_cases hv : (x,false) ∈ v
      · have sub : result x u v ⊆ residual ρ (result x a b) := by
          intro l h
          obtain ⟨hmem,hx⟩ := mem_result51.mp h
          rcases hmem with h | h
          · obtain ⟨mem,free⟩ := mem_residual51.mp (su h)
            exact mem_residual51.mpr ⟨keepL l mem hx,free⟩
          · obtain ⟨mem,free⟩ := mem_residual51.mp (sv h)
            exact mem_residual51.mpr ⟨keepR l mem hx,free⟩
        have clean' : Clean (result x u v) := by
          intro l hl opp
          exact clean l (mem_residual51.mp (sub hl)).1 (mem_residual51.mp (sub opp)).1
        have nodup : (result x u v).Nodup := qcanon_nodup _
        have bound := Nat.le_trans (subset_length51 nodup sub) small
        exact ⟨_,closed x u v _ ku kv ⟨hu,hv,rfl,clean'⟩ bound,sub⟩
      · exact ⟨v,kv,bypass51 hb neg keepR sv hv⟩
    · exact ⟨u,ku,bypass51 ha pos keepL su hu⟩

/-- Pour tout nœud ancestral survivant, une sous-clause de sa restriction
    appartient à la fermeture choisie. La petite largeur n'est requise que
    sur les restrictions survivantes des ancêtres de la racine désignée. -/
theorem restrict_ancestor {F K : Clause → Prop} {ρ : PartialAssignment}
    {n r : Nat} {tag : Nat → Clause} {par : Parents}
    (valid : Valid F n tag par) (closed : ClosedThree K)
    (base : ∀ c, F c → Survives ρ c → (residual ρ c).length ≤ 3 → K (residual ρ c))
    (small : ∀ i, i < n → Reach par r i → Survives ρ (tag i) → (residual ρ (tag i)).length ≤ 3)
    (i : Nat) (limit : i < n) (reach : Reach par r i) (alive : Survives ρ (tag i)) :
    ∃ u, K u ∧ u ⊆ residual ρ (tag i) := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    obtain ⟨_,_,_,just⟩ := valid i limit
    cases hp : par i with
    | none =>
      rw [hp] at just
      exact ⟨_,base _ just alive (small i limit reach alive),fun _ h => h⟩
    | some parents =>
      obtain ⟨a,b,x⟩ := parents
      rw [hp] at just
      obtain ⟨earlierA,earlierB,step⟩ := just
      obtain ⟨ra,rb⟩ := reach_parents51 reach hp
      have an := Nat.lt_trans earlierA limit
      have bn := Nat.lt_trans earlierB limit
      exact restricted_step51 closed (valid a an).2.1 (valid b bn).2.1 step alive
        (small i limit reach alive) (ih a earlierA an ra) (ih b earlierB bn rb)

/-- Arbres de dérivation exacts, dont tous les nœuds ont largeur au plus trois. -/
inductive DerivedThree (A : Clause → Prop) : Clause → Prop
  | input (c : Clause) (axiomClause : A c) (small : c.length ≤ 3) : DerivedThree A c
  | resolve {x : Nat} {a b c : Clause} :
      DerivedThree A a → DerivedThree A b → Exact x a b c → c.length ≤ 3 → DerivedThree A c

theorem derivedThree_closed (A : Clause → Prop) : ClosedThree (DerivedThree A) :=
  fun _ _ _ _ => DerivedThree.resolve

/-- Le résidu de tout ancêtre survivant a une sous-clause dérivable sans
    affaiblissement. Les entrées sont les axiomes restreints survivants. -/
theorem restricted_derivation {F : Clause → Prop} {ρ : PartialAssignment}
    {n r : Nat} {tag : Nat → Clause} {par : Parents}
    (valid : Valid F n tag par)
    (small : ∀ i, i < n → Reach par r i → Survives ρ (tag i) → (residual ρ (tag i)).length ≤ 3)
    (i : Nat) (limit : i < n) (reach : Reach par r i) (alive : Survives ρ (tag i)) :
    ∃ u, DerivedThree (fun d => ∃ c, F c ∧ Survives ρ c ∧ d = residual ρ c) u ∧
      u ⊆ residual ρ (tag i) := by
  let A : Clause → Prop := fun d => ∃ c, F c ∧ Survives ρ c ∧ d = residual ρ c
  exact restrict_ancestor valid (derivedThree_closed A)
    (fun c hf alive width => DerivedThree.input _ ⟨c,hf,alive,rfl⟩ width)
    small i limit reach alive

/-- Une famille close qui contient les axiomes survivants et exclut [],
    force un ancêtre survivant dont les quatre littéraux ont des noms libres. -/
theorem free_quaternary {F K : Clause → Prop} {ρ : PartialAssignment}
    {n r : Nat} {tag : Nat → Clause} {par : Parents}
    (refutes : Refutes F n tag par r) (closed : ClosedThree K) (noEmpty : ¬K [])
    (base : ∀ c, F c → Survives ρ c → K (residual ρ c)) :
    ∃ i, i < n ∧ Reach par r i ∧ (tag i).length = 4 ∧ ∀ l ∈ tag i, ρ l.1 = none := by
  classical
  obtain ⟨rootBound,empty,valid⟩ := refutes
  apply Classical.byContradiction
  intro noWitness
  have small : ∀ i, i < n → Reach par r i → Survives ρ (tag i) →
      (residual ρ (tag i)).length ≤ 3 := by
    intro i hi hr _
    apply Classical.byContradiction
    intro big
    have sub : (residual ρ (tag i)).Sublist (tag i) := List.filter_sublist
    have upper := (valid i hi).2.2.1
    have lower := sub.length_le
    have len : (tag i).length = 4 := by omega
    have same : residual ρ (tag i) = tag i := sub.eq_of_length_le (by omega)
    exact noWitness ⟨i,hi,hr,len,fun l hl => (mem_residual51.mp (same ▸ hl)).2⟩
  have rootAlive : Survives ρ (tag r) := by simp [empty, Survives]
  obtain ⟨u,hu,hsub⟩ := restrict_ancestor valid closed (fun c hf ha _ => base c hf ha) small r rootBound
    (reach_self51 par r) rootAlive
  have eq : u = [] := by simpa [empty, residual] using hsub
  exact noEmpty (eq ▸ hu)

end Circle51

#print axioms Circle51.restrict_ancestor
#print axioms Circle51.restricted_derivation
#print axioms Circle51.free_quaternary

namespace Circle51

/-- Les lignes de largeur quatre dont le cône rencontre l'indice portent
    toujours une étiquette présente dans la liste comptée par `cost`. -/
private noncomputable def costLabels (n : Nat) (tag : Nat → Clause) (par : Parents) (r : Nat) :
    List Clause := by
  classical
  exact (((List.range n).filter (fun i => decide (Reach par r i) && (tag i).length == 4)).map tag).eraseDups

private theorem mem_costLabels {n i r : Nat} {tag : Nat → Clause} {par : Parents}
    (bound : i < n) (reach : Reach par r i) (width : (tag i).length = 4) :
    tag i ∈ costLabels n tag par r := by
  classical
  apply (dedup_mem ..).mpr
  apply List.mem_map.mpr
  exact ⟨i, by simpa [reach,width] using bound,rfl⟩

/-- Si chaque exigence possède un ancêtre de largeur quatre, et qu'une
    étiquette ne sert jamais deux exigences différentes, le coût couvre
    leur nombre. Les parents et les étiquettes répétées sont admis. -/
theorem count_requirements {m n r : Nat} {tag : Nat → Clause} {par : Parents}
    {P : Fin m → Clause → Prop}
    (witness : ∀ j, ∃ i, i < n ∧ Reach par r i ∧ (tag i).length = 4 ∧ P j (tag i))
    (exclusive : ∀ j k c, P j c → P k c → j = k) :
    m ≤ cost n tag par r := by
  classical
  let pick := fun j => Classical.choose (witness j)
  let labels := fun j => tag (pick j)
  have info := fun (j : Fin m) => Classical.choose_spec (witness j)
  have inj : ∀ j k, labels j = labels k → j = k := by
    intro j k eq
    exact exclusive j k (labels k) (eq ▸ (info j).2.2.2) (info k).2.2.2
  have nodup : (List.ofFn labels).Nodup := by
    apply List.pairwise_iff_getElem.mpr
    intro i j _ _ lt eq
    simp only [List.getElem_ofFn] at eq
    have same : i = j := congrArg Fin.val (inj _ _ eq)
    exact (Nat.ne_of_lt lt) same
  have inc : List.ofFn labels ⊆ costLabels n tag par r := by
    intro c hc
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hc
    exact mem_costLabels (i := pick j) (info j).1 (info j).2.1 (info j).2.2.1
  simpa only [List.length_ofFn] using subset_length51 nodup inc

/-- Une restriction par exigence et des supports qui séparent les
    quaternaires entraînent ensemble le minorant, pour tout DAG. -/
theorem cost_of_restrictions {m n r : Nat} {tag : Nat → Clause} {par : Parents}
    {F : Clause → Prop} (refs : Refutes F n tag par r)
    (ρ : Fin m → PartialAssignment) (K : Fin m → Clause → Prop)
    (closed : ∀ j, ClosedThree (K j)) (noEmpty : ∀ j, ¬K j [])
    (base : ∀ j c, F c → Survives (ρ j) c → K j (residual (ρ j) c))
    (separate : ∀ j k c, c.Nodup → Clean c → c.length = 4 →
      (∀ l ∈ c, ρ j l.1 = none) → (∀ l ∈ c, ρ k l.1 = none) → j = k) :
    m ≤ cost n tag par r := by
  let P : Fin m → Clause → Prop := fun j c => c.Nodup ∧ Clean c ∧ c.length = 4 ∧ ∀ l ∈ c, ρ j l.1 = none
  apply count_requirements (P := P)
  · intro j
    obtain ⟨i,hi,reach,width,free⟩ := free_quaternary refs (closed j) (noEmpty j) (base j)
    obtain ⟨canon,clean,_⟩ := refs.2.2 i hi
    have nd : (tag i).Nodup := canon ▸ qcanon_nodup (tag i)
    exact ⟨i,hi,reach,width,nd,clean,width,free⟩
  · intro j k c hj hk
    exact separate j k c hj.1 hj.2.1 hj.2.2.1 hj.2.2.2 hk.2.2.2

end Circle51

#print axioms Circle51.count_requirements
#print axioms Circle51.cost_of_restrictions

namespace Circle51

/-- Deux supports dont l'intersection contient au plus le nom `w` ne
    peuvent accueillir une même clause normalisée de largeur quatre. -/
theorem separate_one_name {m : Nat} (ρ : Fin m → PartialAssignment) (w : Nat)
    (overlap : ∀ j k, j ≠ k → ∀ v, ρ j v = none → ρ k v = none → v = w)
    (j k : Fin m) (c : Clause) (nd : c.Nodup) (_ : Clean c) (wide : c.length = 4)
    (hj : ∀ l ∈ c, ρ j l.1 = none) (hk : ∀ l ∈ c, ρ k l.1 = none) : j = k := by
  apply Classical.byContradiction
  intro diff
  have inc : c ⊆ [(w,false),(w,true)] := by
    rintro ⟨v,s⟩ hl
    have eq := overlap j k diff v (hj _ hl) (hk _ hl)
    subst v
    cases s <;> simp
  have bound := subset_length51 nd inc
  simp [wide] at bound

end Circle51
