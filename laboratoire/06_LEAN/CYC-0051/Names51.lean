import Selectors51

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
