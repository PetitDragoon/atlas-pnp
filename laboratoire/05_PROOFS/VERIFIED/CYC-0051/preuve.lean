import Std

/- Module Base51 -/
section

namespace Circle51

abbrev Lit : Type :=
  Nat × Bool

abbrev Clause : Type :=
  List Lit

abbrev Parents : Type :=
  Nat → Option (Nat × Nat × Nat)

def qcanon : Clause → Clause :=
  fun c => (c.mergeSort (fun a b => decide (2*a.1+a.2.toNat ≤ 2*b.1+b.2.toNat))).eraseDups

def Clean : Clause → Prop :=
  fun c => ∀ l ∈ c, (l.1, !l.2) ∉ c

def result : Nat → Clause → Clause → Clause :=
  fun x a b => qcanon ((a.filter (fun l => l.1 != x)) ++ (b.filter (fun l => l.1 != x)))

def Exact : Nat → Clause → Clause → Clause → Prop :=
  fun x a b c => (x,true) ∈ a ∧ (x,false) ∈ b ∧ c = result x a b ∧ Clean c

def Reach : Parents → Nat → Nat → Prop :=
  fun par root j => ∀ s : Nat → Prop, s root → (∀ i a b x, s i → par i = some (a,b,x) → s a ∧ s b) → s j

def Valid : (Clause → Prop) → Nat → (Nat → Clause) → Parents → Prop :=
  fun f n tag par => ∀ i, i < n → tag i = qcanon (tag i) ∧ Clean (tag i) ∧ (tag i).length ≤ 4 ∧ (match par i with | none => f (tag i) | some (a,b,x) => a < i ∧ b < i ∧ Exact x (tag a) (tag b) (tag i))

def Refutes : (Clause → Prop) → Nat → (Nat → Clause) → Parents → Nat → Prop :=
  fun f n tag par r => r < n ∧ tag r = [] ∧ Valid f n tag par

noncomputable def cost : Nat → (Nat → Clause) → Parents → Nat → Nat :=
  fun n tag par r => (((List.range n).filter (fun i => @decide (Reach par r i) (Classical.propDecidable _) && (tag i).length == 4)).map tag).eraseDups.length

def Minimum : (Clause → Prop) → Nat → Prop :=
  fun f m => (∀ n tag par r, Refutes f n tag par r → m ≤ cost n tag par r) ∧ (∃ n tag par r, Refutes f n tag par r ∧ cost n tag par r = m)

def axis : Nat → Nat → Nat :=
  fun b j => 8*(4*b+j)+1

def pivot : Bool → Nat → Nat → Nat :=
  fun neutral b s => if neutral && s == 10 then 3 else 8*(16*b+s)+2

def signAt : Nat → Nat → Bool :=
  fun s bit => !(s.testBit bit)

def cells : Bool → Nat → List Clause :=
  fun neutral b => ((List.range 16).drop 1).flatMap fun s => let w := pivot neutral b s; [qcanon [(axis b 0,signAt s 3),(axis b 1,signAt s 2),(w,true)], qcanon [(axis b 2,signAt s 1),(axis b 3,signAt s 0),(w,false)]]

def edgeLits : Nat → Nat → Lit × Lit :=
  fun k i => let e := i/2; let direct := i%2 == 0; let closing := e+1 == k; ((8*e, closing == direct), (8*((e+1)%k), direct))

def guards : Nat → Nat → Nat → List Clause :=
  fun k b i => let z := 8*i+4; let y := 8*i+5; let t := 8*i+6; let d := edgeLits k i; [qcanon [(axis b 0,true),(axis b 1,true),(z,true)],qcanon [(axis b 2,true),(y,true),(z,false)],qcanon [(y,false),(axis b 3,true),(t,true)],qcanon [d.1,d.2,(t,false)]]

def shared : (k g : Nat) → (Fin (2*k) → Fin g) → Clause → Prop :=
  fun k g h c => (∃ b : Fin g, c ∈ cells false b.val) ∨ (∃ i : Fin (2*k), c ∈ guards k (h i).val i.val)

def neutral : Nat → Clause → Prop :=
  fun k c => ∃ i : Fin (2*k), c ∈ cells true i.val ∨ c ∈ guards k i.val i.val

def Goal : Prop :=
  (∀ (k g : Nat), 3 ≤ k → ∀ h : Fin (2*k) → Fin g, (∀ b, ∃ i, h i = b) → Minimum (shared k g h) g) ∧ (∀ k : Nat, 3 ≤ k → Minimum (neutral k) (2*k))

end Circle51

end

/- Module Selectors51 -/
section

namespace Circle51

/-- Coupure orientée. En dehors de la fermeture, l'état change après la coupure. -/
def selectorValue (k target j : Nat) : Bool :=
  if target / 2 + 1 < k ∧ j ≤ target / 2 then target % 2 == 0 else !(target % 2 == 0)

theorem isolatedObligation {k t i : Nat} (_hk : 3 ≤ k) (ht : t < 2*k) (hi : i < 2*k) :
    ((selectorValue k t (i/2) == (edgeLits k i).1.2) ||
     (selectorValue k t ((i/2+1)%k) == (edgeLits k i).2.2)) = decide (i ≠ t) := by
  unfold selectorValue edgeLits
  have ei : i/2 < k := by omega
  have et : t/2 < k := by omega
  by_cases last : i/2+1 = k
  · rw [last, Nat.mod_self]
    split <;> split <;> by_cases a : i%2 = 0 <;> by_cases b : t%2 = 0 <;>
      simp_all <;> omega
  · have sm : i/2+1 < k := by omega
    rw [Nat.mod_eq_of_lt sm]
    have ne : (i/2+1 == k) = false := beq_eq_false_iff_ne.mpr last
    simp only [ne]
    split <;> split <;> by_cases a : i%2 = 0 <;> by_cases b : t%2 = 0 <;>
      simp_all <;> omega

