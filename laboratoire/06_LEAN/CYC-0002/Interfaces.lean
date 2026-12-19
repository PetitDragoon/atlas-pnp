import Std

/-! Compatibilité et classes d'interface sur les mots de bits de la cible du cycle. -/

namespace Interfaces

abbrev Bits := List Bool
abbrev Lit := Nat × Bool
abbrev Leaf := Bits × List Lit
abbrev Row := Bits × Bool

def mots (n : Nat) : List Bits :=
  Nat.rec (motive := fun _ => List Bits) [[]]
    (fun _ xs => xs.map (false :: ·) ++ xs.map (true :: ·)) n

def parite (a x : Bits) : Bool := (List.zipWith (fun u v => u && v) a x).foldl Bool.xor false

def noyau (n : Nat) (rows : List Row) : List Bits :=
  (mots n).filter (fun x => rows.all (fun r => !(parite r.1 x)))

def proj (ls : List Leaf) (x : Bits) : Bits :=
  ls.flatMap (fun l => l.2.map (fun t => x.getD t.1 false))

def compat (k : List Bits) (a b : List Leaf) (y z : Bits) : Bool :=
  k.any (fun h => proj a h == proj a y && proj b h == proj b z)

def plus (x y : Bits) := List.zipWith Bool.xor x y

private theorem mem_mots (n : Nat) (x : Bits) : x ∈ mots n ↔ x.length = n := by
  induction n generalizing x with
  | zero =>
    change x ∈ ([[]] : List Bits) ↔ x.length = 0
    simp
  | succ n ih =>
    change x ∈ ((mots n).map (false :: ·) ++ (mots n).map (true :: ·)) ↔ _
    cases x with
    | nil => simp
    | cons b x => cases b <;> simp [ih]

theorem mem_noyau {n : Nat} {rs : List Row} {x : Bits} :
    x ∈ noyau n rs ↔ x.length = n ∧ ∀ r ∈ rs, parite r.1 x = false := by
  simp [noyau, mem_mots, List.all_eq_true]

private theorem parite_cons (a b : Bool) (as bs : Bits) :
    parite (a :: as) (b :: bs) = Bool.xor (a && b) (parite as bs) := by
  unfold parite
  simp only [List.zipWith_cons_cons, List.foldl_cons, Bool.false_xor]
  simpa only [Bool.xor_false] using
    (List.foldl_assoc (op := Bool.xor) (l := List.zipWith (fun u v => u && v) as bs)
      (a₁ := a && b) (a₂ := false))

private theorem parite_plus (r x y : Bits) (h : x.length = y.length) :
    parite r (plus x y) = Bool.xor (parite r x) (parite r y) := by
  induction r generalizing x y with
  | nil => simp [parite]
  | cons b r ih =>
    cases x with
    | nil => cases y <;> simp_all [parite, plus]
    | cons c x =>
      cases y with
      | nil => simp at h
      | cons e y =>
        simp only [List.length_cons, Nat.succ.injEq] at h
        change parite (b :: r) (Bool.xor c e :: plus x y) = _
        rw [parite_cons, parite_cons, parite_cons, ih _ _ h]
        have law : ∀ a u v i j : Bool, Bool.xor (a && Bool.xor u v) (Bool.xor i j) =
          Bool.xor (Bool.xor (a && u) i) (Bool.xor (a && v) j) := by decide
        exact law _ _ _ _ _

theorem ferme_plus {n : Nat} {rs : List Row} {x y : Bits}
    (hx : x ∈ noyau n rs) (hy : y ∈ noyau n rs) : plus x y ∈ noyau n rs := by
  obtain ⟨xl, hxr⟩ := mem_noyau.mp hx
  obtain ⟨yl, hyr⟩ := mem_noyau.mp hy
  apply mem_noyau.mpr
  refine ⟨by simp [plus, xl, yl], ?_⟩
  intro r hr
  rw [parite_plus r.1 x y (xl.trans yl.symm), hxr r hr, hyr r hr]
  rfl

private theorem lire_plus {x y : Bits} (h : x.length = y.length) (i : Nat) :
    (plus x y).getD i false = Bool.xor (x.getD i false) (y.getD i false) := by
  induction x generalizing y i with
  | nil => cases y <;> simp_all [plus]
  | cons a x ih =>
    cases y with
    | nil => simp at h
    | cons b y =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      cases i with
      | zero => rfl
      | succ j => exact ih h j

private def indices (a : List Leaf) := a.flatMap (fun l => l.2.map Prod.fst)

private theorem proj_map (a : List Leaf) (x : Bits) :
    proj a x = (indices a).map (fun i => x.getD i false) := by
  simp [proj, indices, List.map_flatMap, List.map_map, Function.comp_def]

