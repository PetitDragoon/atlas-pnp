import Std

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