end Circle51

end

/- Module Names51 -/
section

namespace Circle51

def isolator (neu : Bool) (k b i x : Nat) : Option Bool :=
  match x%8 with
  | 0 => some (selectorValue k i (x/8))
  | 1 => if (x/8)/4 = b then none else some false
  | 2 => if (x/8)/16 = b then none else some (x/8%16/4 == 0)
  | 3 => if neu && x == 3 then none else some false
  | 4 | 5 => if x/8 = i then none else some true
  | 6 => some (x/8 != i)
  | _ => some false

def localName (neu : Bool) (b i x : Nat) : Nat :=
  if 1 ≤ x ∧ x ≤ 4 then axis b (x-1)
  else if x = 5 then 8*i+4
  else if 6 ≤ x ∧ x ≤ 20 then pivot neu b (x-5)
  else if x = 21 then 8*i+5
  else 8*x+7

theorem localName_inj (neu : Bool) (b i u v : Nat) :
    localName neu b i u = localName neu b i v → u = v := by
  unfold localName axis pivot
  split <;> repeat' first | split
  all_goals simp_all <;> omega

@[simp] theorem iso_axis (neu : Bool) (k b i t a : Nat) (h : a < 4) :
    isolator neu k b i (axis t a) = if t = b then none else some false := by
  have hm : axis t a % 8 = 1 := by unfold axis; omega
  have hd : axis t a / 8 / 4 = t := by unfold axis; omega
  simp [isolator, hm, hd]

@[simp] theorem iso_selector (neu : Bool) (k b i j : Nat) :
    isolator neu k b i (8*j) = some (selectorValue k i j) := by
  simp [isolator, Nat.mul_comm 8]

@[simp] theorem iso_z (neu : Bool) (k b i j : Nat) :
    isolator neu k b i (8*j+4) = if j=i then none else some true := by
  have hm : (8*j+4)%8 = 4 := by omega
  have hd : (8*j+4)/8 = j := by omega
  simp [isolator, hm, hd]

@[simp] theorem iso_y (neu : Bool) (k b i j : Nat) :
    isolator neu k b i (8*j+5) = if j=i then none else some true := by
  have hm : (8*j+5)%8 = 5 := by omega
  have hd : (8*j+5)/8 = j := by omega
  simp [isolator, hm, hd]

@[simp] theorem iso_t (neu : Bool) (k b i j : Nat) :
    isolator neu k b i (8*j+6) = some (j != i) := by
  have hm : (8*j+6)%8 = 6 := by omega
  have hd : (8*j+6)/8 = j := by omega
  simp [isolator, hm, hd]

@[simp] theorem iso_pivot (neu : Bool) (k b i t s : Nat) (h : s < 16) :
    isolator neu k b i (pivot neu t s) =
    if (neu && s == 10) || t == b then none else some (s / 4 == 0) := by
  unfold pivot
  split
  · rename_i cond
    simp_all [isolator]
  · rename_i cond
    have hmod : (8*(16*t+s)+2)%8 = 2 := by omega
    have hdiv : (8*(16*t+s)+2)/8 = 16*t+s := by omega
    have hd : (16*t+s)/16 = t := by omega
    have hm : (16*t+s)%16 = s := by omega
    simp [isolator, hmod, hdiv, hd, hm, cond]

end Circle51

end

/- Module Canon51 -/
section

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

end

/- Module Rename51 -/
section

namespace Circle51

def renameLit (f : Nat → Nat) (l : Lit) : Lit := (f l.1, l.2)
def rename (f : Nat → Nat) (c : Clause) : Clause := qcanon (c.map (renameLit f))

@[simp] theorem mem_rename {f : Nat → Nat} {c : Clause} {v : Lit} :
    v ∈ rename f c ↔ ∃ l ∈ c, renameLit f l = v := by
  simp [rename]

theorem rename_result {f : Nat → Nat} (inj : ∀ a b, f a = f b → a = b)
    (x : Nat) (a b : Clause) :
    rename f (result x a b) = result (f x) (rename f a) (rename f b) := by
  apply qcanon_ext
  intro l
  simp only [List.mem_map, result, mem_qcanon, List.mem_append, List.mem_filter,
    bne_iff_ne, mem_rename]
  constructor
  · rintro ⟨v, hm, rfl⟩
    rcases hm with ⟨ha,ne⟩ | ⟨hb,ne⟩
    · exact Or.inl ⟨⟨v,ha,rfl⟩, fun eq => ne (inj _ _ eq)⟩
    · exact Or.inr ⟨⟨v,hb,rfl⟩, fun eq => ne (inj _ _ eq)⟩
  · rintro (⟨⟨v,hv,rfl⟩,ne⟩ | ⟨⟨v,hv,rfl⟩,ne⟩)
    · exact ⟨v,Or.inl ⟨hv, fun eq => ne (congrArg f eq)⟩,rfl⟩
    · exact ⟨v,Or.inr ⟨hv, fun eq => ne (congrArg f eq)⟩,rfl⟩

theorem rename_exact {f : Nat → Nat} (inj : ∀ a b, f a = f b → a = b)
    {x : Nat} {a b c : Clause} (h : Exact x a b c) :
    Exact (f x) (rename f a) (rename f b) (rename f c) := by
  rcases h with ⟨hp,hn,rfl,clean⟩
  refine ⟨mem_rename.mpr ⟨_,hp,rfl⟩,mem_rename.mpr ⟨_,hn,rfl⟩,rename_result inj x a b,?_⟩
  rintro l hl hv
  rcases mem_rename.mp hl with ⟨u,hu,rfl⟩
  rcases mem_rename.mp hv with ⟨v,hv,eq⟩
  have key := inj _ _ (congrArg Prod.fst eq)
  have val : v.2 = !u.2 := congrArg Prod.snd eq
  have ve : v = (u.1,!u.2) := Prod.ext key val
  exact clean u hu (ve ▸ hv)

