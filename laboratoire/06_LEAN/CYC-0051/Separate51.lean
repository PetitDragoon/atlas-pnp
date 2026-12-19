import Restriction
import Names51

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