private theorem memes_observations (a : List Leaf) (x y : Bits) :
    proj a x = proj a y ↔ ∀ i ∈ indices a, x.getD i false = y.getD i false := by
  rw [proj_map, proj_map, List.map_inj_left]

/-- Noyau de la projection sur les coordonnées observées du côté a. -/
def Invisible (a : List Leaf) (x : Bits) := ∀ i ∈ indices a, x.getD i false = false

theorem temoin_compat {k : List Bits} {a b : List Leaf} {y z : Bits} :
    compat k a b y z = true ↔ ∃ h ∈ k, proj a h = proj a y ∧ proj b h = proj b z := by
  simp [compat, List.any_eq_true]

private theorem ext_bits {x y : Bits} (h : x.length = y.length)
    (e : ∀ i, x.getD i false = y.getD i false) : x = y := by
  induction x generalizing y with
  | nil => cases y <;> simp_all
  | cons a x ih =>
    cases y with
    | nil => simp at h
    | cons b y =>
      have ab : a = b := e 0
      have xy : x = y := ih (Nat.succ.inj h) (fun i => e (i + 1))
      rw [ab, xy]

/-- y et z sont compatibles exactement lorsque y+z est somme d'un mot invisible
    à gauche et d'un mot invisible à droite, tous deux dans le noyau des parités. -/
theorem compat_iff_somme {n : Nat} {rs : List Row} (a b : List Leaf) {y z : Bits}
    (hy : y ∈ noyau n rs) (hz : z ∈ noyau n rs) :
    compat (noyau n rs) a b y z = true ↔
      ∃ u ∈ noyau n rs, ∃ v ∈ noyau n rs,
        Invisible a u ∧ Invisible b v ∧ plus y z = plus u v := by
  let k := noyau n rs
  have len {p q : Bits} (hp : p ∈ k) (hq : q ∈ k) : p.length = q.length :=
    (mem_noyau.mp hp).1.trans (mem_noyau.mp hq).1.symm
  constructor
  · intro he
    obtain ⟨t, ht, ha, hb⟩ := temoin_compat.mp he
    have hu := ferme_plus hy ht
    have hv := ferme_plus ht hz
    refine ⟨plus y t, hu, plus t z, hv, ?_, ?_, ?_⟩
    · intro i hi
      rw [lire_plus (len hy ht), (memes_observations a t y).mp ha i hi]
      simp
    · intro i hi
      rw [lire_plus (len ht hz), (memes_observations b t z).mp hb i hi]
      simp
    · apply ext_bits (len (ferme_plus hy hz) (ferme_plus hu hv))
      intro i
      rw [lire_plus (len hy hz), lire_plus (len hu hv), lire_plus (len hy ht), lire_plus (len ht hz)]
      have law : ∀ x m z : Bool, Bool.xor x z = Bool.xor (Bool.xor x m) (Bool.xor m z) := by decide
      exact law _ _ _
  · rintro ⟨u, hu, v, hv, ha, hb, eq⟩
    refine temoin_compat.mpr ⟨plus y u, ferme_plus hy hu, ?_, ?_⟩
    · apply (memes_observations a _ _).mpr
      intro i hi
      rw [lire_plus (len hy hu), ha i hi, Bool.xor_false]
    · apply (memes_observations b _ _).mpr
      intro i hi
      have e := congrArg (fun q : Bits => q.getD i false) eq
      change (plus y z).getD i false = (plus u v).getD i false at e
      rw [lire_plus (len hy hz), lire_plus (len hu hv), hb i hi, Bool.xor_false] at e
      rw [lire_plus (len hy hu), ← e]
      have law : ∀ x z : Bool, Bool.xor x (Bool.xor x z) = z := by decide
      exact law _ _