theorem dedup_eq_of_nodup {α : Type} [BEq α] [LawfulBEq α] {l : List α}
    (h : l.Nodup) : l.eraseDups = l := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    obtain ⟨na,nd⟩ := List.nodup_cons.mp h
    rw [List.eraseDups_cons, (List.filter_eq_self (p := fun b => !(b == a))).mpr (by
      intro b hb
      have : b ≠ a := fun e => na (e ▸ hb)
      simp [this]), ih nd]

theorem qcanon_length_of_nodup {c : Clause} (hc : c.Nodup) : (qcanon c).length = c.length := by
  unfold qcanon
  rw [dedup_eq_of_nodup ((List.mergeSort_perm c _).nodup_iff.mpr hc), List.length_mergeSort]

theorem rename_length {f : Nat → Nat} (inj : ∀ a b, f a = f b → a = b)
    {c : Clause} (hc : c.Nodup) : (rename f c).length = c.length := by
  unfold rename
  rw [qcanon_length_of_nodup, List.length_map]
  exact hc.map (renameLit f) (fun a b h eq =>
    h (Prod.ext (inj _ _ (congrArg Prod.fst eq)) (@congrArg Lit Bool (renameLit f a) (renameLit f b) Prod.snd eq)))

theorem rename_reflect_step {f : Nat → Nat} (inj : ∀ a b, f a = f b → a = b)
    {v : Nat} {a b c : Clause} (step : Exact v (rename f a) (rename f b) c) :
    ∃ x, Exact x a b (result x a b) ∧ c = rename f (result x a b) := by
  obtain ⟨hp,hn,hc,safe⟩ := step
  obtain ⟨⟨x,s⟩,px,ex⟩ := mem_rename.mp hp
  obtain ⟨⟨y,t⟩,py,ey⟩ := mem_rename.mp hn
  simp only [renameLit, Prod.mk.injEq] at ex ey
  obtain ⟨ex,rfl⟩ := ex
  obtain ⟨ey,rfl⟩ := ey
  have xy := inj _ _ (ey.trans ex.symm)
  subst y
  subst v
  rw [← rename_result inj] at hc
  subst c
  refine ⟨x, ⟨px,py,rfl,?_⟩,rfl⟩
  rintro l hl opp
  apply safe (renameLit f l) (mem_rename.mpr ⟨l,hl,rfl⟩)
  exact mem_rename.mpr ⟨_,opp,rfl⟩

theorem renamed_closed {f : Nat → Nat} (inj : ∀ a b, f a = f b → a = b)
    {K : Clause → Prop}
    (closed : ∀ {x a b c}, K a → K b → Exact x a b c → c.length ≤ 3 → K c)
    {v a b c} (ha : ∃ a0, K a0 ∧ a = rename f a0) (hb : ∃ b0, K b0 ∧ b = rename f b0)
    (step : Exact v a b c) (small : c.length ≤ 3) : ∃ c0, K c0 ∧ c = rename f c0 := by
  obtain ⟨a0,ka,rfl⟩ := ha
  obtain ⟨b0,kb,rfl⟩ := hb
  obtain ⟨x,exact0,rfl⟩ := rename_reflect_step inj step
  have nd : (result x a0 b0).Nodup := qcanon_nodup _
  rw [rename_length inj nd] at small
  exact ⟨_,closed ka kb exact0 small,rfl⟩

end Circle51

end

/- Module Calcul51 -/
section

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

end

/- Module Obstruction -/
section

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

end

/- Module Restriction -/
section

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

end

/- Module Cells51 -/
section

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

end

/- Module Isolation51 -/
section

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

end

/- Module Separate51 -/
section

namespace Circle51

/-- Les variables que deux restrictions peuvent garder en commun le sont
    dans ces quatre classes arithmétiques, disjointes par leur résidu. -/
private def Scope (b i v : Nat) : Prop :=
  v = 3 ∨
  (v % 8 = 1 ∧ v / 8 / 4 = b) ∨
  (v % 8 = 2 ∧ v / 8 / 16 = b) ∨
  ((v % 8 = 4 ∨ v % 8 = 5) ∧ v / 8 = i)

private theorem scope_intersection {b c i j v : Nat} (bc : b ≠ c) (ij : i ≠ j)
    (left : Scope b i v) (right : Scope c j v) : v = 3 := by
  unfold Scope at left right
  omega

private theorem scope_of_free {b i v k : Nat} {neu : Bool}
    (free : isolator neu k b i v = none) : Scope b i v := by
  unfold isolator at free
  unfold Scope
  have lt : v % 8 < 8 := Nat.mod_lt _ (by decide)
  have ranges : v % 8 = 0 ∨ v % 8 = 1 ∨ v % 8 = 2 ∨ v % 8 = 3 ∨
      v % 8 = 4 ∨ v % 8 = 5 ∨ v % 8 = 6 ∨ v % 8 = 7 := by omega
  rcases ranges with e | e | e | e | e | e | e | e <;> simp [e] at free ⊢ <;> grind

/-- Deux cœurs différents et deux gardes différentes ont au plus le pivot 3
    libre en commun. Cette formulation couvre aussi les cœurs sans pivot neutre. -/
theorem isolator_intersection {b c i j v k : Nat} {neutral : Bool}
    (bc : b ≠ c) (ij : i ≠ j)
    (left : isolator neutral k b i v = none) (right : isolator neutral k c j v = none) : v = 3 :=
  scope_intersection bc ij (scope_of_free left) (scope_of_free right)

/-- Choisir une obligation dans chaque classe de la surjection et compter
    les étiquettes distinctes de son cône de réfutation. -/
