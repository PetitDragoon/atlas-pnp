import Canon51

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