/-- Le relèvement commun définit une équivalence sur les mots du noyau. -/
theorem compat_equivalence (n : Nat) (rs : List Row) (a b : List Leaf) :
    Equivalence (fun y z : {x // x ∈ noyau n rs} => compat (noyau n rs) a b y.val z.val = true) := by
  let k := noyau n rs
  have len {p q : Bits} (hp : p ∈ k) (hq : q ∈ k) : p.length = q.length :=
    (mem_noyau.mp hp).1.trans (mem_noyau.mp hq).1.symm
  have splice (q u v : Bits) (hq : q ∈ k) (hu : u ∈ k) (hv : v ∈ k)
      (al : proj a u = proj a q) (br : proj b v = proj b q) :
      compat k a b v u = true := by
    let w := plus (plus u q) v
    have huq := ferme_plus hu hq
    refine temoin_compat.mpr ⟨w, ferme_plus huq hv, ?_, ?_⟩
    · apply (memes_observations a _ _).mpr
      intro i hi
      change (plus (plus u q) v).getD i false = _
      rw [lire_plus (len huq hv), lire_plus (len hu hq), (memes_observations a u q).mp al i hi]
      simp
    · apply (memes_observations b _ _).mpr
      intro i hi
      change (plus (plus u q) v).getD i false = _
      rw [lire_plus (len huq hv), lire_plus (len hu hq), (memes_observations b v q).mp br i hi]
      have law : ∀ x t : Bool, Bool.xor (Bool.xor x t) t = x := by decide
      exact law _ _
  constructor
  · intro x
    exact temoin_compat.mpr ⟨x.val, x.property, rfl, rfl⟩
  · intro x y exy
    obtain ⟨q, hq, eqx, eqy⟩ := temoin_compat.mp exy
    exact splice q x.val y.val hq x.property y.property eqx.symm eqy.symm
  · intro x y z exy eyz
    obtain ⟨u, hu, aux, buy⟩ := temoin_compat.mp exy
    obtain ⟨v, hv, avy, bvz⟩ := temoin_compat.mp eyz
    obtain ⟨w, hw, awu, bwv⟩ := temoin_compat.mp (splice y.val v u y.property hv hu avy buy)
    exact temoin_compat.mpr ⟨w, hw, awu.trans aux, bwv.trans bvz⟩

/-- Le mot retenu par le find? de la cible avant la suppression des doublons. -/
def representant (k : List Bits) (a b : List Leaf) (y : Bits) :=
  (k.find? (fun z => compat k a b y z)).getD y

theorem trouve_representant {n : Nat} {rs : List Row} (a b : List Leaf) {y : Bits}
    (hy : y ∈ noyau n rs) :
    (noyau n rs).find? (fun z => compat (noyau n rs) a b y z) =
      some (representant (noyau n rs) a b y) := by
  let k := noyau n rs
  change k.find? _ = some ((k.find? _).getD y)
  cases h : k.find? (fun z => compat k a b y z) with
  | none => exact False.elim ((List.find?_eq_none.mp h y hy) ((compat_equivalence n rs a b).refl ⟨y, hy⟩))
  | some t => rfl

private theorem meme_recherche {l : List Bits} {p q : Bits → Bool}
    (h : ∀ x ∈ l, p x = q x) : l.find? p = l.find? q := by
  induction l with
  | nil => rfl
  | cons t l ih =>
    simp only [List.find?_cons]
    rw [h t (by simp)]
    cases q t with
    | true => rfl
    | false => exact ih (fun x hx => h x (by simp [hx]))

/-- Le premier représentant est identique exactement pour les mots de la même classe. -/
theorem representants_egaux_iff {n : Nat} {rs : List Row} (a b : List Leaf) {y z : Bits}
    (hy : y ∈ noyau n rs) (hz : z ∈ noyau n rs) :
    representant (noyau n rs) a b y = representant (noyau n rs) a b z ↔
    compat (noyau n rs) a b y z = true := by
  let k := noyau n rs
  let rel := fun y z : {x // x ∈ k} => compat k a b y.val z.val = true
  have eqv : Equivalence rel := compat_equivalence n rs a b
  have fy := trouve_representant a b hy
  have fz := trouve_representant a b hz
  constructor
  · intro h
    let r := representant k a b z
    have mr : r ∈ k := List.mem_of_find?_eq_some fz
    rw [h] at fy
    have yr : rel ⟨y, hy⟩ ⟨r, mr⟩ := List.find?_some fy
    have zr : rel ⟨z, hz⟩ ⟨r, mr⟩ := List.find?_some fz
    exact eqv.trans yr (eqv.symm zr)
  · intro h
    have yz : rel ⟨y, hy⟩ ⟨z, hz⟩ := h
    have e : k.find? (fun x => compat k a b y x) = k.find? (fun x => compat k a b z x) := by
      apply meme_recherche
      intro x hx
      apply Bool.eq_iff_iff.mpr
      change rel ⟨y, hy⟩ ⟨x, hx⟩ ↔ rel ⟨z, hz⟩ ⟨x, hx⟩
      exact ⟨fun yx => eqv.trans (eqv.symm yz) yx, fun zx => eqv.trans yz zx⟩
    exact Option.some.inj (fy.symm.trans (e.trans fz))

#print axioms compat_iff_somme
#print axioms compat_equivalence
#print axioms trouve_representant
#print axioms representants_egaux_iff

end Interfaces