theorem shared_lower_of_local {k g : Nat} (h : Fin (2*k) → Fin g)
    (onto : ∀ b, ∃ i, h i = b) (K : Fin (2*k) → Clause → Prop)
    (closed : ∀ i, ClosedThree (K i)) (noEmpty : ∀ i, ¬K i [])
    (base : ∀ i c, shared k g h c → Survives (isolator false k (h i).val i.val) c →
      K i (residual (isolator false k (h i).val i.val) c)) :
    ∀ n tag par r, Refutes (shared k g h) n tag par r → g ≤ cost n tag par r := by
  classical
  let rep := fun b => Classical.choose (onto b)
  have rightInv : ∀ b, h (rep b) = b := fun b => Classical.choose_spec (onto b)
  let ρ := fun b => isolator false k (h (rep b)).val (rep b).val
  intro n tag par r refs
  apply cost_of_restrictions refs ρ (fun b => K (rep b))
    (fun b => closed (rep b)) (fun b => noEmpty (rep b)) (fun b => base (rep b))
  apply separate_one_name ρ 3
  intro b c diff v hb hc
  have bc : (h (rep b)).val ≠ (h (rep c)).val := by
    simpa [rightInv] using (fun e => diff (Fin.ext e) : b.val ≠ c.val)
  have ij : (rep b).val ≠ (rep c).val := fun e => bc (congrArg Fin.val (congrArg h (Fin.ext e)))
  exact isolator_intersection bc ij hb hc

/-- Avec axes privés, chaque obligation doit posséder son propre témoin. -/
theorem neutral_lower_of_local (k : Nat) (K : Fin (2*k) → Clause → Prop)
    (closed : ∀ i, ClosedThree (K i)) (noEmpty : ∀ i, ¬K i [])
    (base : ∀ i c, neutral k c → Survives (isolator true k i.val i.val) c →
      K i (residual (isolator true k i.val i.val) c)) :
    ∀ n tag par r, Refutes (neutral k) n tag par r → 2*k ≤ cost n tag par r := by
  intro n tag par r refs
  let ρ := fun i : Fin (2*k) => isolator true k i.val i.val
  apply cost_of_restrictions refs ρ K closed noEmpty base
  apply separate_one_name ρ 3
  intro i j diff v hi hj
  have ne : i.val ≠ j.val := fun e => diff (Fin.ext e)
  exact isolator_intersection ne ne hi hj

end Circle51

#print axioms Circle51.shared_lower_of_local
#print axioms Circle51.neutral_lower_of_local

end

/- Module Lower51 -/
section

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

end

/- Module Built51 -/
section

namespace Circle51

/-- Dérivation dont les étiquettes de largeur quatre sont autorisées par W. -/
inductive Built (F : Clause → Prop) (W : List Clause) : Clause → Prop
  | ax {c} (hF : F c) (can : c = qcanon c) (clean : Clean c)
      (width : c.length ≤ 4) (wide : c.length = 4 → c ∈ W) : Built F W c
  | res {a b c x} (ha : Built F W a) (hb : Built F W b) (h : Exact x a b c)
      (width : c.length ≤ 4) (wide : c.length = 4 → c ∈ W) : Built F W c

end Circle51

end

/- Module Compile51 -/
section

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

end

/- Module Construction -/
section

namespace Circle51.Construction

set_option maxRecDepth 16000
set_option maxHeartbeats 8000000

/-- Variables locales : 0 à 3 sont les axes ; 4+s est le pivot de la signature s. -/
def rawCells : List Clause :=
  ((List.range 16).drop 1).flatMap fun s =>
    [[(0,signAt s 3),(1,signAt s 2),(4+s,true)],
     [(2,signAt s 1),(3,signAt s 0),(4+s,false)]]

