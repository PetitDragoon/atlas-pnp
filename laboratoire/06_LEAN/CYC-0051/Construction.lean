import Rename51
import Compile51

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
