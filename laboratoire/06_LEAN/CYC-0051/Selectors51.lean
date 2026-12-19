import Base51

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