/-- Trente axiomes, puis quarante résolutions (parent positif, parent négatif, pivot). -/
def coreRows : Array (Clause × Option (Nat × Nat × Nat)) :=
  #[
    ([(0, true), (1, true), (5, true)], none),
    ([(2, true), (3, false), (5, false)], none),
    ([(0, true), (1, true), (6, true)], none),
    ([(2, false), (3, true), (6, false)], none),
    ([(0, true), (1, true), (7, true)], none),
    ([(2, false), (3, false), (7, false)], none),
    ([(0, true), (1, false), (8, true)], none),
    ([(2, true), (3, true), (8, false)], none),
    ([(0, true), (1, false), (9, true)], none),
    ([(2, true), (3, false), (9, false)], none),
    ([(0, true), (1, false), (10, true)], none),
    ([(2, false), (3, true), (10, false)], none),
    ([(0, true), (1, false), (11, true)], none),
    ([(2, false), (3, false), (11, false)], none),
    ([(0, false), (1, true), (12, true)], none),
    ([(2, true), (3, true), (12, false)], none),
    ([(0, false), (1, true), (13, true)], none),
    ([(2, true), (3, false), (13, false)], none),
    ([(0, false), (1, true), (14, true)], none),
    ([(2, false), (3, true), (14, false)], none),
    ([(0, false), (1, true), (15, true)], none),
    ([(2, false), (3, false), (15, false)], none),
    ([(0, false), (1, false), (16, true)], none),
    ([(2, true), (3, true), (16, false)], none),
    ([(0, false), (1, false), (17, true)], none),
    ([(2, true), (3, false), (17, false)], none),
    ([(0, false), (1, false), (18, true)], none),
    ([(2, false), (3, true), (18, false)], none),
    ([(0, false), (1, false), (19, true)], none),
    ([(2, false), (3, false), (19, false)], none),
    ([(2, false), (6, false), (7, false)], some (3, 5, 3)),
    ([(0, true), (1, true), (2, false), (7, false)], some (2, 30, 6)),
    ([(0, true), (1, true), (2, false)], some (4, 31, 7)),
    ([(0, true), (2, false), (10, true)], some (32, 10, 1)),
    ([(0, true), (2, false), (3, true)], some (33, 11, 10)),
    ([(0, true), (2, false), (11, true)], some (32, 12, 1)),
    ([(0, true), (2, false), (3, false)], some (35, 13, 11)),
    ([(0, true), (2, false)], some (34, 36, 3)),
    ([(1, true), (2, false), (14, true)], some (37, 18, 0)),
    ([(1, true), (2, false), (3, true)], some (38, 19, 14)),
    ([(1, true), (2, false), (15, true)], some (37, 20, 0)),
    ([(1, true), (2, false), (3, false)], some (40, 21, 15)),
    ([(1, true), (2, false)], some (39, 41, 3)),
    ([(1, false), (2, false), (18, true)], some (37, 26, 0)),
    ([(1, false), (2, false), (3, true)], some (43, 27, 18)),
    ([(1, false), (2, false), (19, true)], some (37, 28, 0)),
    ([(1, false), (2, false), (3, false)], some (45, 29, 19)),
    ([(1, false), (2, false)], some (44, 46, 3)),
    ([(2, false)], some (42, 47, 1)),
    ([(3, true), (8, false)], some (7, 48, 2)),
    ([(3, false), (9, false)], some (9, 48, 2)),
    ([(8, false), (9, false)], some (49, 50, 3)),
    ([(0, true), (1, false), (9, false)], some (6, 51, 8)),
    ([(0, true), (1, false)], some (8, 52, 9)),
    ([(3, true), (12, false)], some (15, 48, 2)),
    ([(3, false), (13, false)], some (17, 48, 2)),
    ([(12, false), (13, false)], some (54, 55, 3)),
    ([(0, false), (1, true), (13, false)], some (14, 56, 12)),
    ([(0, false), (1, true)], some (16, 57, 13)),
    ([(3, true), (16, false)], some (23, 48, 2)),
    ([(3, false), (17, false)], some (25, 48, 2)),
    ([(16, false), (17, false)], some (59, 60, 3)),
    ([(0, false), (1, false), (17, false)], some (22, 61, 16)),
    ([(0, false), (1, false)], some (24, 62, 17)),
    ([(0, false)], some (58, 63, 1)),
    ([(1, false)], some (53, 63, 0)),
    ([(1, true), (5, true)], some (0, 64, 0)),
    ([(5, true)], some (66, 65, 1)),
    ([(2, true), (3, false)], some (67, 1, 5)),
    ([(3, false)], some (68, 48, 2))
  ]

def localTag (i : Nat) : Clause := (coreRows[i]?.getD ([],none)).1
def localPar (i : Nat) : Option (Nat × Nat × Nat) := (coreRows[i]?.getD ([],none)).2

private instance (c : Clause) : Decidable (Clean c) := by unfold Clean; infer_instance
private instance (x : Nat) (a b c : Clause) : Decidable (Exact x a b c) := by
  unfold Exact
  infer_instance

/-- Égalité ensembliste avant canonisation, formulée par deux inclusions finies. -/
private def rawExact (x : Nat) (a b c : Clause) : Prop :=
  let r := a.filter (fun l => l.1 != x) ++ b.filter (fun l => l.1 != x)
  (x,true) ∈ a ∧ (x,false) ∈ b ∧ (∀ l ∈ c, l ∈ r) ∧ (∀ l ∈ r, l ∈ c)

private instance (x : Nat) (a b c : Clause) : Decidable (rawExact x a b c) := by
  unfold rawExact
  infer_instance

private def stepOK (i : Fin 70) : Prop :=
  let c := localTag i
  c.Nodup ∧ Clean c ∧ c.length ≤ 4 ∧
    match localPar i with
    | none => c ∈ rawCells
    | some (a,b,x) => a < i ∧ b < i ∧ rawExact x (localTag a) (localTag b) c

private instance (i : Fin 70) : Decidable (stepOK i) := by
  unfold stepOK
  cases localPar i with
  | none => infer_instance
  | some t => obtain ⟨a,b,x⟩ := t; infer_instance

private theorem core_checked : ∀ i : Fin 70, stepOK i := by decide +kernel

theorem local_units :
    localTag 64 = [(0,false)] ∧ localTag 65 = [(1,false)] ∧
    localTag 48 = [(2,false)] ∧ localTag 69 = [(3,false)] := by decide +kernel

theorem local_wide : ∀ i : Fin 70, (localTag i).length = 4 ↔ i.val = 31 := by decide +kernel

/-- Chaque cœur utilise un renommage injectif, même si son pivot 10 est commun
à d'autres cœurs. L'injectivité requise ici est interne à un seul cœur. -/
def wire (common : Bool) (b u : Nat) :=
  if u < 4 then axis b u else pivot common b (u-4)

theorem wire_injective (common : Bool) (b : Nat) : Function.Injective (wire common b) := by
  intro x y eq
  unfold wire axis pivot at eq
  repeat' split at eq
  all_goals simp_all <;> omega

private theorem liftLit_inj {f : Nat → Nat} (hf : Function.Injective f) :
    Function.Injective (renameLit f) := by
  rintro ⟨x,s⟩ ⟨y,t⟩ eq
  simp [renameLit] at eq
  simp [hf eq.1, eq.2]

private theorem lift_mem {f : Nat → Nat} (hf : Function.Injective f) {l : Lit} {c : Clause} :
    renameLit f l ∈ rename f c ↔ l ∈ c := by
  simp only [rename, mem_qcanon, List.mem_map]
  exact ⟨fun ⟨_,hm,he⟩ => liftLit_inj hf he ▸ hm, fun h => ⟨l,h,rfl⟩⟩

private theorem lift_clean {f : Nat → Nat} (hf : Function.Injective f) {c : Clause} (hc : Clean c) :
    Clean (rename f c) := by
  intro l hl
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp (mem_qcanon.mp hl)
  exact fun bad => hc a ha ((lift_mem hf (l := (a.1,!a.2))).mp bad)

private theorem lift_length {f : Nat → Nat} (hf : Function.Injective f) {c : Clause} (hc : c.Nodup) :
    (rename f c).length = c.length := by
  have hn : (c.map (renameLit f)).Nodup :=
    hc.map _ (fun _ _ hab h => hab (liftLit_inj hf h))
  have hp : (rename f c).Perm (c.map (renameLit f)) := by
    apply List.perm_iff_count.mpr
    intro x
    unfold rename
    rw [(qcanon_nodup _).count, hn.count]
    by_cases hm : x ∈ c.map (renameLit f)
    · rw [if_pos (mem_qcanon.mpr hm), if_pos hm]
    · rw [if_neg (fun h => hm (mem_qcanon.mp h)), if_neg hm]
  simpa using hp.length_eq

private theorem lift_rawExact {f : Nat → Nat} (hf : Function.Injective f)
    {x : Nat} {a b c : Clause} (hs : rawExact x a b c) (hc : Clean c) :
    Exact (f x) (rename f a) (rename f b) (rename f c) := by
  obtain ⟨hp,hn,forward,backward⟩ := hs
  refine ⟨(lift_mem hf (l := (x,true))).mpr hp, (lift_mem hf (l := (x,false))).mpr hn,
    ?_, lift_clean hf hc⟩
  apply qcanon_ext
  intro l
  simp only [List.mem_map, List.mem_append, List.mem_filter, bne_iff_ne] at forward backward ⊢
  constructor
  · rintro ⟨u,hu,rfl⟩
    rcases forward u hu with ⟨ha,hx⟩ | ⟨hb,hx⟩
    · exact Or.inl ⟨(lift_mem hf).mpr ha, fun he => hx (hf he)⟩
    · exact Or.inr ⟨(lift_mem hf).mpr hb, fun he => hx (hf he)⟩
  · rintro (⟨ha,hx⟩ | ⟨hb,hx⟩)
    · obtain ⟨u,hu,rfl⟩ := List.mem_map.mp (mem_qcanon.mp ha)
      exact ⟨u, backward _ (.inl ⟨hu,fun he => hx (congrArg f he)⟩),rfl⟩
    · obtain ⟨u,hu,rfl⟩ := List.mem_map.mp (mem_qcanon.mp hb)
      exact ⟨u, backward _ (.inr ⟨hu,fun he => hx (congrArg f he)⟩),rfl⟩

private theorem lift_mem_cells (common : Bool) (b : Nat) {c : Clause} (hc : c ∈ rawCells) :
    rename (wire common b) c ∈ cells common b := by
  obtain ⟨s,hs,hc⟩ := List.mem_flatMap.mp hc
  apply List.mem_flatMap.mpr
  refine ⟨s,hs,?_⟩
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hc ⊢
  have bound : ¬ s + 4 < 4 := by omega
  rcases hc with rfl | rfl
  · exact Or.inl (by simp [rename, renameLit, wire, Nat.add_comm 4 s, bound])
  · exact Or.inr (by simp [rename, renameLit, wire, Nat.add_comm 4 s, bound])

def coreTag (common : Bool) (b i : Nat) := rename (wire common b) (localTag i)
def corePar (common : Bool) (b i : Nat) : Option (Nat × Nat × Nat) :=
  (localPar i).map (fun (a,c,p) => (a,c,wire common b p))

theorem core_valid (common : Bool) (b : Nat) :
    Valid (· ∈ cells common b) 70 (coreTag common b) (corePar common b) := by
  intro i hi
  obtain ⟨nodup, clean, width, rule⟩ := core_checked ⟨i,hi⟩
  let f := wire common b
  have hf := wire_injective common b
  have len := lift_length hf nodup
  refine ⟨(qcanon_idem _).symm, lift_clean hf clean, len ▸ width, ?_⟩
  cases he : localPar i with
  | none =>
    simp [corePar, he]
    apply lift_mem_cells
    simpa [he] using rule
  | some t =>
    obtain ⟨a,c,x⟩ := t
    simp [corePar, he]
    change (match localPar i with | none => _ | some (a,b,x) => _) at rule
    rw [he] at rule
    exact ⟨rule.1,rule.2.1,lift_rawExact hf rule.2.2 clean⟩

theorem core_wide (common : Bool) (b : Nat) (i : Fin 70) :
    (coreTag common b i).length = 4 ↔ i.val = 31 := by
  unfold coreTag
  rw [lift_length (wire_injective _ _) (core_checked i).1]
  exact local_wide i

theorem core_units (common : Bool) (b : Nat) :
    coreTag common b 64 = [(axis b 0,false)] ∧ coreTag common b 65 = [(axis b 1,false)] ∧
    coreTag common b 48 = [(axis b 2,false)] ∧ coreTag common b 69 = [(axis b 3,false)] := by
  obtain ⟨a,bb,c,d⟩ := local_units
  simp [coreTag, rename, a,bb,c,d, renameLit, wire, qcanon, List.eraseDups_cons]


theorem build_from_valid {F A : Clause → Prop} {W : List Clause} {n tag par}
    (h : Valid A n tag par) (leaf : ∀ c, A c → F c)
    (wide : ∀ i, i < n → (tag i).length = 4 → tag i ∈ W) :
    ∀ i, i < n → Built F W (tag i) := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    obtain ⟨can,clean,width,rule⟩ := h i hi
    cases eq : par i with
    | none =>
      rw [eq] at rule
      exact .ax (leaf _ rule) can clean width (wide i hi)
    | some t =>
      obtain ⟨a,b,x⟩ := t
      rw [eq] at rule
      obtain ⟨ha,hb,hr⟩ := rule
      exact .res (ih a ha (by omega)) (ih b hb (by omega)) hr width (wide i hi)

private theorem smallRes {F W} {f : Nat → Nat} (hf : Function.Injective f)
    {x : Nat} {a b c : Clause}
    (ha : Built F W (rename f a)) (hb : Built F W (rename f b))
    (he : rawExact x a b c) (clean : Clean c) (nd : c.Nodup) (width : c.length ≤ 3) :
    Built F W (rename f c) := by
  have len := lift_length hf nd
  exact .res ha hb (lift_rawExact hf he clean) (by omega) (by omega)

/-- La chaîne de quatre gardes, une fois les quatre unités acquises, fournit
l'obligation en sept résolutions de largeur au plus trois. -/
private theorem gate_steps {F W} {f : Nat → Nat} (hf : Function.Injective f)
    (p q : Bool)
    (na : Built F W (rename f [(0,false)])) (nb : Built F W (rename f [(1,false)]))
    (nc : Built F W (rename f [(2,false)])) (nd : Built F W (rename f [(3,false)]))
    (a : Built F W (rename f [(0,true),(1,true),(4,true)]))
    (b : Built F W (rename f [(2,true),(5,true),(4,false)]))
    (c : Built F W (rename f [(5,false),(3,true),(6,true)]))
    (d : Built F W (rename f [(7,p),(8,q),(6,false)])) :
    Built F W (rename f [(7,p),(8,q)]) := by
  have z₁ : Built F W (rename f [(1,true),(4,true)]) :=
    smallRes (x := 0) hf a na (by decide) (by decide) (by decide) (by decide)
  have z : Built F W (rename f [(4,true)]) :=
    smallRes (x := 1) hf z₁ nb (by decide) (by decide) (by decide) (by decide)
  have y₁ : Built F W (rename f [(2,true),(5,true)]) :=
    smallRes (x := 4) hf z b (by decide) (by decide) (by decide) (by decide)
  have y : Built F W (rename f [(5,true)]) :=
    smallRes (x := 2) hf y₁ nc (by decide) (by decide) (by decide) (by decide)
  have t₁ : Built F W (rename f [(3,true),(6,true)]) :=
    smallRes (x := 5) hf y c (by decide) (by decide) (by decide) (by decide)
  have t : Built F W (rename f [(6,true)]) :=
    smallRes (x := 3) hf t₁ nd (by decide) (by decide) (by decide) (by decide)
  apply smallRes (x := 6) hf t d
  all_goals cases p <;> cases q <;> decide

def gateWire (b i u v x : Nat) : Nat :=
  if x < 4 then axis b x
  else if x < 7 then 8*i+x
  else if x = 7 then 8*u
  else if x = 8 then 8*v
  else 8*x+7

theorem gateWire_inj (b i u v : Nat) (hne : u ≠ v) : Function.Injective (gateWire b i u v) := by
  intro x y eq
  unfold gateWire axis at eq
  repeat' split at eq
  all_goals omega

private theorem smallAx {F W f} (hf : Function.Injective f) {c : Clause}
    (hA : F (rename f c)) (clean : Clean c) (nd : c.Nodup) (width : c.length ≤ 3) :
    Built F W (rename f c) := by
  have len := lift_length hf nd
  exact .ax hA (qcanon_idem _).symm (lift_clean hf clean) (by omega) (by omega)

theorem gate_obligation {F W} {k i : Nat} (hk : 3 ≤ k) (hi : i < 2*k)
    (common : Bool) (b : Nat) (hcore : ∀ c, c ∈ cells common b → F c)
    (hgate : ∀ c, c ∈ guards k b i → F c) (pool : coreTag common b 31 ∈ W) :
    Built F W (qcanon [(edgeLits k i).1,(edgeLits k i).2]) := by
  have one : ∀ n, n < 70 → Built F W (coreTag common b n) :=
    build_from_valid (core_valid common b) hcore (by
      intro n hn hw
      have eq := (core_wide common b ⟨n,hn⟩).mp hw
      change n = 31 at eq
      simpa [eq] using pool)
  obtain ⟨ha,hb,hc,hd⟩ := core_units common b
  have hn : i/2 < k := by omega
  have hs : i/2 ≠ (i/2+1)%k := by
    by_cases eq : i/2+1=k
    · rw [eq,Nat.mod_self]; omega
    · rw [Nat.mod_eq_of_lt (by omega)]; omega
  let f := gateWire b i (i/2) ((i/2+1)%k)
  have hf : Function.Injective f := gateWire_inj _ _ _ _ hs
  let p := (edgeLits k i).1.2
  let q := (edgeLits k i).2.2
  change Built F W (rename f [(7,p),(8,q)])
  apply gate_steps hf
  · simpa [rename,renameLit,f,gateWire,qcanon,List.eraseDups_cons,ha] using one 64 (by decide)
  · simpa [rename,renameLit,f,gateWire,qcanon,List.eraseDups_cons,hb] using one 65 (by decide)
  · simpa [rename,renameLit,f,gateWire,qcanon,List.eraseDups_cons,hc] using one 48 (by decide)
  · simpa [rename,renameLit,f,gateWire,qcanon,List.eraseDups_cons,hd] using one 69 (by decide)
  all_goals apply smallAx hf
  all_goals first
    | apply hgate; simp [guards,rename,renameLit,f,gateWire,p,q,edgeLits]
    | cases hp : (edgeLits k i).1.2 <;> cases hq : (edgeLits k i).2.2 <;> unfold p q <;> rw [hp,hq] <;> decide
    | decide

private def tri (j v x : Nat) :=
  if x = 0 then 0 else if x = 1 then 8*j else if x = 2 then 8*v else 8*x+7

private theorem tri_inj (j v : Nat) (hj : 0 < j) (hv : j < v) : Function.Injective (tri j v) := by
  intro x y eq
  unfold tri at eq
  repeat' split at eq
  all_goals omega

private theorem path_step {F W} {f : Nat → Nat} (hf : Function.Injective f) (s : Bool)
    (ha : Built F W (rename f [(0,!s),(1,s)]))
    (hb : Built F W (rename f [(1,!s),(2,s)])) :
    Built F W (rename f [(0,!s),(2,s)]) := by
  cases s
  · exact smallRes (x := 1) hf hb ha (by decide) (by decide) (by decide) (by decide)
  · exact smallRes (x := 1) hf ha hb (by decide) (by decide) (by decide) (by decide)

private theorem path_end {F W} {f : Nat → Nat} (hf : Function.Injective f) (s : Bool)
    (ha : Built F W (rename f [(0,!s),(1,s)]))
    (hb : Built F W (rename f [(1,!s),(0,!s)])) :
    Built F W (rename f [(0,!s)]) := by
  cases s
  · exact smallRes (x := 1) hf hb ha (by decide) (by decide) (by decide) (by decide)
  · exact smallRes (x := 1) hf ha hb (by decide) (by decide) (by decide) (by decide)

/-- Deux parcours opposés au départ 0 donnent les deux unités contraires.
Les indices des arêtes parcourues, y compris la fermeture, restent dans Fin (2*k). -/
theorem cycle_built {F W k} (hk : 3 ≤ k)
    (obligation : ∀ i, i < 2*k → Built F W (qcanon [(edgeLits k i).1,(edgeLits k i).2])) :
    Built F W [] := by
  have normal (e : Nat) (s : Bool) (he : e+1 < k) :
      Built F W (qcanon [(8*e,!s),(8*(e+1),s)]) := by
    have en : e+1 ≠ k := by omega
    have ben : (e+1 == k) = false := beq_eq_false_iff_ne.mpr en
    cases s
    · have h := obligation (2*e+1) (by omega)
      simpa [edgeLits, Nat.mod_eq_of_lt he, show (2*e+1)/2=e by omega,
        show (2*e+1)%2=1 by omega, ben] using h
    · have h := obligation (2*e) (by omega)
      simpa [edgeLits, Nat.mod_eq_of_lt he, show 2*e/2=e by omega,
        show (2*e)%2=0 by omega, ben] using h
  have path (j : Nat) (hj : 0 < j) (hjk : j < k) (s : Bool) :
      Built F W (qcanon [(0,!s),(8*j,s)]) := by
    induction j with
    | zero => omega
    | succ j ih =>
      by_cases eq : j = 0
      · subst j
        exact normal 0 s hjk
      · have pos : 0 < j := by omega
        exact path_step (f := tri j (j+1)) (tri_inj j _ pos (by omega)) s
          (ih pos (by omega)) (normal j s hjk)
  let j := k-1
  have hj : 0 < j := by dsimp [j]; omega
  have hlast : j+1 = k := by dsimp [j]; omega
  have last (s : Bool) : Built F W (qcanon [(8*j,s),(0,s)]) := by
    cases s
    · have h := obligation (2*j+1) (by omega)
      simpa [edgeLits, show (2*j+1)/2=j by omega, show (2*j+1)%2=1 by omega, hlast] using h
    · have h := obligation (2*j) (by omega)
      simpa [edgeLits, show 2*j/2=j by omega, show (2*j)%2=0 by omega, hlast] using h
  have unit (s : Bool) : Built F W (qcanon [(0,!s)]) :=
    path_end (f := tri j (j+1)) (tri_inj j _ hj (by omega)) s (path j hj (by omega) s) (last (!s))
  simpa [rename,qcanon] using smallRes (F := F) (W := W) (f := id) (x := 0) (a := [(0,true)]) (b := [(0,false)]) (c := [])
    (fun _ _ h => h) (unit false) (unit true) (by decide) (by decide) (by decide) (by decide)

def pool (common : Bool) (g : Nat) : List Clause := (List.range g).map (fun b => coreTag common b 31)

theorem shared_built {k g : Nat} (hk : 3 ≤ k) (h : Fin (2*k) → Fin g) :
    Built (shared k g h) (pool false g) [] := by
  apply cycle_built hk
  intro i hi
  let j : Fin (2*k) := ⟨i,hi⟩
  apply gate_obligation hk hi false (h j).val
  · exact fun _ hc => Or.inl ⟨h j,hc⟩
  · exact fun _ hc => Or.inr ⟨j,hc⟩
  · exact List.mem_map.mpr ⟨_,List.mem_range.mpr (h j).isLt,rfl⟩

theorem neutral_built {k : Nat} (hk : 3 ≤ k) :
    Built (neutral k) (pool true (2*k)) [] := by
  apply cycle_built hk
  intro i hi
  let j : Fin (2*k) := ⟨i,hi⟩
  apply gate_obligation hk hi true i
  · exact fun _ hc => ⟨j, Or.inl hc⟩
  · exact fun _ hc => ⟨j, Or.inr hc⟩
  · exact List.mem_map.mpr ⟨_,List.mem_range.mpr hi,rfl⟩


theorem shared_upper {k g : Nat} (hk : 3 ≤ k) (h : Fin (2*k) → Fin g) :
    ∃ n tag par r, Refutes (shared k g h) n tag par r ∧ cost n tag par r ≤ g := by
  simpa [pool] using compile_built (shared_built hk h)

theorem neutral_upper {k : Nat} (hk : 3 ≤ k) :
    ∃ n tag par r, Refutes (neutral k) n tag par r ∧ cost n tag par r ≤ 2*k := by
  simpa [pool] using compile_built (neutral_built hk)

end Circle51.Construction

end

/- Module Minima51 -/
section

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

end
